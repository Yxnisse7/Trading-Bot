"""Essai 82 (HYPOTHESES.md, 28/12/2026) : cinq idées nouvelles pour faire gagner plus le bot, 11 cellules.

P. renforcer un trade gagnant à +1 R        E. tendance longue sur Bitcoin et Ethereum (9 canaux de Donchian)
D. Donchian 1 h dans le sens de la tendance  C. bot classique seulement si la zone de bruit v2 est d'accord
R. mise équilibrée entre les stratégies

    python -m trading_bot.essai74 trace nasdaq   (décisions du bot classique, une fois)
    python -m trading_bot.essai82                → data/essai82.json

Données hors dépôt : data/history/long/nasdaq_1m.npz (HistData), btc_5m.npz et eth_5m.npz (Binance).
"""
from __future__ import annotations

import json
import pickle
from datetime import datetime, timezone
from pathlib import Path
from statistics import NormalDist

import numpy as np

from . import essai74 as e74
from . import strategies as sl
from .config import DATA_DIR, load_config
from .essai21 import bot_cost
from .essai33 import LONG, Bars

OUT = Path(DATA_DIR) / "essai82.json"
CELLS = 11
Z = NormalDist().inv_cdf(1 - 0.05 / CELLS)
N = 1000
DAY = 86400
WINDOWS = (5, 10, 20, 30, 60, 90, 150, 250, 360)
RNG = np.random.default_rng(82)


def year_ts(y: int) -> int:
    return int(datetime(y, 1, 1, tzinfo=timezone.utc).timestamp())


def z_mean(x) -> float:
    x = np.asarray(x, float)
    return float(x.mean() / x.std(ddof=1) * np.sqrt(len(x))) if len(x) > 2 and x.std() > 0 else 0.0


def ratio(x) -> float:
    """Gain total / pire baisse, dans l'ordre donné."""
    eq = np.cumsum(x)
    dd = float(np.max(np.maximum.accumulate(np.r_[0.0, eq])[1:] - eq)) if len(eq) else 0.0
    return float(eq[-1]) / dd if dd > 0 else 0.0


# ---------------------------------------------------------------- trades
def load_trades() -> tuple[dict[str, list[dict]], dict[str, Bars]]:
    cfg = load_config()
    bars = {"nasdaq": Bars.load("nasdaq_1m.npz").resample(300), "bitcoin": Bars.load("btc_5m.npz")}
    out: dict[str, list[dict]] = {}
    for asset, names in (("nasdaq", ["noise_area_v2"]), ("bitcoin", ["donchian_1h", "cassure_williams", "swing_w3"])):
        cost = bot_cost(asset, cfg)[0]
        for t in sl.run_all(asset, e74._candles(bars[asset], False), only=names):
            if t.reason == "fin des données" or t.risk <= 0:
                continue
            name = "swing_w3" if t.strategy == "W3" else t.strategy
            out.setdefault(name, []).append(
                {"ts": t.entry_ts, "exit_ts": t.exit_ts, "sign": 1 if t.direction == "long" else -1, "entry": t.entry,
                 "exit": t.exit, "risk": t.risk, "cost": cost(t.entry), "asset": asset})
    acfg, candles, cost = e74.market("nasdaq", cfg)
    steps = pickle.load(e74.trace_path("nasdaq").open("rb"))
    for x in e74.replay("nasdaq", "REF", steps, candles, acfg, cfg, cost):
        row = x["row"]
        out.setdefault("bot", []).append(
            {"ts": int(x["ts"]), "exit_ts": int(datetime.fromisoformat(row["closed_at"].replace("Z", "+00:00")).timestamp()),
             "sign": 1 if row["direction"] == "long" else -1, "entry": float(row["entry"]), "exit": None,
             "risk": abs(float(row["entry"]) - float(row["stop_loss"])), "cost": cost(float(row["entry"])),
             "asset": "nasdaq", "r": float(x["r"])})
    for ts in out.values():
        ts.sort(key=lambda t: t["ts"])
        for t in ts:
            t.setdefault("r", ((t["exit"] or 0) - t["entry"]) * t["sign"] / t["risk"] - t["cost"] / t["risk"])
    return out, bars


