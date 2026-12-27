"""Essai 83 (HYPOTHESES.md, 28/12/2026) : améliorer le bot classique Nasdaq, 9 cellules (filtres, sorties, renfort).

    python -m trading_bot.essai74 trace nasdaq   (une fois)
    python -m trading_bot.essai83                → data/essai83.json
"""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from statistics import NormalDist

import numpy as np

from . import essai82 as e82
from .config import DATA_DIR
from .strategies import NY

OUT = Path(DATA_DIR) / "essai83.json"
CELLS = 9
Z = NormalDist().inv_cdf(1 - 0.05 / CELLS)
SPLIT = 2020


def closes(b) -> tuple[np.ndarray, np.ndarray]:
    """(fin de séance, clôture) de chaque séance de New York : dernière bougie 5 min finie à 16:00 au plus tard."""
    days: dict = {}
    for t, c in zip(b.ts.tolist(), b.c.tolist()):
        d = datetime.fromtimestamp(t, NY)
        if d.weekday() < 5 and 570 <= d.hour * 60 + d.minute < 960:
            days[d.date()] = (t + 300, c)
    a = np.array([days[k] for k in sorted(days)], float)
    return a[:, 0], a[:, 1]


def resim(b, t: dict, target: bool, extend: bool) -> dict:
    """Rejoue la sortie sur 5 min : stop prioritaire, trou exécuté à l'ouverture, 24 h (48 h si en gain et `extend`)."""
    s, e, k0 = t["sign"], t["entry"], t["risk"]
    stop, goal = e - s * k0, e + 3 * s * k0
    i = int(np.searchsorted(b.ts, t["ts"]))
    end, longer = t["ts"] + 86400, False
    px, at = e, t["ts"]
    while i < len(b.ts):
        if b.ts[i] >= end:
            if extend and not longer and s * (px - e) > 0:
                end, longer = end + 86400, True
            else:
                break
        o, hi, lo, c = float(b.o[i]), float(b.h[i]), float(b.l[i]), float(b.c[i])
        at = int(b.ts[i]) + 300
        if (lo <= stop) if s > 0 else (hi >= stop):
            px = s * min(s * stop, s * o)
            break
        if target and ((hi >= goal) if s > 0 else (lo <= goal)):
            px = s * max(s * goal, s * o)
            break
        px = c
        i += 1
    gross, c = s * (px - e) / k0, t["cost"] / k0
    return {"exit_ts": at, "exit": px, "r": gross - c, "r2": gross - 2 * c}


def solo(trades: list[dict], outs: list[dict]) -> list[tuple[dict, dict]]:
    """Un trade à la fois avec les nouvelles sorties."""
    kept, free = [], 0
    for t, o in zip(trades, outs):
        if t["ts"] >= free:
            kept.append((t, o))
            free = o["exit_ts"]
    return kept


def judge_exit(ref: list[dict], alt: list[dict], trades: list[dict]) -> dict:
    a, b = solo(trades, alt), solo(trades, ref)
    old = lambda x: np.array([t["ts"] for t, _ in x]) < e82.year_ts(SPLIT)          # noqa: E731
    ra, rb = np.array([o["r"] for _, o in a]), np.array([o["r"] for _, o in b])
    oa, ob = old(a), old(b)
    diff = np.array([x["r"] - y["r"] for x, y in zip(alt, ref)])
    v = {"n": len(ra), "mean_r": float(ra.mean()), "ref_r": float(rb.mean()), "total_r": float(ra.sum()),
         "ref_total_r": float(rb.sum()), "old": [float(ra[oa].mean()), float(rb[ob].mean())],
         "new": [float(ra[~oa].mean()), float(rb[~ob].mean())], "fees_x2": float(np.mean([o["r2"] for _, o in a])),
         "ratio": e82.ratio(ra), "ref_ratio": e82.ratio(rb), "z": e82.z_mean(diff)}
    v["better"] = bool(v["old"][0] > v["old"][1] and v["new"][0] > v["new"][1])
    v["pass"] = bool(v["better"] and v["fees_x2"] > 0 and v["ratio"] > v["ref_ratio"] and v["z"] >= Z)
    return v


def run() -> dict:
    e82.Z = Z
    trades, bars = e82.load_trades()
    b, bot, zone = bars["nasdaq"], trades["bot"], trades["noise_area_v2"]
    ref = [resim(b, t, True, False) for t in bot]
    ct, cc = closes(b)
    ts, sg = np.array([t["ts"] for t in bot]), np.array([t["sign"] for t in bot])
    k = np.searchsorted(ct, ts, side="right")                                      # séances finies à l'entrée
    ok = k >= 50
    ma = np.array([cc[max(0, i - 50):i].mean() if i else 0.0 for i in k])
    last = np.array([cc[i - 1] if i else 0.0 for i in k])
    ny = [datetime.fromtimestamp(int(t), NY) for t in ts]
    first, seen = [], set()
    for d in ny:
        first.append(d.date() not in seen)
        seen.add(d.date())
    zs, ze, zg = (np.array([t[f] for t in zone]) for f in ("ts", "exit_ts", "sign"))
    agree = np.array([bool(np.any((zs <= t) & (ze > t) & (zg == s))) for t, s in zip(ts, sg)])
    trend = ok & ((last > ma) == (sg > 0))
    keeps = {"T_tendance_50j": trend, "L_achats": sg > 0, "M_avant_midi": np.array([d.hour < 12 for d in ny]),
             "F_premier_du_jour": np.array(first),
             "G_sens_du_jour": (np.array([t["entry"] for t in bot]) > last) == (sg > 0), "V_tendance_et_zone": trend & agree}
    cells = {n: e82.judge_filter(bot, keep, SPLIT) for n, keep in keeps.items()}
    for v in cells.values():
        v["better"] = bool(v["old"][0] > v["old"][1] and v["new"][0] > v["new"][1])
    cells["X1_sans_objectif"] = judge_exit(ref, [resim(b, t, False, False) for t in bot], bot)
    cells["X2_gagnants_48h"] = judge_exit(ref, [resim(b, t, True, True) for t in bot], bot)
    cells["P_renfort"] = e82.pyramid("bot", [t | o for t, o in zip(bot, ref)], b)
    return {"essai": 83, "z_seuil": round(Z, 2), "reference": {"n": len(bot), "mean_r": float(np.mean([t["r"] for t in bot])),
            "mean_r_rejeu": float(np.mean([o["r"] for o in ref]))}, "cells": cells}


def main() -> None:
    res = e82._round(run())
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(res["reference"], res["z_seuil"])
    for k, v in res["cells"].items():
        print(k, json.dumps(v, ensure_ascii=False))


if __name__ == "__main__":
    main()
