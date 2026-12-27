"""Filtres du bot classique Nasdaq testés en silence (essais 82 et 83, demandés par Yanisse le 27/12/2026).

Chaque signal réel est noté : aurait-il été écarté par ce filtre ? Rien n'est bloqué, et aucun de ces filtres ne
s'applique tout seul, même s'il fait ses preuves (context.ASK_FIRST) : c'est Yanisse qui décide.
"""
from __future__ import annotations

from datetime import datetime
from typing import Any

from .models import Candle
from .strategies import NY

KEYS = ("contre_sens_jour", "contre_tendance_50j", "vente_nasdaq", "sans_zone_de_bruit")


def session_closes(candles: list[Candle], step: int, now: float) -> list[float]:
    """Clôtures de 16:00 New York des séances déjà finies à `now` (bougies de `step` secondes)."""
    days: dict[Any, float] = {}
    for c in candles:
        if c.ts + step > now:
            continue
        d = datetime.fromtimestamp(c.ts, NY)
        if d.weekday() < 5 and 9 <= d.hour < 16:
            days[d.date()] = c.close
    today = datetime.fromtimestamp(now, NY)
    if today.hour < 16:
        days.pop(today.date(), None)
    return [days[k] for k in sorted(days)]


def flags(direction: str, entry: float, now: float, candles_5m: list[Candle], candles_1h: list[Candle],
          zone_trades: list[dict[str, Any]] | None) -> tuple[list[str], list[str]]:
    """(filtres qui auraient écarté ce signal, filtres qui ont pu être vérifiés)."""
    long = direction == "long"
    hit, known = [], ["vente_nasdaq"]
    if not long:
        hit.append("vente_nasdaq")
    last = session_closes(candles_5m, 300, now)
    if last:
        known.append("contre_sens_jour")
        if (entry > last[-1]) != long:
            hit.append("contre_sens_jour")
    days = session_closes(candles_1h, 3600, now)
    if len(days) >= 50:
        known.append("contre_tendance_50j")
        if (days[-1] > sum(days[-50:]) / 50) != long:
            hit.append("contre_tendance_50j")
    if zone_trades is not None:
        known.append("sans_zone_de_bruit")
        if not any(t.get("status") == "open" and t.get("direction") == direction for t in zone_trades):
            hit.append("sans_zone_de_bruit")
    return hit, known