# ---------------------------------------------------------------- P : renforcer un gagnant
def add_unit(t: dict, b: Bars) -> dict | None:
    """2e unité après +1 R : entrée à l'ouverture suivante, stop au prix d'entrée d'origine, même sortie."""
    i, j = np.searchsorted(b.ts, (t["ts"], t["exit_ts"]))
    s, e0 = t["sign"], t["entry"]
    fav = b.h[i:j] if s > 0 else -b.l[i:j]
    hit = np.flatnonzero(fav >= s * e0 + t["risk"])
    if not len(hit) or i + hit[0] + 1 >= j:
        return None
    k = i + int(hit[0]) + 1
    e2 = float(b.o[k])
    if s * (e2 - e0) <= 0:
        return None
    adv = b.l[k:j] if s > 0 else -b.h[k:j]
    back = np.flatnonzero(adv <= s * e0)
    if len(back):
        m = k + int(back[0])
        px = s * min(s * e0, s * float(b.o[m]))
    else:
        px = t["exit"] if s * t["exit"] >= s * e0 else e0       # le stop d'origine est plus loin que celui de l'unité
    gross = s * (px - e2) / t["risk"]
    c = t["cost"] / t["risk"]
    return {"ts": int(b.ts[k]), "exit_ts": t["exit_ts"], "r": gross - c, "r2": gross - 2 * c}


def pyramid(name: str, trades: list[dict], b: Bars) -> dict:
    cut = year_ts(2022 if trades[0]["asset"] == "bitcoin" else 2020)
    units = [(t, u) for t in trades if (u := add_unit(t, b))]
    r = np.array([u["r"] for _, u in units])
    old = np.array([t["ts"] < cut for t, _ in units])
    both = {id(t): u["r"] for t, u in units}
    seq = sorted(trades, key=lambda t: t["exit_ts"])
    base, total = [t["r"] for t in seq], [t["r"] + both.get(id(t), 0.0) for t in seq]
    v = {"n": len(r), "mean_r": float(r.mean()), "old": float(r[old].mean()), "new": float(r[~old].mean()),
         "fees_x2": float(np.mean([u["r2"] for _, u in units])), "z": z_mean(r), "win": float((r > 0).mean()),
         "ratio_base": ratio(base), "ratio_total": ratio(total), "base_total_r": float(sum(base)),
         "total_r": float(sum(total))}
    v["pass"] = bool(v["n"] >= 200 and min(v["mean_r"], v["old"], v["new"], v["fees_x2"]) > 0 and v["z"] >= Z
                     and v["ratio_total"] > v["ratio_base"])
    return v


# ---------------------------------------------------------------- E : tendance longue crypto
def daily_close(b: Bars) -> tuple[np.ndarray, np.ndarray]:
    d = b.resample(DAY)
    return d.ts, d.c


def ensemble(c: np.ndarray) -> np.ndarray:
    """Position voulue à chaque clôture (0 à 1), connue à cette clôture, à appliquer le jour suivant."""
    votes = np.zeros((len(WINDOWS), len(c)))
    for w, n in enumerate(WINDOWS):
        on, stop = False, 0.0
        for i in range(n - 1, len(c)):
            hi, lo = c[i - n + 1:i + 1].max(), c[i - n + 1:i + 1].min()
            mid = (hi + lo) / 2
            if on:
                if c[i] <= stop:
                    on = False
                else:
                    stop = max(stop, mid)
            elif c[i] >= hi:
                on, stop = True, mid
            votes[w, i] = on
    ret = np.r_[0.0, np.diff(np.log(c))]
    pos = np.zeros(len(c))
    held = 0.0
    for i in range(90, len(c)):
        vol = ret[i - 89:i + 1].std(ddof=1) * np.sqrt(365)
        want = min(1.0, 0.25 / vol) * votes[:, i].mean()
        if want == 0 or abs(want - held) > 0.2 * want:
            held = want
        pos[i] = held
    return pos


def trend(c: np.ndarray, pos: np.ndarray, fee: float) -> np.ndarray:
    """Rendement net par jour : position de la clôture i portée jusqu'à i+1, frais sur chaque ajustement."""
    ret = c[1:] / c[:-1] - 1
    return pos[:-1] * ret - np.abs(np.diff(np.r_[0.0, pos[:-1]])) * fee


