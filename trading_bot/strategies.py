"""Laboratoire de stratégies : des méthodes publiées, testées une par une sur chaque actif.

Le bot actuel additionne des critères qui disent presque tous « la tendance est là » (présents sur
quasiment chaque trade) : les repondérer ne crée pas d'avantage. Ici, chaque stratégie porte une idée
différente, tirée d'une étude ou d'une méthode connue, avec des réglages fixés d'avance (voir
HYPOTHESES.md, essai 3). On mesure stratégie × actif, avec deux jeux de frais :

- frais du bot (`cost_pct`, estimation prudente valable pour n'importe quel courtier) ;
- frais réels Topstep (commission par micro-contrat + un tick de glissement, `topstep.FEES`).

Sans biais de futur : chaque décision n'utilise que des bougies déjà closes ; l'entrée se fait à la
clôture de la bougie de décision, la sortie au stop (au prix d'ouverture si la bougie s'ouvre au-delà),
à l'objectif, ou à l'heure prévue. Heures de séance américaine en heure de New York (été/hiver gérés).
"""
from __future__ import annotations

import math
from bisect import bisect_left
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone
from statistics import NormalDist
from typing import Any, Callable
from zoneinfo import ZoneInfo

from . import indicators as ind
from .models import Candle

NY = ZoneInfo("America/New_York")
CT = ZoneInfo("America/Chicago")

STRATEGIES = {
    "orb5": "Cassure de la 1re bougie de 5 min de New York (Zarattini & Aziz, 2023)",
    "orb30": "Cassure du range des 30 premières minutes de New York",
    "intraday_mom": "Momentum intraday : la 1re demi-heure prédit la dernière (Gao, Han, Li & Zhou, 2018)",
    "noise_area": "Sortie de la « zone de bruit » du jour (Zarattini, Aziz & Barbon, 2024)",
    "gap_fade": "Comblement de l'écart d'ouverture de New York",
    "london_breakout": "Cassure du range asiatique à l'ouverture de Londres",
    "donchian_1h": "Cassure de canal de Donchian 20 heures, sortie sur 10 heures (méthode Turtle)",
    "rsi2_1h": "Retour à la moyenne RSI(2) dans le sens de la MM200, en bougies 1 h (Connors)",
    "news_breakout": "Cassure du range des 15 min qui suivent une annonce (emploi, inflation, Fed)",
    "pre_fomc": "Achat des indices la veille d'une décision de la Fed (Lucca & Moench, 2015)",
    "noise_area_v2": "Zone de bruit avec un stop réaliste, au moins 1 ATR 15 min (essai 5)",
    "swing_w3": "Swing de 2 à 5 jours dans la tendance, stop suiveur sous les creux 1 h (essai 16, W3)",
    "nuit_asie": "Achat de l'or pendant les heures asiatiques, 18:00 → 03:00 New York (essai 27)",
    "crabel_nr4": "Cassure de l'ouverture après une veille calme ID/NR4 (Toby Crabel, essai 72)",
}
INFO_ONLY = {"pre_fomc"}
ROBUST_ONLY = {"noise_area_v2"}   # plus de données vierges : critères de l'essai 5 sur les 24 mois
# Suivis en ombre sur le marché réel (aucune notification) : (stratégie, actif) → date de début
SHADOW = {("donchian_1h", "bitcoin"): "2026-10-05T19:00:00Z",
          ("donchian_1h", "gold"): "2026-10-05T20:00:00Z",      # validé à l'essai 3 (confirmation 2024-25)
          ("donchian_day", "gold"): "2026-10-07T21:00:00Z",     # validé à l'essai 8 (fermé chaque soir)
          ("creux_repris_15m", "nasdaq"): "2026-10-09T22:00:00Z",  # validé à l'essai 15 (S25)
          # prouvées à l'essai 24 (2014-2026, tous les contrôles)
          ("noise_area", "nasdaq"): "2026-10-14T08:00:00Z",
          ("noise_area_v2", "nasdaq"): "2026-10-14T08:00:00Z",
          ("swing_w3", "bitcoin"): "2026-10-14T08:00:00Z",
          ("nuit_asie", "gold"): "2026-10-14T12:00:00Z",      # prouvée à l'essai 27
          ("cassure_williams", "bitcoin"): "2026-10-14T14:00:00Z",  # prouvée à l'essai 30
          ("double7", "nasdaq"): "2026-10-26T12:00:00Z",      # essai 52 (seule cellule qui passe, de justesse)
          ("crabel_nr4", "gold"): "2026-11-09T00:00:00Z",     # essai 72 (robuste, non prouvé), choix de Yanisse
          # essai 82 (28/12/2026) : les deux cellules qui passent, suivies en silence
          ("donchian_1h_tendance", "bitcoin"): "2026-12-28T00:00:00Z",
          ("williams_renfort", "bitcoin"): "2026-12-28T00:00:00Z",
          ("cassure_williams", "ethereum"): "2026-11-11T00:00:00Z"}  # essai 78 (passe, mais copie surtout le Bitcoin), choix de Yanisse
# Envoyées en signaux réels sur Telegram (entrée, stop, sortie), en plus du suivi : (stratégie, actif) → date de début.
# Le 14/10/2026, choix de Yanisse : les 4 stratégies prouvées à l'essai 24 (2014-2026, tous les contrôles, singes
# compris). Le bot ne passe aucun ordre.
LIVE = {("donchian_day", "gold"): "2026-10-08T07:30:00Z",
        ("creux_repris_15m", "nasdaq"): "2026-10-13T20:00:00Z",
        ("donchian_1h", "bitcoin"): "2026-10-14T08:00:00Z",
        ("noise_area", "nasdaq"): "2026-10-14T08:00:00Z",
        ("noise_area_v2", "nasdaq"): "2026-10-14T08:00:00Z",
        ("swing_w3", "bitcoin"): "2026-10-14T08:00:00Z",
        ("nuit_asie", "gold"): "2026-10-14T12:00:00Z",         # choix de Yanisse après l'essai 27
        ("cassure_williams", "bitcoin"): "2026-10-14T14:00:00Z",  # choix de Yanisse après l'essai 30
        ("double7", "nasdaq"): "2026-10-26T12:00:00Z"}         # choix de Yanisse après l'essai 52
# Durée (secondes) entre deux relectures d'une stratégie en signaux réels : 1 h par défaut
LIVE_SLOT = {"creux_repris_15m": 900, "noise_area": 1800, "noise_area_v2": 1800, "swing_w3": 900, "nuit_asie": 900,
             "cassure_williams": 900, "double7": 900}
