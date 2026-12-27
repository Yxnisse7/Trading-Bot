"""Lien entre le PC et le bot de GitHub : qui annonce un signal réel sur Telegram (demandé par Yanisse le 19/10/2026).

PC allumé, le pont MT5 calcule les stratégies en direct et annonce lui-même entrées et sorties (pas de retard).
Toutes les minutes, il écrit dans la variable de dépôt PC_ALIVE l'heure et la liste des signaux qu'il a annoncés.
Le bot de GitHub la lit au début de chaque passage (variable `vars.PC_ALIVE` du workflow) :
- signal déjà annoncé par le PC : GitHub se tait (il tient quand même Topstep et la Simulation) ;
- PC vivant mais signal pas encore annoncé : GitHub attend jusqu'à WAIT après la bougie, puis l'annonce lui-même ;
- sauf si le PC calcule cette stratégie lui-même (liste « ok ») : ce sont alors les prix MT5 qui décident, GitHub
  se tait même si ses prix à lui donnent un signal (20/10 : vente Donchian 1 h Bitcoin annoncée par GitHub 2 h
  après la bougie alors que, sur les prix MT5, l'achat précédent avait touché son SL sans cassure) ;
- PC éteint (variable plus vieille que FRESH, 10 min) : GitHub annonce tout, comme avant.
Ce module ne dépend de rien du PC : il sert aux deux côtés.
"""
from __future__ import annotations

import json
from typing import Any

from .mt5_local import SAME_SIGNAL, same_signal

VAR = "PC_ALIVE"
TRADES = "PC_TRADES"  # trades du bot classique calculés sur le PC (3 derniers jours), publiés dans docs/live/bot_pc.json
FRESH = 600          # s : au-delà, le PC est considéré éteint (la variable est lue au début du passage GitHub,
                     # qui peut durer quelques minutes : 3 min de marge feraient des doublons)
WAIT = 15 * 60       # s après la bougie d'entrée : délai laissé au PC avant que GitHub annonce lui-même
DOWN = 15 * 60       # s sans nouvelle du PC avant l'alerte « le PC ne répond plus » (11/11/2026 : mise à jour Windows
                     # la nuit, pont coupé 9 h sans que personne le sache)
REPEAT = 86400       # s entre deux rappels tant que le PC reste arrêté (pont coupé 43 jours après une seule alerte)
REPEAT_END = 7 * 86400    # s : plus de rappel ensuite, l'arrêt est voulu (Yanisse, 27/12/2026 : PC laissé de côté pour l'instant)
KEEP = 2 * 86400     # s : durée de vie des clés annoncées dans la variable
# /propose : PC allumé, l'agent IA (Claude) du PC répond pour ces marchés (mt5_ask.py) et GitHub se tait (29/10/2026)
PROPOSE_ASSETS = ("gold", "nasdaq", "bitcoin", "sp500", "ethereum")

LABELS = {"creux_repris_15m": "Creux repris", "noise_area": "Zone de bruit", "noise_area_v2": "Zone de bruit v2",
          "swing_w3": "Swing W3", "nuit_asie": "Nuit asiatique", "donchian_1h": "Donchian 1 h",
          "cassure_williams": "Cassure Williams", "donchian_day": "Donchian or", "bot": "Bot classique",
          "double7": "Double 7", "crabel_nr4": "Crabel NR4",
          "donchian_1h_tendance": "Donchian 1 h tendance", "williams_renfort": "Williams renforcé"}


def encode(ts: float, sent: list[dict[str, Any]], ok: Any = ()) -> str:
    """ok : stratégies que le PC vient de calculer lui-même sur les prix MT5."""
    return json.dumps({"ts": int(ts), "sent": [{"k": s["k"], "d": s.get("d")} for s in sent], "ok": sorted(ok)},
                      separators=(",", ":"))


def decode(raw: str | None) -> tuple[int, list[dict[str, Any]]]:
    try:
        d = json.loads(raw or "")
        return int(d.get("ts") or 0), [s for s in d.get("sent") or [] if isinstance(s, dict) and s.get("k")]
    except (ValueError, TypeError, AttributeError):
        return 0, []


def local_strats(raw: str | None) -> set[str]:
    try:
        return {str(x) for x in json.loads(raw or "").get("ok") or []}
    except (ValueError, TypeError, AttributeError):
        return set()


def alive(raw: str | None, now: float) -> bool:
    ts, _ = decode(raw)
    return 0 <= now - ts <= FRESH


def entry_owner(raw: str | None, strat: str, entry_ts: int, direction: str, now: float,
                window: int | None = None) -> str:
    """« pc » (déjà annoncé par le PC), « absent » (le PC calcule cette stratégie et ne voit pas ce signal),
    « wait » (PC vivant, on lui laisse le temps) ou « github »."""
    ts, sent = decode(raw)
    key = f"lab:{strat}:{int(entry_ts)}"
    if any(same_signal(key, direction, s["k"], s.get("d"), window or SAME_SIGNAL) for s in sent):
        return "pc"
    if 0 <= now - ts <= FRESH and strat in local_strats(raw):
        return "absent"
    if 0 <= now - ts <= FRESH and now - entry_ts < WAIT:
        return "wait"
    return "github"


def trades(raw: str | None) -> list[dict[str, Any]] | None:
    try:
        d = json.loads(raw or "")
    except (ValueError, TypeError):
        return None
    return d if isinstance(d, list) else None


def watch(raw: str | None, now: float, down: int | None, told: int | None = None) -> tuple[str | None, int | None]:
    """Alerte de panne. `down` = heure du dernier signe de vie pour laquelle on a déjà prévenu (ou None).
    `told` = heure de la dernière alerte. Renvoie (événement, nouveau down) : « down » au début de la coupure puis en
    rappel (chaque jour, la 1re semaine seulement), « up » au retour, sinon None."""
    ts, _ = decode(raw)
    if not ts:
        return None, down
    age = now - ts
    if 0 <= age <= FRESH:
        return ("up", None) if down else (None, None)
    if DOWN <= age <= KEEP and down != ts:
        return "down", ts
    if down == ts and age <= REPEAT_END and now - (told or ts) >= REPEAT:
        return "down", ts
    return None, down
