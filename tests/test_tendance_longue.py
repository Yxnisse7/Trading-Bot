"""Tendance longue Bitcoin et Ethereum suivie en silence (essai 82)."""
import random
from datetime import datetime, timezone

import pytest

from trading_bot import tendance_longue as tl
from trading_bot.models import Candle

D0 = int(datetime(2025, 1, 1, tzinfo=timezone.utc).timestamp())


def walk(seed, n=900):
    rnd, p, out = random.Random(seed), 100.0, []
    for i in range(n):
        p *= 1 + rnd.gauss(0.001, 0.03)
        out.append(Candle(D0 + i * tl.DAY, p, p, p, p, 0.0))
    return out


def test_meme_regle_que_l_essai():
    np = pytest.importorskip("numpy")
    from trading_bot import essai82
    c = [x.close for x in walk(3)]
    assert tl.positions(c) == pytest.approx(list(essai82.ensemble(np.array(c))))


def test_compte_fictif_jour_par_jour():
    cs = {"bitcoin": walk(1), "ethereum": walk(2)}
    t0 = int(datetime(2026, 12, 28, tzinfo=timezone.utc).timestamp())
    assert not tl.due({}, t0 + 60)                                     # clôture du 27 pas encore définitive
    assert tl.due({}, t0 + 1900)
    data = tl.update({}, cs, 0.001, t0 + 1900)
    assert [r["day"] for r in data["rows"]] == ["2026-12-27"] and data["rows"][0]["value"] == 1000
    assert not tl.due(data, t0 + 80000)
    step = data
    for d in range(1, 40):                                             # un passage par jour…
        step = tl.update(step, cs, 0.001, t0 + d * tl.DAY + 1900)
    once = tl.update(data, cs, 0.001, t0 + 39 * tl.DAY + 1900)         # …ou un rattrapage : même résultat
    assert step == once and len(once["rows"]) == 40
    a, b = once["rows"][:2]
    net = sum(a["pos"][k] * (b["price"][k] / a["price"][k] - 1) - a["pos"][k] * 0.001 for k in tl.ASSETS) / 2
    assert b["value"] == pytest.approx(1000 * (1 + net), abs=1e-3)
    s = tl.summary(once)
    assert s["days"] == 39 and s["worst_pct"] <= 0 and tl.summary({}) == {}


def test_journee_vide_chez_yahoo():
    full = walk(1, 5)
    hours = [Candle(full[3].ts + h * 3600, 50.0 + h, 50.0 + h, 50.0 + h, 50.0 + h, 0.0) for h in range(24)]
    got = tl.fill(full[:3] + full[4:], hours)
    assert [c.ts for c in got] == [c.ts for c in full] and got[3].close == 73.0
    assert tl.fill(full, hours) == full                                # la bougie du jour garde la priorité
