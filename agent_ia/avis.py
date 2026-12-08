"""Agent IA « avis et commentaire » (version publique, sans aucune règle privée).

Le pont MT5 lance ce script juste après chaque entrée annoncée sur Telegram :
    python agent_ia/avis.py --signal <fichier.json>
Claude (Claude Code, connecté avec VOTRE jeton `claude setup-token`) lit le signal et les bougies,
puis répond sous le message Telegram d'entrée : avis, confiance de 1 à 5, raisons, conseil.

- Il ne passe JAMAIS d'ordre et ne change rien au trade : c'est un simple commentaire.
- Vos propres règles vont dans `mes-regles.md`, dans le dossier de l'agent (réglage `avis.dir` du pont) :
  Claude les relit à chaque avis. Ce fichier reste sur votre PC.
- Chaque avis est gardé dans `historique.jsonl` (même dossier), pour le comparer plus tard au résultat.
Jetons lus dans les variables Windows (jamais dans un fichier) : CLAUDE_CODE_OAUTH_TOKEN (lu par Claude Code),
TELEGRAM_BOT_TOKEN et TELEGRAM_CHAT_ID.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

TIMEOUT = 100          # secondes laissées à Claude (le pont coupe un peu après)
MAX_RULES = 20000      # caractères de mes-regles.md relus au plus

CONSIGNE = """Tu es l'assistant d'un trader débutant. Tu donnes un AVIS sur un trade que son bot vient de prendre
sur un compte DÉMO. Tu ne passes aucun ordre et tu ne promets rien : c'est un commentaire.
Réponds en français simple, en texte brut (pas de Markdown), en 900 caractères au plus, exactement sous cette forme :
Avis : favorable | neutre | défavorable
Confiance : 1 à 5
Pourquoi : 2 ou 3 phrases courtes (tendance, niveaux proches, volatilité, heure de marché)
Conseil : une phrase (garder tel quel, surveiller tel niveau, prudence à cause de…)
Si les règles du trader ci-dessous existent, juge le trade d'abord avec elles et dis lesquelles s'appliquent."""


def _fmt(rows: list, n: int) -> str:
    """Dernières bougies en lignes courtes : heure UTC, ouverture, plus haut, plus bas, clôture."""
    out = []
    for r in rows[-n:]:
        t = time.strftime("%m-%d %H:%M", time.gmtime(r[0]))
        out.append(f"{t} {r[1]:g} {r[2]:g} {r[3]:g} {r[4]:g}")
    return "\n".join(out) or "(aucune)"


def build_prompt(sig: dict, rules: str) -> str:
    sens = "ACHAT" if sig.get("direction") == "long" else "VENTE"
    parts = [CONSIGNE, "",
             f"Trade : {sens} {sig.get('asset_label') or sig.get('asset')} (stratégie {sig.get('strategie')})",
             f"Entrée {sig.get('entry')} · stop {sig.get('stop_loss')} · objectif {sig.get('take_profit') or 'aucun'}",
             f"Sortie prévue : {sig.get('sortie') or 'selon la règle'} · heure {sig.get('created_at')}", "",
             "Bougies 5 min (48 dernières, heure UTC, O H L C) :", _fmt(sig.get("candles_5m") or [], 48), "",
             "Bougies 1 h (24 dernières) :", _fmt(sig.get("candles_1h") or [], 24), "",
             "Bougies jour (20 dernières) :", _fmt(sig.get("candles_1d") or [], 20)]
    if rules.strip():
        parts += ["", "=== Règles et notes du trader (mes-regles.md) ===", rules[:MAX_RULES]]
    return "\n".join(parts)


def ask_claude(prompt: str) -> str:
    exe = shutil.which("claude") or shutil.which("claude.cmd") or shutil.which("claude.exe")
    if not exe:
        raise RuntimeError("Claude Code introuvable : installez-le (voir le guide, partie 12)")
    with tempfile.TemporaryDirectory() as tmp:            # dossier vide : Claude n'a rien d'autre à lire
        r = subprocess.run([exe, "-p", "--output-format", "text"], input=prompt, text=True, encoding="utf-8",
                           capture_output=True, cwd=tmp, timeout=TIMEOUT)
    if r.returncode != 0 or not r.stdout.strip():
        raise RuntimeError(f"Claude n'a pas répondu ({r.returncode}) : {(r.stderr or r.stdout)[-300:]}")
    return r.stdout.strip()


def send_telegram(text: str, replies: dict) -> int:
    import requests
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chats = [c.strip() for c in os.environ.get("TELEGRAM_CHAT_ID", "").split(",") if c.strip()]
    if not token or not chats:
        print(text)
        return 0
    sent = 0
    for chat in chats:
        body = {"chat_id": chat, "text": "🤖 <b>Avis de l'IA</b> (commentaire, aucun ordre)\n" + html.escape(text),
                "parse_mode": "HTML", "disable_web_page_preview": True}
        if replies.get(chat):
            body["reply_to_message_id"] = replies[chat]
            body["allow_sending_without_reply"] = True
        r = requests.post(f"https://api.telegram.org/bot{token}/sendMessage", json=body, timeout=15)
        sent += r.ok
    return sent


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Avis de l'IA sur un trade (commentaire seulement)")
    p.add_argument("--signal", required=True, help="fichier JSON écrit par le pont MT5")
    a = p.parse_args(argv)
    sig = json.loads(Path(a.signal).read_text(encoding="utf-8"))
    here = Path.cwd()                                   # dossier de l'agent (réglage avis.dir du pont)
    rules_file = here / "mes-regles.md"
    rules = rules_file.read_text(encoding="utf-8", errors="ignore") if rules_file.exists() else ""
    try:
        avis = ask_claude(build_prompt(sig, rules))
    except Exception as e:                              # jamais bloquant : on note et on s'arrête
        print(f"pas d'avis : {e}", file=sys.stderr)
        return 1
    send_telegram(avis, {str(k): v for k, v in (sig.get("telegram_message_ids") or {}).items()})
    rec = {k: sig.get(k) for k in ("id", "strategie", "asset", "direction", "entry", "stop_loss", "take_profit",
                                   "created_at", "ticket_mt5")}
    rec["avis"] = avis
    with open(here / "historique.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(avis)
    return 0


if __name__ == "__main__":
    sys.exit(main())
