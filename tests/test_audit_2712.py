"""Corrections de l'audit du 27/12/2026 : un seul signal Nasdaq à la fois, règles d'arrêt sans le PC."""
from datetime import datetime, timedelta, timezone

import pytest

from trading_bot import arret
from trading_bot import engine as engmod
from trading_bot import signals
from trading_bot.config import load_config
from trading_bot.models import Signal, iso
from trading_bot.storage import Store

T0 = datetime(2026, 12, 24, 15, 51, tzinfo=timezone.utc)


@pytest.fixture(autouse=True)
def _sorties_nasdaq(monkeypatch):
    monkeypatch.setattr(signals, "EXIT_OVERRIDE", {"nasdaq": (1.5, 3.0, 1440)})     # comme en réel (conftest la vide)


def sig(at, status="open", closed=None, pnl=None, horizon="24h", asset="nasdaq"):
    return Signal(id=f"s{int(at.timestamp())}", asset=asset, asset_label=asset, direction="long", entry=28350.0,
                  take_profit=28582.0, stop_loss=28273.0, risk_reward=3.0, confidence="fort", score=5.7,
                  criteria=["adx"], rationale="", news_context="", created_at=iso(at),
                  expires_at=iso(at + timedelta(hours=24)), source="bot", horizon=horizon, status=status,
                  closed_at=iso(closed) if closed else None, pnl_pct=pnl)


def test_un_seul_signal_nasdaq_24h_a_la_fois(tmp_path):
    eng = engmod.Engine(load_config(), store=Store(tmp_path))
    why = eng._policy_block("nasdaq", [sig(T0)], T0 + timedelta(minutes=5))
    assert any("déjà ouvert" in x for x in why) and any("refroidissement" in x for x in why)
    # clos depuis longtemps : de nouveau autorisé ; un autre actif n'est pas bloqué
    old = sig(T0 - timedelta(days=2), "tp", T0 - timedelta(days=1), 0.8)
    assert eng._policy_block("nasdaq", [old], T0) == []
    assert eng._policy_block("gold", [sig(T0)], T0 + timedelta(minutes=5)) == []


def test_plafond_du_jour_nasdaq(tmp_path):
    eng = engmod.Engine(load_config(), store=Store(tmp_path))
    n = eng.cfg.max_signals_per_asset_per_day
    done = [sig(T0 - timedelta(minutes=30 * (i + 2)), "tp", T0 - timedelta(minutes=40), 0.8) for i in range(n)]
    assert any("maximum quotidien" in x for x in eng._policy_block("nasdaq", done, T0))


def test_regle_d_arret_du_bot_compte_un_trade_a_la_fois():
    risk = 77 / 28350 * 100
    hist = []
    for i in range(20):
        at = T0 + timedelta(days=i)
        hist += [sig(at + timedelta(minutes=5 * k), "sl", at + timedelta(hours=2), -risk) for k in range(4)]
    row = arret.from_history(hist)
    assert row["n"] == 20 and row["total_r"] == -20.0 and row["state"] == "ombre"
    assert arret.from_history([sig(T0, "sl", T0 + timedelta(hours=1), -risk, horizon="1h")]) is None


def test_alerte_d_arret_une_fois_par_changement(tmp_path, monkeypatch):
    eng = engmod.Engine(load_config(), store=Store(tmp_path))
    trades = [{"status": "closed", "notified_entry": "x", "entry_ts": i, "r_bot": -1.0} for i in range(20)]
    eng.store.save_lab_shadow({"a": {"strategy": "donchian_1h", "live": True, "trades": trades},
                               "b": {"strategy": "swing_w3", "live": False, "trades": trades}})
    sent = []
    monkeypatch.setattr(engmod, "notify", lambda body, **k: sent.append(body))
    assert len(eng.check_stop_rules(T0)) == 1 and "Donchian" in sent[0]
    assert eng.check_stop_rules(T0) == [] and len(sent) == 1