def judge_trend(ts, series: list[np.ndarray], positions: list[np.ndarray], fee: float) -> dict:
    s0 = 360
    net = np.mean([trend(c, p, fee) for c, p in zip(series, positions)], axis=0)[s0:]
    net2 = np.mean([trend(c, p, 2 * fee) for c, p in zip(series, positions)], axis=0)[s0:]
    hold = np.mean([c[1:] / c[:-1] - 1 for c in series], axis=0)[s0:]
    expo = float(np.mean([p[s0:-1].mean() for p in positions]))
    old = np.asarray(ts[1:][s0:]) < year_ts(2022)
    sharpe = lambda x: float(x.mean() / x.std() * np.sqrt(365))                     # noqa: E731
    real = float(net.sum())
    beat = 0
    for _ in range(N):
        k = int(RNG.integers(30, len(positions[0]) - s0 - 30))
        fake = [np.r_[p[:s0], np.roll(p[s0:], k)] for p in positions]
        beat += real > float(np.mean([trend(c, p, fee) for c, p in zip(series, fake)], axis=0)[s0:].sum())
    eq, eqh = np.cumprod(1 + net), np.cumprod(1 + hold)
    dd = lambda e: float(np.min(e / np.maximum.accumulate(e) - 1))                  # noqa: E731
    yr = len(net) / 365
    v = {"days": len(net), "cagr": float(eq[-1] ** (1 / yr) - 1), "max_dd": dd(eq), "sharpe": sharpe(net),
         "hold_cagr": float(eqh[-1] ** (1 / yr) - 1), "hold_dd": dd(eqh), "hold_sharpe": sharpe(hold),
         "exposure": expo, "old_year": float(net[old].mean() * 365), "new_year": float(net[~old].mean() * 365),
         "fees_x2_year": float(net2.mean() * 365), "z": z_mean(net - expo * hold), "monkeys": beat,
         "years": {str(y): round(float(np.prod(1 + net[m]) - 1), 3) for y in range(2018, 2027)
                   if (m := (np.asarray(ts[1:][s0:]) >= year_ts(y)) & (np.asarray(ts[1:][s0:]) < year_ts(y + 1))).any()}}
    v["pass"] = bool(min(v["old_year"], v["new_year"], v["fees_x2_year"]) > 0 and v["sharpe"] > v["hold_sharpe"]
                     and v["z"] >= Z and beat >= 950)
    return v


# ---------------------------------------------------------------- D et C : filtres
def judge_filter(trades: list[dict], keep: np.ndarray, split: int) -> dict:
    r = np.array([t["r"] for t in trades])
    old = np.array([t["ts"] for t in trades]) < year_ts(split)
    a, b = r[keep], r[~keep]
    se = np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))
    beat = sum(a.mean() > r[RNG.permutation(keep)].mean() for _ in range(N))
    v = {"n": len(r), "kept": int(keep.sum()), "all_r": float(r.mean()), "kept_r": float(a.mean()),
         "dropped_r": float(b.mean()), "kept_total": float(a.sum()), "all_total": float(r.sum()),
         "old": [float(r[old & keep].mean()), float(r[old].mean())], "new": [float(r[~old & keep].mean()), float(r[~old].mean())],
         "ratio_all": ratio(r), "ratio_kept": ratio(a), "z": float((a.mean() - b.mean()) / se), "monkeys": int(beat)}
    v["pass"] = bool(v["kept"] >= 200 and v["kept_r"] > v["all_r"] and v["old"][0] > v["old"][1]
                     and v["new"][0] > v["new"][1] and v["z"] >= Z and beat >= 950)
    return v


