"""Tendance longue sur Bitcoin et Ethereum, suivie en silence dans le bot test (essai 82, cellule E moitié-moitié).

Achat seulement, sans levier. Chaque jour à 00:00 UTC, 9 canaux de Donchian (5 à 360 jours) votent : la part investie
de chaque moitié est la part de votes « achat », réduite quand le marché est agité (25 % / volatilité annuelle).
Rien n'est envoyé ni acheté : un compte fictif de 1 000 $ est comparé au simple achat des deux cryptos.

Test 2018-2026 : environ +14 % par an, pire baisse −15 %, mais pas prouvé (z 1,91 pour un seuil de 2,61).
Règle identique à `essai82.ensemble` (vérifiée par tests/test_tendance_longue.py), sans numpy.
"""
from __future__ import annotations

import math
from datetime import datetime, timezone
from typing import Any

from .models import Candle

WINDOWS = (5, 10, 20, 30, 60, 90, 150, 250, 360)
ASSETS = ("bitcoin", "ethereum")
SINCE = "2026-12-27"          # première clôture notée : la position commence le 28/12/2026 à 00:00 UTC
START = 1000.0
DAY = 86400
WAIT = 1800                   # s après minuit UTC, le temps que la clôture du jour soit définitive


def _votes(c: list[float], n: int) -> list[bool]:
    out, on, stop = [False] * len(c), False, 0.0
    for i in range(n - 1, len(c)):
        w = c[i - n + 1:i + 1]
        hi, mid = max(w), (max(w) + min(w)) / 2
        if on:
            if c[i] <= stop:
                on = False
            else:
                stop = max(stop, mid)
        elif c[i] >= hi:
            on, stop = True, mid
        out[i] = on
    return out


def positions(c: list[float]) -> list[float]:
    """Part investie (0 à 1) décidée à chaque clôture, pour le jour suivant."""
    votes = [_votes(c, n) for n in WINDOWS]
    ret = [0.0] + [math.log(b / a) for a, b in zip(c, c[1:])]
    out, held = [0.0] * len(c), 0.0
    for i in range(90, len(c)):
        w = ret[i - 89:i + 1]
        m = math.fsum(w) / 90
        vol = math.sqrt(math.fsum((x - m) ** 2 for x in w) / 89 * 365)
        want = min(1.0, 0.25 / vol) * sum(v[i] for v in votes) / len(votes) if vol > 0 else 0.0
        if want == 0 or abs(want - held) > 0.2 * want:
            held = want
        out[i] = held
    return out


def _day(ts: int) -> str:
    return datetime.fromtimestamp(ts, timezone.utc).date().isoformat()


def fill(daily: list[Candle], hourly: list[Candle]) -> list[Candle]:
    """Yahoo laisse la journée qui vient de finir vide pendant plusieurs heures (vu le 28/12/2026) : elle est
    complétée avec la bougie 1 h de 23:00 UTC, qui finit à la même minute."""
    known = {c.ts for c in daily}
    extra = [Candle(c.ts // DAY * DAY, c.close, c.close, c.close, c.close, 0.0) for c in hourly
             if c.ts % DAY == DAY - 3600 and c.ts // DAY * DAY not in known]
    return sorted(daily + extra, key=lambda c: c.ts)


def due(data: dict[str, Any], now: float) -> bool:
    """La dernière journée finie n'est pas encore notée."""
    last = _day(int(now - WAIT) // DAY * DAY - DAY)
    rows = data.get("rows") or []
    return last >= SINCE and (not rows or rows[-1]["day"] < last)


def update(data: dict[str, Any], candles: dict[str, list[Candle]], fee: float, now: float) -> dict[str, Any]:
    """Ajoute les journées finies qui manquent. Les lignes déjà notées ne changent plus. `fee` : frais d'un aller simple."""
    end = int(now - WAIT) // DAY * DAY
    closes = {k: {c.ts: c.close for c in candles[k] if c.ts + DAY <= end} for k in ASSETS}
    days = sorted(set(closes[ASSETS[0]]) & set(closes[ASSETS[1]]))
    if len(days) < max(WINDOWS) + 90:
        raise ValueError(f"historique journalier trop court ({len(days)} jours)")
    pos = {k: positions([closes[k][d] for d in days]) for k in ASSETS}
    rows = list(data.get("rows") or [])
    for i, d in enumerate(days):
        day = _day(d)
        if day < SINCE or (rows and day <= rows[-1]["day"]):
            continue
        row = {"day": day, "price": {k: closes[k][d] for k in ASSETS}, "pos": {k: round(pos[k][i], 4) for k in ASSETS}}
        if not rows:
            row |= {"value": START, "hold": START}
        else:
            a = rows[-1]
            old = rows[-2]["pos"] if len(rows) > 1 else dict.fromkeys(ASSETS, 0.0)
            ret = {k: row["price"][k] / a["price"][k] - 1 for k in ASSETS}
            net = sum(a["pos"][k] * ret[k] - abs(a["pos"][k] - old[k]) * fee for k in ASSETS) / len(ASSETS)
            row |= {"value": round(a["value"] * (1 + net), 4),
                    "hold": round(a["hold"] * (1 + sum(ret.values()) / len(ASSETS)), 4)}
        rows.append(row)
    return {"since": SINCE, "start": START, "rows": rows}


def summary(data: dict[str, Any]) -> dict[str, Any]:
    """Résumé pour le site."""
    rows = data.get("rows") or []
    if not rows:
        return {}
    def worst(key: str) -> float:
        top, dd = 0.0, 0.0
        for r in rows:
            top = max(top, r[key])
            dd = min(dd, r[key] / top - 1)
        return round(dd * 100, 2)
    last = rows[-1]
    return {"since": SINCE, "days": len(rows) - 1, "day": last["day"], "pos": last["pos"], "value": last["value"],
            "pct": round((last["value"] / START - 1) * 100, 2), "hold_pct": round((last["hold"] / START - 1) * 100, 2),
            "worst_pct": worst("value"), "hold_worst_pct": worst("hold")}
