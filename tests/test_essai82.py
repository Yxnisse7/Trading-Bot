"""Essai 82 : pas de regard vers le futur, stop de l'unité ajoutée au prix d'entrée."""
import numpy as np

from trading_bot import essai82 as e82
from trading_bot.essai33 import Bars


def bars(o, h, lo, c):
    a = lambda x: np.array(x, float)                                              # noqa: E731
    return Bars(np.arange(len(o)) * 300, a(o), a(h), a(lo), a(c))


T = {"ts": 0, "exit_ts": 1500, "sign": 1, "entry": 100.0, "exit": 130.0, "risk": 10.0, "cost": 0.0}


def test_unite_ajoutee_a_la_bougie_suivante_puis_meme_sortie():
    b = bars([100, 105, 112, 120, 125, 130], [104, 111, 121, 126, 131, 131], [99, 104, 111, 119, 124, 129], [104, 110, 120, 125, 130, 130])
    u = e82.add_unit(T, b)
    assert u["ts"] == 600 and abs(u["r"] - (130 - 112) / 10) < 1e-9


def test_unite_ajoutee_sortie_au_prix_d_entree():
    b = bars([100, 105, 112, 103, 98, 130], [104, 111, 113, 104, 99, 131], [99, 104, 102, 97, 97, 129], [104, 110, 103, 98, 98, 130])
    assert abs(e82.add_unit(T, b)["r"] + 1.2) < 1e-9          # 112 → 100
    assert e82.add_unit(T | {"risk": 50.0}, b) is None         # +1 R jamais touché


def test_tendance_sans_futur():
    rng = np.random.default_rng(1)
    c = 100 * np.exp(np.cumsum(rng.normal(0.001, 0.03, 700)))
    full = e82.ensemble(c)
    assert np.allclose(full[:600], e82.ensemble(c[:600])) and 0 <= full.min() and full.max() <= 1
    assert abs(e82.trend(np.array([100.0, 110.0]), np.array([0.5, 0.0]), 0.001)[0] - (0.05 - 0.0005)) < 1e-9


def test_strategies_en_ombre_egales_a_l_essai():
    from trading_bot import strategies as sl
    from trading_bot.models import Candle
    rng = np.random.default_rng(5)
    n = 100 * 288
    c = 50000 * np.exp(np.cumsum(rng.normal(0.00001, 0.0015, n)))
    o = np.r_[50000, c[:-1]]
    w = 1 + np.abs(rng.normal(0, 0.0007, n))
    hi, lo, t0 = np.maximum(o, c) * w, np.minimum(o, c) / w, 1_700_006_400 // 86400 * 86400
    cs = [Candle(int(t0 + i * 300), *map(float, x), 0.0) for i, x in enumerate(zip(o, hi, lo, c))]
    b = Bars(np.array([x.ts for x in cs]), o, hi, lo, c)
    base = [t for t in sl.cassure_williams(sl._Series(cs), "bitcoin") if t.reason != "fin des données"]
    got = {t.entry_ts: t for t in sl.williams_renfort(sl._Series(cs), "bitcoin") if t.reason != "fin des données"}
    want = [(t, u) for t in base if (u := e82.add_unit({"ts": t.entry_ts, "exit_ts": t.exit_ts, "sign": 1, "entry": t.entry,
                                                        "exit": t.exit, "risk": t.risk, "cost": 0.0}, b))]
    assert len(want) >= 5 and len(got) == len(want)
    for t, u in want:
        g = got[u["ts"]]
        assert abs((g.exit - g.entry) / t.risk - u["r"]) < 1e-9 and abs(g.risk - (g.entry - t.entry)) < 1e-9
    full, kept = sl.donchian_1h(cs, "bitcoin"), sl.donchian_1h_tendance(cs, "bitcoin")
    assert 0 < len(kept) < len(full) and {t.entry_ts for t in kept} < {t.entry_ts for t in full}
    assert not any(t.entry_ts < t0 + 50 * 86400 for t in kept)