# ---------------------------------------------------------------- R : mise équilibrée
def judge_sizes(trades: dict[str, list[dict]]) -> dict[str, dict]:
    names = ["bot", "noise_area_v2", "donchian_1h", "cassure_williams"]
    d0 = max(min(t["exit_ts"] for t in trades[n]) for n in names) // DAY
    d1 = min(max(t["exit_ts"] for t in trades[n]) for n in names) // DAY
    x = np.zeros((d1 - d0 + 1, len(names)))
    for k, n in enumerate(names):
        for t in trades[n]:
            d = t["exit_ts"] // DAY - d0
            if 0 <= d < len(x):
                x[d, k] += t["r"]
    w1, w2 = np.ones_like(x), np.ones_like(x)
    for i in range(251, len(x)):
        past = x[i - 250:i]
        inv = 1 / np.maximum(past.std(axis=0), 1e-6)
        w1[i] = inv / inv.mean()
        port = (past * w1[i]).sum(axis=1)
        w2[i] = w1[i] * np.clip(port.std() / max(port[-60:].std(), 1e-6), 0.5, 2.0)
    x, w1, w2 = x[251:], w1[251:], w2[251:]
    old = (np.arange(len(x)) + 251 + d0) * DAY < year_ts(2022)
    out = {}
    flat = x.sum(axis=1)
    for name, w in (("R1", w1), ("R2", w2)):
        w = w / w.mean()
        y = (x * w).sum(axis=1)
        real = ratio(y)
        beat = 0
        for _ in range(N):
            fake = w[RNG.permutation(len(w))][:, RNG.permutation(w.shape[1])]
            beat += real > ratio((x * fake).sum(axis=1))
        v = {"days": len(x), "total_r": float(y.sum()), "flat_total_r": float(flat.sum()), "ratio": real,
             "flat_ratio": ratio(flat), "old": [ratio(y[old]), ratio(flat[old])], "new": [ratio(y[~old]), ratio(flat[~old])],
             "mean_weights": dict(zip(names, np.round(w.mean(axis=0), 2).tolist())), "monkeys": int(beat)}
        v["pass"] = bool(real > v["flat_ratio"] and v["old"][0] > v["old"][1] and v["new"][0] > v["new"][1] and beat >= 950)
        out[name] = v
    return out


def run() -> dict:
    trades, bars = load_trades()
    cells: dict[str, dict] = {}
    for n in ("noise_area_v2", "donchian_1h", "cassure_williams", "swing_w3"):
        cells[f"P_{n}"] = pyramid(n, trades[n], bars[trades[n][0]["asset"]])

    fee = load_config().assets["bitcoin"].cost_pct / 100 / 2                       # aller simple
    tb, cb = daily_close(bars["bitcoin"])
    te, ce = daily_close(Bars.load("eth_5m.npz"))
    common = np.intersect1d(tb, te)
    cb, ce = cb[np.isin(tb, common)], ce[np.isin(te, common)]
    pb, pe = ensemble(cb), ensemble(ce)
    cells["E_bitcoin"] = judge_trend(common, [cb], [pb], fee)
    cells["E_ethereum"] = judge_trend(common, [ce], [pe], fee)
    cells["E_moitie"] = judge_trend(common, [cb, ce], [pb, pe], fee)

    ma = {int(common[i]) // DAY: (cb[i - 1], cb[i - 50:i].mean()) for i in range(50, len(common))}
    don = [t for t in trades["donchian_1h"] if t["ts"] // DAY in ma]
    keep = np.array([(ma[t["ts"] // DAY][0] > ma[t["ts"] // DAY][1]) == (t["sign"] > 0) for t in don])
    cells["D_donchian_tendance"] = judge_filter(don, keep, 2022)

    zone = trades["noise_area_v2"]
    zs, ze = np.array([t["ts"] for t in zone]), np.array([t["exit_ts"] for t in zone])
    zg = np.array([t["sign"] for t in zone])
    keep = np.array([bool(np.any((zs <= t["ts"]) & (ze > t["ts"]) & (zg == t["sign"]))) for t in trades["bot"]])
    cells["C_confluence"] = judge_filter(trades["bot"], keep, 2020)

    for k, v in judge_sizes(trades).items():
        cells[k] = v
    return {"essai": 82, "z_seuil": round(Z, 2),
            "reference": {n: {"n": len(t), "mean_r": round(float(np.mean([x["r"] for x in t])), 4)} for n, t in trades.items()},
            "cells": cells}


def _round(x):
    if isinstance(x, dict):
        return {k: _round(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_round(v) for v in x]
    return round(x, 4) if isinstance(x, float) else x


def main() -> None:
    res = _round(run())
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res["reference"], ensure_ascii=False))
    for k, v in res["cells"].items():
        print(k, json.dumps(v, ensure_ascii=False))


if __name__ == "__main__":
    main()