# Fin des signaux réels : plus aucune nouvelle entrée envoyée après cette date, la position déjà annoncée reçoit
# encore son message de sortie ; le suivi en ombre continue. Donchian or : choix de Yanisse le 13/10/2026 après
# l'essai 21. Creux repris Nasdaq (S25) : le 14/10/2026, il ne tient pas sur 2014-2026 (essais 23 et 24).
# Zone de bruit v1 : choix de Yanisse le 19/10/2026, sans stop dur 30 % des trades perdent plus de 1,5 R
# (pire mois −53 R sur 2014-2026) ; la v2 reste en réel.
LIVE_END = {("donchian_day", "gold"): "2026-10-13T19:30:00Z",
            ("creux_repris_15m", "nasdaq"): "2026-10-14T08:00:00Z",
            ("noise_area", "nasdaq"): "2026-10-19T20:20:00Z",
            # 10/11/2026, choix de Yanisse après la revue : W3 creuse le plus les baisses du portefeuille (21 % de
            # gagnants), la nuit asiatique rapporte presque rien et son lot minimum est trop gros pour un petit compte
            ("swing_w3", "bitcoin"): "2026-11-10T23:25:00Z",
            ("nuit_asie", "gold"): "2026-11-10T23:25:00Z"}
# Jours de bougies rechargés pour le suivi, quand il en faut plus que les 8 jours habituels
LAB_DAYS = {"noise_area": 30, "noise_area_v2": 30, "swing_w3": 45, "double7": 300, "crabel_nr4": 25}
# Stratégies jour (moyenne 200 jours) : sur GitHub, bougies 1 h Yahoo sur 2 ans au lieu des bougies 5 min (60 jours max)
DAILY_1H = {"double7", "donchian_1h_tendance"}
# Positions gardées la nuit (pas de sortie forcée en fin de séance) : durée maximale en secondes, None si aucune
OVERNIGHT = {"donchian_1h": None, "donchian_1h_tendance": None, "williams_renfort": 86400, "swing_w3": 5 * 86400, "nuit_asie": 9 * 3600, "cassure_williams": 86400,
             "double7": 15 * 86400, "crabel_nr4": 23 * 3600}
MIN_TRADES = {"news_breakout": 20}


@dataclass
class Trade:
    strategy: str
    asset: str
    direction: str
    entry_ts: int
    exit_ts: int
    entry: float
    exit: float
    risk: float          # distance d'entrée au stop initial, en points (dénominateur du R)
    reason: str

    def gross_points(self) -> float:
        return (self.exit - self.entry) * (1 if self.direction == "long" else -1)


# ---------------------------------------------------------------- outils
def _ny_ts(day: date, hh: int, mm: int) -> int:
    return int(datetime.combine(day, time(hh, mm), NY).timestamp())


def _utc_ts(day: date, hh: int, mm: int = 0) -> int:
    return int(datetime.combine(day, time(hh, mm), timezone.utc).timestamp())


def _prev_session(d: date) -> date:
    return d - timedelta(days=3 if d.weekday() == 0 else 1)


def _prev_close(s: "_Series", d: date) -> int | None:
    """Indice de la clôture de 16:00 (New York) de la séance précédente ; None si absente."""
    prev = _prev_session(d)
    i = s.last_before(_ny_ts(prev, 16, 0))
    return i if i is not None and s.c[i].ts >= _ny_ts(prev, 15, 30) else None


def _days(candles: list[Candle], tz=NY) -> list[date]:
    seen, out = set(), []
    for c in candles:
        d = datetime.fromtimestamp(c.ts, tz).date()
        if d not in seen and d.weekday() < 5:
            seen.add(d)
            out.append(d)
    return out


def simulate(bars: list[Candle], i: int, direction: str, entry: float, stop: float, *,
             target: float | None = None, exit_ts: int | None = None, max_bars: int | None = None,
             on_close: Callable[[int, Candle, float], tuple[str, float] | float | None] | None = None,
             bar_seconds: int = 300) -> tuple[float, int, str]:
    """Suit la position depuis la bougie i+1. Stop prioritaire sur l'objectif dans la même bougie.
    `on_close(j, bar, stop)` peut renvoyer un nouveau stop (resserré seulement) ou ("exit", prix)."""
    long = direction == "long"
    j, n = i + 1, len(bars)
    while j < n:
        b = bars[j]
        if b.ts - bars[j - 1].ts > 4 * 86400:            # trou dans les données : on sort avant
            return bars[j - 1].close, j - 1, "trou"
        if (b.low <= stop) if long else (b.high >= stop):
            return (min(stop, b.open) if long else max(stop, b.open)), j, "stop"
        if target is not None and ((b.high >= target) if long else (b.low <= target)):
            return (max(target, b.open) if long else min(target, b.open)), j, "objectif"
        if on_close is not None:
            r = on_close(j, b, stop)
            if isinstance(r, tuple):
                return r[1], j, r[0]
            if r is not None:
                stop = max(stop, r) if long else min(stop, r)
        if exit_ts is not None and b.ts + bar_seconds >= exit_ts:
            return b.close, j, "heure"
        if max_bars is not None and j - i >= max_bars:
            return b.close, j, "durée"
        j += 1
    return bars[-1].close, n - 1, "fin des données"


class _Series:
    """Index des bougies 5 min par horodatage de début."""

    def __init__(self, candles: list[Candle]):
        self.c = candles
        self.ts = [x.ts for x in candles]
        self.pos = {t: k for k, t in enumerate(self.ts)}
        self.atr = ind.atr(candles, 14)

    def at(self, ts: int) -> int | None:
        return self.pos.get(ts)

    def last_before(self, ts: int) -> int | None:
        """Dernière bougie qui commence avant `ts` (donc close au plus tard à ts)."""
        k = bisect_left(self.ts, ts) - 1
        return k if k >= 0 else None


# ---------------------------------------------------------------- stratégies (bougies 5 min)
def orb5(s: _Series, asset: str) -> list[Trade]:
    out = []
    for d in _days(s.c):
        i = s.at(_ny_ts(d, 9, 30))
        if i is None:
            continue
        b = s.c[i]
        if b.close == b.open or b.high == b.low:
            continue
        long = b.close > b.open
        stop = b.low if long else b.high
        entry = b.close
        risk = abs(entry - stop)
        if risk <= 0:
            continue
        target = entry + 10 * risk if long else entry - 10 * risk
        px, j, why = simulate(s.c, i, "long" if long else "short", entry, stop, target=target,
                              exit_ts=_ny_ts(d, 16, 0))
        out.append(Trade("orb5", asset, "long" if long else "short", b.ts + 300, s.c[j].ts + 300, entry, px, risk, why))
    return out


