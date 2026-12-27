"""Filtres du bot Nasdaq notés en silence (essais 82 et 83)."""
from datetime import datetime, timedelta

from trading_bot import bot_filters as bf
from trading_bot import context as ctxmod
from trading_bot.models import Candle
from trading_bot.strategies import NY


def series(step, days, price):
    """Séances de 9:00 à 17:00 New York, jours ouvrés, clôture price(n° de séance)."""
    out, d, n = [], datetime(2026, 9, 1, tzinfo=NY), 0
    while n < days:
        if d.weekday() < 5:
            for t in range(int(d.replace(hour=9).timestamp()), int(d.replace(hour=17).timestamp()), step):
                p = price(n) if t + step <= d.replace(hour=16).timestamp() else 1.0      # après 16:00 : ne compte pas
                out.append(Candle(t, p, p, p, p, 0.0))
            n += 1
        d += timedelta(days=1)
    return out


def test_sens_du_jour_et_tendance():
    up = lambda n: 100.0 + n                                                             # noqa: E731
    c1h, c5 = series(3600, 60, up), series(300, 60, up)[-96 * 5:]
    now = c5[-1].ts - 5 * 3600                         # pendant la dernière séance : sa clôture n'est pas connue
    assert bf.session_closes(c5, 300, now)[-1] == 158.0
    hit, known = bf.flags("long", 158.5, now, c5, c1h, [{"status": "open", "direction": "long"}])
    assert hit == [] and set(known) == set(bf.KEYS)
    hit, _ = bf.flags("short", 158.5, now, c5, c1h, [{"status": "closed", "direction": "short"}])
    assert set(hit) == set(bf.KEYS)
    assert bf.flags("long", 157.0, now, c5, c1h[:80], None) == (["contre_sens_jour"], ["vente_nasdaq", "contre_sens_jour"])


def test_jamais_applique_seul():
    from tests.test_context import _sig
    from trading_bot.config import load_config
    cfg = load_config()
    key = "contre_sens_jour"
    kept = [_sig(i, "tp" if i % 2 else "sl", 1.5 if i % 2 else -1.0, filters=[], filters_checked=True,
                 filters_known=[key]) for i in range(110)]
    out = [_sig(200 + i, "sl", -1.0, filters=[key], filters_checked=True, filters_known=[key]) for i in range(25)]
    old = [_sig(300 + i, "sl", -1.0, filters=[], filters_checked=True) for i in range(5)]
    rep = ctxmod.filter_report(kept + out + old, cfg)[key]
    assert rep["ready"] and not rep["promoted"] and rep["n"] == 135