def orb30(s: _Series, asset: str) -> list[Trade]:
    out = []
    for d in _days(s.c):
        i0 = s.at(_ny_ts(d, 9, 30))
        i1 = s.at(_ny_ts(d, 9, 55))
        if i0 is None or i1 is None or i1 - i0 != 5:
            continue
        hi = max(x.high for x in s.c[i0:i1 + 1])
        lo = min(x.low for x in s.c[i0:i1 + 1])
        stop_at = _ny_ts(d, 12, 0)
        k = i1 + 1
        while k < len(s.c) and s.c[k].ts < stop_at:
            b = s.c[k]
            if b.close > hi or b.close < lo:
                long = b.close > hi
                stop = lo if long else hi
                risk = abs(b.close - stop)
                px, j, why = simulate(s.c, k, "long" if long else "short", b.close, stop, exit_ts=_ny_ts(d, 16, 0))
                out.append(Trade("orb30", asset, "long" if long else "short", b.ts + 300, s.c[j].ts + 300,
                                 b.close, px, risk, why))
                break
            k += 1
    return out


def intraday_mom(s: _Series, asset: str) -> list[Trade]:
    out = []
    for d in _days(s.c):
        ip = _prev_close(s, d)
        i10 = s.last_before(_ny_ts(d, 10, 0))
        ie = s.last_before(_ny_ts(d, 15, 30))
        if None in (ip, i10, ie) or s.c[i10].ts < _ny_ts(d, 9, 30) \
                or s.c[ie].ts < _ny_ts(d, 15, 0) or not s.atr[ie]:
            continue
        r1 = s.c[i10].close / s.c[ip].close - 1
        if r1 == 0:
            continue
        long = r1 > 0
        entry = s.c[ie].close
        risk = 2 * s.atr[ie]
        stop = entry - risk if long else entry + risk
        px, j, why = simulate(s.c, ie, "long" if long else "short", entry, stop, exit_ts=_ny_ts(d, 16, 0))
        out.append(Trade("intraday_mom", asset, "long" if long else "short", s.c[ie].ts + 300, s.c[j].ts + 300,
                         entry, px, risk, why))
    return out


def _atr15(s: _Series) -> list[float | None]:
    """ATR(14) de la dernière bougie de 15 min close, aligné sur chaque bougie de 5 min (sans biais de futur)."""
    c15 = ind.resample(s.c, 15)
    a15 = ind.atr(c15, 14)
    out, k = [], -1
    for c in s.c:
        while k + 1 < len(c15) and c15[k + 1].ts + 900 <= c.ts + 300:
            k += 1
        out.append(a15[k] if k >= 0 else None)
    return out


def noise_area_v2(s: _Series, asset: str) -> list[Trade]:
    """Essai 5 : `noise_area` avec un stop dur réaliste (au moins 1 ATR 15 min), qui sert aussi de R."""
    return noise_area(s, asset, realistic_stop=True)


def noise_area(s: _Series, asset: str, lookback: int = 14, realistic_stop: bool = False) -> list[Trade]:
    """Bornes = ouverture (corrigée de l'écart avec la clôture de la veille) ± moyenne sur 14 jours du
    mouvement absolu depuis l'ouverture à la même heure. Décisions aux demi-heures de 10:00 à 15:30."""
    name = "noise_area_v2" if realistic_stop else "noise_area"
    atr15 = _atr15(s) if realistic_stop else None
    out = []
    days = _days(s.c)
    moves: dict[date, dict[int, float]] = {}       # jour → {minutes depuis 9:30 → |clôture/ouverture − 1|}
    for d in days:
        i0 = s.at(_ny_ts(d, 9, 30))
        if i0 is None:
            continue
        o = s.c[i0].open
        m = {}
        k = i0
        end = _ny_ts(d, 16, 0)
        while k < len(s.c) and s.c[k].ts < end:
            m[(s.c[k].ts + 300 - s.c[i0].ts) // 60] = abs(s.c[k].close / o - 1)
            k += 1
        moves[d] = m
    hist: list[date] = []
    for d in days:
        i0 = s.at(_ny_ts(d, 9, 30))
        prev_close_i = _prev_close(s, d)
        if i0 is None or prev_close_i is None or len(hist) < lookback:
            if d in moves:
                hist.append(d)
            continue
        past = hist[-lookback:]
        o, pc = s.c[i0].open, s.c[prev_close_i].close
        hi_base, lo_base = max(o, pc), min(o, pc)

        def bounds(minute: int) -> tuple[float, float] | None:
            vals = [moves[p][minute] for p in past if minute in moves[p]]
            if len(vals) < lookback // 2:
                return None
            sig = sum(vals) / len(vals)
            return hi_base * (1 + sig), lo_base * (1 - sig)

        marks = [_ny_ts(d, 10, 0) + 1800 * k for k in range(12)]      # 10:00 … 15:30
        vwap_pv = vwap_v = 0.0
        k = i0
        pos = None                                                      # (direction, entry, stop, risk, i_entry)
        end = _ny_ts(d, 16, 0)
        while k < len(s.c) and s.c[k].ts < end:
            b = s.c[k]
            if realistic_stop and pos is not None and k > pos[4]:
                hard = pos[1] - pos[3] if pos[0] == "long" else pos[1] + pos[3]
                if (b.low <= hard) if pos[0] == "long" else (b.high >= hard):
                    px = min(hard, b.open) if pos[0] == "long" else max(hard, b.open)
                    out.append(Trade(name, asset, pos[0], s.c[pos[4]].ts + 300, b.ts + 300, pos[1], px, pos[3], "stop"))
                    pos = None
            tp = (b.high + b.low + b.close) / 3
            vwap_pv += tp * max(b.volume, 1.0)
            vwap_v += max(b.volume, 1.0)
            close_t = b.ts + 300
            if close_t in marks:
                bd = bounds((close_t - s.c[i0].ts) // 60)
                vw = vwap_pv / vwap_v
                if bd:
                    ub, lb = bd
                    if pos is None and close_t < marks[-1] + 1:
                        if b.close > ub or b.close < lb:
                            long = b.close > ub
                            stop = max(ub, vw) if long else min(lb, vw)
                            if realistic_stop:
                                if not atr15[k]:
                                    k += 1
                                    continue
                                risk = max(abs(b.close - stop), atr15[k])
                            else:
                                risk = max(abs(b.close - stop), 0.5 * (s.atr[k] or 0))
                            pos = ("long" if long else "short", b.close, stop, risk, k)
                    elif pos is not None:
                        long = pos[0] == "long"
                        stop = max(ub, vw) if long else min(lb, vw)
                        if (b.close < stop) if long else (b.close > stop):
                            out.append(Trade(name, asset, pos[0], s.c[pos[4]].ts + 300, close_t,
                                             pos[1], b.close, pos[3], "bornes"))
                            pos = None
            k += 1
        if pos is not None:
            # plus de bougies avant 16:00 : en direct, la séance n'est pas finie (la position reste ouverte)
            last = s.c[k - 1]
            out.append(Trade(name, asset, pos[0], s.c[pos[4]].ts + 300, last.ts + 300,
                             pos[1], last.close, pos[3], "fin des données" if k >= len(s.c) else "heure"))
        hist.append(d)
    return out


def gap_fade(s: _Series, asset: str) -> list[Trade]:
    out = []
    for d in _days(s.c):
        i0 = s.at(_ny_ts(d, 9, 30))
        ip = _prev_close(s, d)
        if i0 is None or ip is None:
            continue
        pc, o = s.c[ip].close, s.c[i0].open
        gap = o / pc - 1
        if not (0.0025 <= abs(gap) <= 0.01):
            continue
        b = s.c[i0]
        long = gap < 0                                     # écart baissier → on joue la remontée
        entry = b.close
        if (long and entry >= pc) or (not long and entry <= pc):
            continue                                       # déjà comblé pendant la 1re bougie
        dist = abs(pc - entry)
        stop = entry - dist if long else entry + dist
        px, j, why = simulate(s.c, i0, "long" if long else "short", entry, stop, target=pc,
                              exit_ts=_ny_ts(d, 12, 0))
        out.append(Trade("gap_fade", asset, "long" if long else "short", b.ts + 300, s.c[j].ts + 300,
                         entry, px, dist, why))
    return out


def london_breakout(s: _Series, asset: str) -> list[Trade]:
    out = []
    for d in _days(s.c, timezone.utc):
        a0, a1 = s.at(_utc_ts(d, 0)), s.last_before(_utc_ts(d, 7))
        if a0 is None or a1 is None or a1 - a0 < 60:       # au moins 5 h de range asiatique
            continue
        hi = max(x.high for x in s.c[a0:a1 + 1])
        lo = min(x.low for x in s.c[a0:a1 + 1])
        if hi <= lo:
            continue
        k, end_entry = a1 + 1, _utc_ts(d, 11)
        while k < len(s.c) and s.c[k].ts < end_entry:
            b = s.c[k]
            if b.close > hi or b.close < lo:
                long = b.close > hi
                stop = lo if long else hi
                risk = abs(b.close - stop)
                target = b.close + risk if long else b.close - risk
                px, j, why = simulate(s.c, k, "long" if long else "short", b.close, stop, target=target,
                                      exit_ts=_utc_ts(d, 16))
                out.append(Trade("london_breakout", asset, "long" if long else "short", b.ts + 300,
                                 s.c[j].ts + 300, b.close, px, risk, why))
                break
            k += 1
    return out


# ---------------------------------------------------------------- stratégies (bougies 1 h)
def session_close_ts(ts: int) -> int | None:
    """Essai 8 : heure de sortie forcée (15:00 heure de Chicago) de la séance Topstep qui contient l'instant
    `ts` ; None entre 15:00 et 17:00 (fin de séance et pause du marché : pas d'entrée)."""
    d = datetime.fromtimestamp(ts, timezone.utc).astimezone(CT)
    if 15 <= d.hour < 17:
        return None
    day = d.date() + timedelta(days=1) if d.hour >= 17 else d.date()
    return int(datetime.combine(day, time(15, 0), CT).timestamp())


def donchian_day(candles: list[Candle], asset: str) -> list[Trade]:
    """Essai 8 : `donchian_1h` fermé chaque jour à 15:00 heure de Chicago, sans entrée de 15:00 à 17:00."""
    return donchian_1h(candles, asset, day_close=True)


def donchian_15m_day(candles: list[Candle], asset: str) -> list[Trade]:
    """Essai 9 A : `donchian_day` sur des bougies de 15 min."""
    return donchian_1h(candles, asset, day_close=True, minutes=15)


def donchian_30m_day(candles: list[Candle], asset: str) -> list[Trade]:
    """Essai 9 B : `donchian_day` sur des bougies de 30 min."""
    return donchian_1h(candles, asset, day_close=True, minutes=30)


def comex_orb(s: _Series, asset: str) -> list[Trade]:
    """Essai 9 C : cassure des 30 premières minutes du COMEX (8:20 heure de New York), stop de l'autre côté du
    range, sortie au stop ou à 15:00 heure de Chicago (16:00 à New York). Un trade par jour au plus."""
    out = []
    for d in _days(s.c):
        i0, i1 = s.at(_ny_ts(d, 8, 20)), s.at(_ny_ts(d, 8, 45))
        if i0 is None or i1 is None or i1 - i0 != 5:
            continue
        hi = max(x.high for x in s.c[i0:i1 + 1])
        lo = min(x.low for x in s.c[i0:i1 + 1])
        stop_at = _ny_ts(d, 12, 0)
        k = i1 + 1
        while k < len(s.c) and s.c[k].ts < stop_at:
            b = s.c[k]
            if b.close > hi or b.close < lo:
                long = b.close > hi
                stop = lo if long else hi
                risk = abs(b.close - stop)
                if risk > 0:
                    px, j, why = simulate(s.c, k, "long" if long else "short", b.close, stop, exit_ts=_ny_ts(d, 16, 0))
                    out.append(Trade("comex_orb", asset, "long" if long else "short", b.ts + 300, s.c[j].ts + 300,
                                     b.close, px, risk, why))
                break
            k += 1
    return out


def donchian_1h(candles: list[Candle], asset: str, entry_n: int = 20, exit_n: int = 10,
                day_close: bool = False, minutes: int = 60) -> list[Trade]:
    sec = minutes * 60
    h = ind.resample(candles, minutes)
    atr = ind.atr(h, 14)
    out, i = [], max(entry_n, 15)
    while i < len(h) - 1:
        b = h[i]
        prev = h[i - entry_n:i]
        if not atr[i] or b.ts - h[i - 1].ts > 4 * 86400:
            i += 1
            continue
        hi, lo = max(x.high for x in prev), min(x.low for x in prev)
        close_at = session_close_ts(b.ts + sec) if day_close else None
        # séance plus courte (jour férié) : la dernière bougie de la séance ne permet pas d'entrer
        last_of_session = close_at is not None and h[i + 1].ts >= close_at
        if (b.close > hi or b.close < lo) and (not day_close or (close_at is not None and not last_of_session)):
            long = b.close > hi
            risk = 2 * atr[i]
            stop = b.close - risk if long else b.close + risk

            def trail(j, bar, st, long=long, close_at=close_at):
                # dernière clôture de la séance (15:00, ou plus tôt) ; la fin des données n'en est pas une :
                # en direct, la dernière bougie 1 h est encore en cours
                if close_at is not None and (bar.ts + sec >= close_at or j + 1 < len(h) and h[j + 1].ts >= close_at):
                    return ("heure", bar.close)
                w = h[max(0, j - exit_n):j]
                if long and bar.close < min(x.low for x in w):
                    return ("canal", bar.close)
                if not long and bar.close > max(x.high for x in w):
                    return ("canal", bar.close)
                return None

            px, j, why = simulate(h, i, "long" if long else "short", b.close, stop, max_bars=120,
                                  on_close=trail, bar_seconds=sec, exit_ts=close_at)
            name = ("donchian_day" if minutes == 60 else f"donchian_{minutes}m_day") if day_close else "donchian_1h"
            out.append(Trade(name, asset, "long" if long else "short", b.ts + sec, h[j].ts + sec,
                             b.close, px, risk, why))
            i = j + 1
            continue
        i += 1
    return out


def donchian_1h_tendance(candles: list[Candle], asset: str, days: int = 50) -> list[Trade]:
    """Essai 82, D : `donchian_1h` gardé seulement dans le sens de la tendance : achat si la clôture de la veille
    (00:00 UTC) est au-dessus de la moyenne des `days` dernières clôtures, vente si elle est en dessous."""
    d = ind.resample(candles, 1440)
    up = {d[i].ts: d[i - 1].close > sum(x.close for x in d[i - days:i]) / days for i in range(days, len(d))}
    out = []
    for t in donchian_1h(candles, asset):
        trend = up.get(t.entry_ts // 86400 * 86400)
        if trend is not None and trend == (t.direction == "long"):
            t.strategy = "donchian_1h_tendance"
            out.append(t)
    return out


def rsi2_1h(candles: list[Candle], asset: str) -> list[Trade]:
    h = ind.resample(candles, 60)
    closes = [x.close for x in h]
    r2, ma, atr = ind.rsi(closes, 2), ind.sma(closes, 200), ind.atr(h, 14)
    out, i = [], 201
    while i < len(h) - 1:
        b = h[i]
        if r2[i] is None or ma[i] is None or not atr[i]:
            i += 1
            continue
        long = r2[i] < 10 and b.close > ma[i]
        short = r2[i] > 90 and b.close < ma[i]
        if long or short:
            risk = 2.5 * atr[i]
            stop = b.close - risk if long else b.close + risk

            def ex(j, bar, st, long=long):
                if r2[j] is not None and ((long and r2[j] > 70) or (not long and r2[j] < 30)):
                    return ("rsi", bar.close)
                return None

            px, j, why = simulate(h, i, "long" if long else "short", b.close, stop, max_bars=10,
                                  on_close=ex, bar_seconds=3600)
            out.append(Trade("rsi2_1h", asset, "long" if long else "short", b.ts + 3600, h[j].ts + 3600,
                             b.close, px, risk, why))
            i = j + 1
            continue
        i += 1
    return out


# ---------------------------------------------------------------- annonces macro (essai 4)
def news_breakout(s: _Series, asset: str, events: list[tuple[int, str]] | None = None) -> list[Trade]:
    from .macro_history import events as macro_events

    out = []
    for at, kind in (events if events is not None else macro_events()):
        day = datetime.fromtimestamp(at, NY).date()
        fed = kind == "fomc"
        i0 = s.at(at)
        i1 = s.at(at + 600)
        if i0 is None or i1 is None or i1 - i0 != 2:
            continue
        hi = max(x.high for x in s.c[i0:i1 + 1])
        lo = min(x.low for x in s.c[i0:i1 + 1])
        last_entry = _ny_ts(day, 15, 0) if fed else _ny_ts(day, 10, 0)
        exit_ts = _ny_ts(day, 16, 0) if fed else _ny_ts(day, 12, 0)
        k = i1 + 1
        while k < len(s.c) and s.c[k].ts + 300 <= last_entry:
            b = s.c[k]
            if b.close > hi or b.close < lo:
                long = b.close > hi
                stop = lo if long else hi
                px, j, why = simulate(s.c, k, "long" if long else "short", b.close, stop, exit_ts=exit_ts)
                out.append(Trade("news_breakout", asset, "long" if long else "short", b.ts + 300, s.c[j].ts + 300,
                                 b.close, px, abs(b.close - stop), why))
                break
            k += 1
    return out


def pre_fomc(candles: list[Candle], asset: str) -> list[Trade]:
    if asset not in ("nasdaq", "sp500"):
        return []
    from .macro_history import FOMC

    h = ind.resample(candles, 60)
    atr = ind.atr(h, 14)
    hts = [x.ts for x in h]
    out = []
    for d in FOMC:
        day = date.fromisoformat(d)
        start, end = _ny_ts(_prev_session(day), 14, 0), _ny_ts(day, 14, 0)
        i = bisect_left(hts, start) - 1                  # bougie horaire close juste avant 14:00 la veille
        if i < 15 or not atr[i] or hts[i] + 3600 > start or start - hts[i] > 7200:
            continue
        entry = h[i].close
        risk = 2 * atr[i]
        px, j, why = simulate(h, i, "long", entry, entry - risk, exit_ts=end - 300, bar_seconds=3600)
        out.append(Trade("pre_fomc", asset, "long", h[i].ts + 3600, h[j].ts + 3600, entry, px, risk, why))
    return out


NUIT_STOP_PCT = 1.0       # stop de sécurité (le test n'en avait pas : +0,028 % net au lieu de +0,034 % sur 2014-2026)


def nuit_asie(s: _Series, asset: str) -> list[Trade]:
    """Essai 27, N2 : achat à l'ouverture de la bougie de 18:00 (New York) du lundi au jeudi, vente à l'ouverture
    de celle de 03:00 le lendemain ; stop de sécurité à 1 % sous l'entrée."""
    out = []
    for d in _days(s.c, NY):
        if d.weekday() > 3:
            continue
        t0, t1 = _ny_ts(d, 18, 0), _ny_ts(d + timedelta(days=1), 3, 0)
        k = bisect_left(s.ts, t0)
        if k >= len(s.c) or s.ts[k] > t0 + 1800:
            continue
        entry = s.c[k].open
        risk = entry * NUIT_STOP_PCT / 100
        stop = entry - risk
        px, j, why = None, k, "fin des données"
        for j in range(k, len(s.c)):
            if s.ts[j] >= t1:
                px, why = s.c[j].open, "matin"
                break
            if s.c[j].low <= stop:
                px, why = stop, "stop"
                break
        if px is None:
            j, px = len(s.c) - 1, s.c[-1].close
        out.append(Trade("nuit_asie", asset, "long", s.ts[k], s.ts[j], entry, px, risk, why))
    return out


def cassure_williams(s: _Series, asset: str) -> list[Trade]:
    """Essai 30, B10 (Larry Williams) : jour UTC, achat dès que le prix dépasse l'ouverture + 0,5 × l'amplitude de la
    veille (au niveau, ou à l'ouverture de la bougie si elle est déjà au-dessus), vente à 00:00 UTC ; stop à
    l'ouverture du jour (le test n'en avait pas : +0,32 % net au lieu de +0,31 % sur 2017-2026)."""
    out = []
    days = sorted({datetime.fromtimestamp(t, timezone.utc).date() for t in s.ts})
    for d in days[1:]:
        p0, t0, t1 = _utc_ts(d - timedelta(days=1), 0), _utc_ts(d, 0), _utc_ts(d + timedelta(days=1), 0)
        i, a, z = bisect_left(s.ts, p0), bisect_left(s.ts, t0), bisect_left(s.ts, t1)
        if a >= len(s.c) or s.ts[a] > t0 + 1800 or a - i < 200:
            continue
        prev = max(x.high for x in s.c[i:a]) - min(x.low for x in s.c[i:a])
        day_open = s.c[a].open
        level = day_open + 0.5 * prev
        k = next((j for j in range(a, z) if s.c[j].high >= level), None)
        if k is None or s.ts[k] >= t1 - 300:
            continue
        entry = max(level, s.c[k].open)
        px, j, why = None, k, "fin des données"
        for j in range(k + 1, len(s.c)):
            if s.ts[j] >= t1:
                px, why = s.c[j].open, "minuit"
                break
            if s.c[j].low <= day_open:
                px, why = day_open, "stop"
                break
        if px is None:
            j, px = len(s.c) - 1, s.c[-1].close
        out.append(Trade("cassure_williams", asset, "long", s.ts[k], s.ts[j], entry, px, entry - day_open, why))
    return out


def crabel_nr4(s: _Series, asset: str, stretch_n: int = 10) -> list[Trade]:
    """Essai 72 (Toby Crabel) : journée CME 18:00 → 17:00 New York. Si la veille est ID/NR4 (contenue dans
    l'avant-veille, plus petite amplitude des 4 dernières séances) : achat à ouverture + marge, vente à ouverture
    − marge (marge = moyenne 10 séances de min(haut − ouverture, ouverture − bas)), le premier touché ; stop =
    l'autre niveau ; sortie à la clôture de la séance. Les deux niveaux dans la même bougie = perte de 1 R."""
    keys = [datetime.fromtimestamp(t + 6 * 3600, NY) for t in s.ts]
    sess: list[dict[str, Any]] = []
    for j, d in enumerate(keys):
        if d.hour >= 23 or d.weekday() >= 5:
            continue
        day = d.date()
        if not sess or sess[-1]["day"] != day:
            sess.append({"day": day, "a": j, "z": j + 1})
        else:
            sess[-1]["z"] = j + 1
    for x in sess:
        bars = s.c[x["a"]:x["z"]]
        x.update(o=bars[0].open, h=max(b.high for b in bars), l=min(b.low for b in bars), n=len(bars))
    out = []
    for k in range(stretch_n, len(sess)):
        cur, p1, p2 = sess[k], sess[k - 1], sess[k - 2]
        if (cur["day"] - p1["day"]).days > 5 or p1["n"] < 150 or p2["n"] < 150:
            continue
        ranges = [x["h"] - x["l"] for x in sess[k - 4:k]]
        if not (p1["h"] <= p2["h"] and p1["l"] >= p2["l"] and ranges[-1] <= min(ranges)):
            continue
        stretch = sum(min(x["h"] - x["o"], x["o"] - x["l"]) for x in sess[k - stretch_n:k]) / stretch_n
        if stretch <= 0:
            continue
        up, dn = cur["o"] + stretch, cur["o"] - stretch
        k0 = next((j for j in range(cur["a"], cur["z"]) if s.c[j].high >= up or s.c[j].low <= dn), None)
        if k0 is None:
            continue
        bar = s.c[k0]
        if bar.high >= up and bar.low <= dn:
            out.append(Trade("crabel_nr4", asset, "long", s.ts[k0], s.ts[k0], up, dn, 2 * stretch, "stop"))
            continue
        long = bar.high >= up
        entry = max(up, bar.open) if long else min(dn, bar.open)
        stop = dn if long else up
        px, j, why = None, k0, "fin des données"
        for j in range(k0 + 1, cur["z"]):
            b = s.c[j]
            if (long and b.low <= stop) or (not long and b.high >= stop):
                px, why = (min(b.open, stop) if long else max(b.open, stop)), "stop"
                break
        if px is None:
            j = cur["z"] - 1
            px = s.c[j].close
            if cur["z"] < len(s.c):
                why = "clôture"
        out.append(Trade("crabel_nr4", asset, "long" if long else "short", s.ts[k0], s.ts[j], entry, px,
                         2 * stretch, why))
    return out


def williams_renfort(s: _Series, asset: str) -> list[Trade]:
    """Essai 82, P : 2e unité ajoutée à une cassure Williams qui a touché +1 R. Entrée à l'ouverture de la bougie
    suivante, stop au prix d'entrée d'origine, même sortie que le trade d'origine."""
    out = []
    for t in cassure_williams(s, asset):
        i, j = bisect_left(s.ts, t.entry_ts), bisect_left(s.ts, t.exit_ts)
        k = next((m + 1 for m in range(i, j) if s.c[m].high >= t.entry + t.risk), None)
        if k is None or k >= j or s.c[k].open <= t.entry:
            continue
        e2 = s.c[k].open
        px, end, why = max(t.exit, t.entry), t.exit_ts, t.reason
        for m in range(k, j):
            if s.c[m].low <= t.entry:
                px, end, why = min(t.entry, s.c[m].open), s.ts[m], "stop"
                break
        out.append(Trade("williams_renfort", asset, "long", s.ts[k], end, e2, px, e2 - t.entry, why))
    return out


RUNNERS_5M = {"orb5": orb5, "orb30": orb30, "intraday_mom": intraday_mom, "noise_area": noise_area,
              "gap_fade": gap_fade, "london_breakout": london_breakout, "news_breakout": news_breakout,
              "noise_area_v2": noise_area_v2, "comex_orb": comex_orb, "nuit_asie": nuit_asie,
              "cassure_williams": cassure_williams, "crabel_nr4": crabel_nr4,
              "williams_renfort": williams_renfort}
def creux_repris_15m(candles: list[Candle], asset: str) -> list[Trade]:
    """Essai 15, S25 : creux cassé puis repris en 2 bougies 15 min, dans la tendance 1 h (règle de essai15.py)."""
    from . import essai15
    return essai15.setup_trades("S25", asset, essai15.Ctx(candles))


def double7(candles: list[Candle], asset: str) -> list[Trade]:
    """Essai 52, R3 « Double 7 » : au-dessus de la moyenne 200 jours, plus basse clôture de 7 jours → achat à la
    clôture (16:00 New York), sortie à la plus haute clôture de 7 jours, stop 2 ATR jour, 10 jours au plus."""
    from . import essai52
    return essai52.double7(candles, asset)


def swing_w3(candles: list[Candle], asset: str) -> list[Trade]:
    """Essai 16, W3 : repli du RSI 15 min dans la tendance jour et 1 h, stop suiveur sous les creux 1 h."""
    from . import essai16
    return essai16.live_trades("W3", asset, essai16.Ctx(candles))


RUNNERS_1H = {"donchian_1h": donchian_1h, "rsi2_1h": rsi2_1h, "pre_fomc": pre_fomc, "donchian_day": donchian_day,
              "donchian_15m_day": donchian_15m_day, "donchian_30m_day": donchian_30m_day, "creux_repris_15m": creux_repris_15m,
              "swing_w3": swing_w3, "double7": double7,
              "donchian_1h_tendance": donchian_1h_tendance}


def run_all(asset: str, candles: list[Candle], only: list[str] | None = None) -> list[Trade]:
    s = _Series(candles)
    out: list[Trade] = []
    for name, fn in RUNNERS_5M.items():
        if not only or name in only:
            out += fn(s, asset)
    for name, fn in RUNNERS_1H.items():
        if not only or name in only:
            out += fn(candles, asset)
    return out


# ---------------------------------------------------------------- niveaux pour le graphique du site
def chart_levels(strat: str, candles: list[Candle], lookback: int = 14) -> dict[str, Any] | None:
    """Niveaux du jour d'une stratégie, pour les dessiner sur l'onglet Graphique (lecture seulement : les vrais
    signaux restent ceux du suivi en ombre). Mêmes règles que les fonctions de test ci-dessus.

    zone de bruit : bornes haute/basse à chaque clôture 5 min de la dernière séance (9:30-16:00 New York) ;
    cassure Williams : niveau d'achat et stop du dernier jour UTC ; Donchian 1 h : canal 20 h sur 48 h ;
    nuit asiatique : fenêtre 18:00 → 03:00 New York et stop à 1 %. None pour les autres."""
    if not candles:
        return None
    s = _Series(candles)
    if strat in ("noise_area", "noise_area_v2"):
        days = _days(s.c)
        moves: dict[date, dict[int, float]] = {}
        for d in days:
            i0 = s.at(_ny_ts(d, 9, 30))
            if i0 is None:
                continue
            o, m, k, end = s.c[i0].open, {}, i0, _ny_ts(d, 16, 0)
            while k < len(s.c) and s.c[k].ts < end:
                m[(s.c[k].ts + 300 - s.c[i0].ts) // 60] = abs(s.c[k].close / o - 1)
                k += 1
            moves[d] = m
        done = [d for d in days if d in moves]
        if len(done) < lookback + 1:
            return None
        d = done[-1]
        past = done[-lookback - 1:-1]
        i0, pci = s.at(_ny_ts(d, 9, 30)), _prev_close(s, d)
        if i0 is None or pci is None:
            return None
        o, pc = s.c[i0].open, s.c[pci].close
        hi_base, lo_base = max(o, pc), min(o, pc)
        pts = []
        for minute in range(5, 391, 5):
            vals = [moves[p][minute] for p in past if minute in moves[p]]
            if len(vals) >= lookback // 2:
                sig = sum(vals) / len(vals)
                pts.append([s.c[i0].ts + minute * 60, round(hi_base * (1 + sig), 4), round(lo_base * (1 - sig), 4)])
        return {"kind": "bands", "open_ts": s.c[i0].ts, "open": o, "prev_close": pc, "points": pts} if pts else None
    if strat == "cassure_williams":
        days = sorted({datetime.fromtimestamp(t, timezone.utc).date() for t in s.ts})
        for d in reversed(days[1:]):
            p0, t0 = _utc_ts(d - timedelta(days=1), 0), _utc_ts(d, 0)
            i, a = bisect_left(s.ts, p0), bisect_left(s.ts, t0)
            if a >= len(s.c) or s.ts[a] > t0 + 1800 or a - i < 200:
                continue
            prev = max(x.high for x in s.c[i:a]) - min(x.low for x in s.c[i:a])
            day_open = s.c[a].open
            return {"kind": "level", "from": t0, "to": t0 + 86400, "level": round(day_open + 0.5 * prev, 4),
                    "stop": round(day_open, 4), "range": round(prev, 4)}
        return None
    if strat == "donchian_1h":
        h = ind.resample(candles, 60)
        pts = []
        for i in range(max(20, len(h) - 48), len(h)):
            prev = h[i - 20:i]
            pts.append([h[i].ts, round(max(x.high for x in prev), 4), round(min(x.low for x in prev), 4)])
        return {"kind": "channel", "points": pts} if pts else None
    if strat == "nuit_asie":
        for d in reversed(_days(s.c, NY)):
            if d.weekday() > 3:
                continue
            t0, t1 = _ny_ts(d, 18, 0), _ny_ts(d + timedelta(days=1), 3, 0)
            k = bisect_left(s.ts, t0)
            entry = s.c[k].open if k < len(s.c) and s.ts[k] <= t0 + 1800 else None
            return {"kind": "window", "from": t0, "to": t1, "entry": entry,
                    "stop": round(entry * (1 - NUIT_STOP_PCT / 100), 4) if entry else None}
        return None
    return None


# ---------------------------------------------------------------- évaluation
def trade_rs(t: Trade, cost_bot_pct: float, topstep_cost: tuple[float, float] | None) -> dict[str, float]:
    """R brut, R net avec les frais du bot (% du prix), R net avec les frais Topstep ($ par micro)."""
    g = t.gross_points()
    bot = cost_bot_pct / 100 * t.entry
    out = {"gross": g / t.risk, "net_bot": (g - bot) / t.risk}
    if topstep_cost:
        fee_usd, mult = topstep_cost
        out["net_topstep"] = (g - fee_usd / mult) / t.risk
    return out


def _stats(rs: list[float]) -> dict[str, Any]:
    n = len(rs)
    if n == 0:
        return {"n": 0, "mean_r": None, "se": None, "profit_factor": None, "win_rate": None}
    m = sum(rs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in rs) / (n - 1)) if n > 1 else 0.0
    gains, losses = sum(x for x in rs if x > 0), -sum(x for x in rs if x < 0)
    return {"n": n, "mean_r": round(m, 4), "se": round(sd / math.sqrt(n), 4) if n > 1 else None,
            "profit_factor": round(gains / losses, 2) if losses > 0 else None,
            "win_rate": round(sum(1 for x in rs if x > 0) / n, 4)}


def evaluate(trades: list[Trade], cost_bot_pct: float, topstep_cost: tuple[float, float] | None,
             start_ts: int | None = None, end_ts: int | None = None) -> dict[str, Any]:
    sel = sorted((t for t in trades if (start_ts is None or t.entry_ts >= start_ts)
                  and (end_ts is None or t.entry_ts < end_ts)), key=lambda t: t.entry_ts)
    rows = [trade_rs(t, cost_bot_pct, topstep_cost) for t in sel]
    key = "net_topstep" if topstep_cost else "net_bot"
    main = [r[key] for r in rows]
    half = len(main) // 2
    return {"n": len(sel), "gross": _stats([r["gross"] for r in rows]), "net_bot": _stats([r["net_bot"] for r in rows]),
            "net": _stats(main), "net_key": key, "first_half": _stats(main[:half]), "second_half": _stats(main[half:]),
            "first": datetime.fromtimestamp(sel[0].entry_ts, tz=timezone.utc).date().isoformat() if sel else None,
            "last": datetime.fromtimestamp(sel[-1].entry_ts, tz=timezone.utc).date().isoformat() if sel else None}


def discovery_pass(ev: dict[str, Any], min_trades: int = 30) -> bool:
    """Critères de l'essai 3 sur la période de découverte (HYPOTHESES.md)."""
    net, h1, h2 = ev["net"], ev["first_half"], ev["second_half"]
    return (ev["n"] >= min_trades and (net["mean_r"] or 0) > 0 and (net["profit_factor"] or 0) >= 1.1
            and (h1["mean_r"] or 0) > 0 and (h2["mean_r"] or 0) > 0)


def confirmation_pass(ev: dict[str, Any], min_trades: int = 30) -> bool:
    net = ev["net"]
    return ev["n"] >= min_trades and (net["mean_r"] or 0) > 0 and (net["profit_factor"] or 0) >= 1.1


def robust_check(trades: list[Trade], cost_bot_pct: float, topstep_cost: tuple[float, float] | None,
                 split_ts: int) -> dict[str, Any]:
    """Critères de l'essai 5 sur toute la période : deux années positives, facteur de profit, résultat
    sans les 5 % meilleurs trades, et gain en % du prix (insensible à la taille du stop)."""
    key = "net_topstep" if topstep_cost else "net_bot"
    rows = [(t.entry_ts, trade_rs(t, cost_bot_pct, topstep_cost)[key],
             (t.gross_points() - ((topstep_cost[0] / topstep_cost[1]) if topstep_cost else cost_bot_pct / 100 * t.entry))
             / t.entry * 100) for t in trades]
    rs = sorted(r for _, r, _ in rows)
    y1 = [r for ts, r, _ in rows if ts < split_ts]
    y2 = [r for ts, r, _ in rows if ts >= split_ts]
    cut = max(1, len(rs) // 20)
    trimmed = rs[:-cut] if len(rs) > cut else []
    st_all = _stats(rs)
    checks = {
        "au moins 100 trades": len(rs) >= 100,
        "gain > 0 en 2024-25": bool(y1) and sum(y1) / len(y1) > 0,
        "gain > 0 en 2025-26": bool(y2) and sum(y2) / len(y2) > 0,
        "facteur de profit ≥ 1,1": (st_all["profit_factor"] or 0) >= 1.1,
        "≥ 0 sans les 5 % meilleurs trades": bool(trimmed) and sum(trimmed) / len(trimmed) >= 0,
        "gain en % du prix > 0": bool(rows) and sum(p for *_, p in rows) / len(rows) > 0,
    }
    return {"checks": checks, "passed": all(checks.values()),
            "mean_y1": round(sum(y1) / len(y1), 4) if y1 else None, "mean_y2": round(sum(y2) / len(y2), 4) if y2 else None,
            "trimmed_mean": round(sum(trimmed) / len(trimmed), 4) if trimmed else None,
            "mean_pct": round(sum(p for *_, p in rows) / len(rows), 4) if rows else None}


def proven(ev_all: dict[str, Any], n_trials: int, alpha: float = 0.05) -> bool:
    """Avantage prouvé sur toute la période : borne basse > 0 avec la marge corrigée du nombre d'essais."""
    net = ev_all["net"]
    if not net["n"] or net["se"] is None:
        return False
    z = NormalDist().inv_cdf(1 - alpha / max(1, n_trials))
    return net["mean_r"] - z * net["se"] > 0
