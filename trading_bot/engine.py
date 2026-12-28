"""Orchestration : scan (génération de signaux), track (suivi), summary (bilan), tick, backtest."""
from __future__ import annotations

import copy
import hashlib
import json
import os
import re
from dataclasses import replace
import logging
from datetime import datetime, timedelta, timezone
from typing import Any
from zoneinfo import ZoneInfo

from . import indicators as ind
from .analysis import assess
from .backtest import format_backtest, run_backtest
from .config import DISCLAIMER, Config, load_config
from .learning import learn
from .models import Signal, iso, parse_iso, utcnow
from . import messages as msg
from .learning import neutral_win_rate, win_rate
from .notify import COMMAND_MENU, Message, chat_key, notify, telegram_chat_ids, telegram_set_menu, telegram_updates
from .portfolio import Portfolio
from .providers import calendar as calmod
from .providers import market
from .providers import news as newsmod
from .providers import yahoo
from . import context as ctxmod
from . import drift
from .providers.http import ProviderError
from .report import build_dashboard, build_report
from . import signals
from .signals import build_signal, round_to_tick
from . import arret
from . import bot_filters
from . import bot_model
from . import mt5_copy
from . import pc_link
from . import tendance_longue
from . import vix
from . import taille
from .storage import Store
from .summary import daily_summary
from .tracker import update_signal

log = logging.getLogger(__name__)
# Filtres appliqués aux signaux réels par décision de Yanisse. G40 sur l'or (13/10/2026) en est retiré le
# 14/10/2026 : il ne tient pas sur 2014-2026 (essais 23 et 24) ; il reste suivi en ombre comme les autres variantes.
# Bot appris (essai 25), choix de Yanisse le 14/10/2026 : sur l'or et le Nasdaq, seuls les signaux dont le R prévu
# par le modèle d'arbres est > 0 sont annoncés.
MANUAL_FILTERS: set[str] = {"modele_arbres", "bot_en_ombre", "vix_bond"}
# Bot classique mis en ombre (choix de Yanisse le 14/10/2026) : perdant sur 2014-2026 (essais 23 et 24) et aucun
# filtre ne le sauve. Ses signaux sont suivis en silence ; les stratégies prouvées de ces marchés continuent.
# Or ajouté le 16/10/2026 (choix de Yanisse) : seule la nuit asiatique reste en réel sur l'or.
SHADOW_ASSETS: set[str] = {"sp500", "bitcoin", "ethereum", "gold"}
# Début court des messages de signaux réels (choix de Yanisse le 14/10/2026 : « que le début soit clair ») :
# stratégie → (nom affiché, comment la position se ferme quand il n'y a pas d'objectif)
LIVE_SUMMARY = {
    "creux_repris_15m": ("Creux repris", "objectif, stop ou au bout de 4 h"),
    "noise_area": ("Zone de bruit", "quand le prix revient dans la zone (contrôlé chaque demi-heure) ou au SL"),
    "noise_area_v2": ("Zone de bruit v2", "quand le prix revient dans la zone (contrôlé chaque demi-heure) ou au SL"),
    "swing_w3": ("Swing W3", "SL suiveur remonté sous les creux 1 h"),
    "nuit_asie": ("Nuit asiatique", "vente à 03:00 New York ou au SL"),
    "donchian_1h": ("Donchian 1 h", "cassure du canal des 10 dernières heures ou SL"),
    "cassure_williams": ("Cassure Williams", "vente à 00:00 UTC ou au SL"),
    "donchian_day": ("Donchian or", "cassure du canal ou fin de séance"),
    "double7": ("Double 7", "plus haute clôture de 7 jours, au SL, ou au bout de 10 jours"),
}


def chat_keys(values) -> list[str]:
    """Normalise une liste stockée : les anciens identifiants bruts sont convertis en empreintes."""
    return [chat_key(v) if str(v).isdigit() else str(v) for v in (values or [])]


PRE_OPEN = "avant_ouverture"        # variante : entrées dans l'heure avant l'ouverture américaine
RESTART = "reprise_apres_stop"      # variante : nouvelle entrée malgré le refroidissement après un stop
POST_STOP_REASON = "stop touché récemment"
MAJOR_EVENT_RE = re.compile(r"FOMC|Fed\b|taux directeur|CPI|inflation|Non-?farm|NFP|emploi|payrolls", re.I)

# « gold » = flux FXStreet (devises, matières premières, dollar) : pertinent aussi pour le pétrole et l'euro
NEWS_CATEGORIES = {"nasdaq": ["macro"], "sp500": ["macro"], "bitcoin": ["crypto", "macro"],
                   "ethereum": ["crypto", "macro"], "gold": ["gold", "macro"],
                   "oil": ["gold", "macro"], "euro": ["gold", "macro"],
                   "or_physique": ["gold", "macro"]}  # mode halal


OTHER_CURRENCIES = {f"{c} " for c in ("CAD", "JPY", "GBP", "AUD", "NZD", "CHF", "CNY")}


class Engine:
    def __init__(self, cfg: Config | None = None, store: Store | None = None):
        self.cfg = cfg or load_config()
        self.store = store or Store()
        self.tz = ZoneInfo(self.cfg.timezone)
        self.portfolio = Portfolio(self.store, self.cfg)

    # ------------------------------------------------------------------ scan
    def scan(self, now: datetime | None = None, dry_run: bool = False) -> list[Signal]:
        now = now or utcnow()
        produced: list[Signal] = []
        # fantômes ouverts inclus : les plafonds des fantômes doivent les voir d'un passage à l'autre
        all_sigs = self.store.all_signals()
        adj = self.store.adjustments()
        avoid_hours = set(adj.get("avoid_hours_utc") or [])
        promoted = set(adj.get("promoted_variants") or []) if self.cfg.variants_enabled else set()
        promoted -= drift.blocked(self.store.drift())        # essai 7 : pas de promotion pendant un décrochage
        promoted |= MANUAL_FILTERS
        variants_on = self.cfg.variants_enabled and self.cfg.shadow_enabled and not dry_run

        calendar = self.macro_events(now)
        blackout = newsmod.in_blackout(now, calendar, self.cfg.news_blackout_before_minutes,
                                       self.cfg.news_blackout_after_minutes)
        if blackout:
            log.info("Blackout macro : %s à %s UTC — aucun signal", blackout.name, blackout.at.strftime("%H:%M"))
            self._touch_state(now, note=f"blackout {blackout.name}")
            if not dry_run:
                self.write_report()        # le site doit voir le passage, sinon il affiche « Bot en retard »
            return []
        if now.hour in avoid_hours:
            log.info("Tranche horaire %02dh UTC évitée (apprentissage)", now.hour)
            self._touch_state(now, note="tranche évitée")
            if not dry_run:
                self.write_report()
            return []

        news_cache: dict[str, list[newsmod.NewsItem]] = {}
        context = self.correlation_context(now) if self.cfg.correlation_enabled else {}
        caution = self.post_event_caution(now, calendar)
        scan_cfg = self.cfg
        if caution:
            # Lendemain de FOMC / CPI / emploi : les tendances lentes sont peu fiables (repositionnement),
            # on exige un critère de plus et on suspend l'horizon 3 h.
            scan_cfg = replace(self.cfg, min_criteria=self.cfg.min_criteria + 1, min_score=self.cfg.min_score + 1.0)
            log.info("Prudence post-événement (%s, %s UTC) : %d critères exigés, horizon 3 h suspendu",
                     caution.name, caution.at.strftime("%d/%m %H:%M"), scan_cfg.min_criteria)
        if "confiance_moyenne" in promoted and scan_cfg.min_confidence == "fort":
            scan_cfg = replace(scan_cfg, min_confidence="moyen")
        # (horizon, base en minutes, variante testée en fantôme ou None pour un signal réel)
        horizons: list[tuple[str, int, str | None]] = [("1h", 5, None)]
        long_key = f"{self.cfg.long_horizon_base_minutes * 12 // 60}h"
        if self.cfg.scan_bases:
            # réglage imposé (mode halal : bougie 1 h, horizon ~12 h) : ni horizon standard ni variante
            horizons = [("1h" if b == 5 else f"{b * 12 // 60}h", b, None) for b in self.cfg.scan_bases]
        elif not caution:
            if self.cfg.long_horizon_enabled or "horizon_3h" in promoted:
                horizons.append((long_key, self.cfg.long_horizon_base_minutes, None))
            elif variants_on:
                horizons.append((long_key, self.cfg.long_horizon_base_minutes, "horizon_3h"))
        # Bitcoin d'abord : sa direction sert de contexte à l'Ethereum
        ordered = sorted(self.cfg.assets.values(), key=lambda a: 0 if a.key == "bitcoin" else 1)
        for asset in ordered:
            trial_key = f"essai_{asset.key}" if asset.trial and f"essai_{asset.key}" not in promoted else None
            if trial_key and not variants_on:
                log.info("%s : actif à l'essai, suivi en silence uniquement", asset.label)
                continue
            session_variant = None
            if asset.session_utc and not (asset.session_utc[0] <= now.hour < asset.session_utc[1]):
                ext = (self.cfg.variant_extended_sessions or {}).get(asset.key)
                in_ext = bool(ext) and ext[0] <= now.hour < ext[1]
                if in_ext and "hors_session" in promoted:
                    pass                                   # variante promue : traitée comme la session normale
                elif in_ext and variants_on:
                    session_variant = "hors_session"       # testée en fantôme, jamais notifiée
                else:
                    log.info("%s : hors session de trading configurée", asset.label)
                    continue
            own_event = newsmod.in_blackout(now, calendar, self.cfg.news_blackout_before_minutes,
                                            self.cfg.news_blackout_after_minutes, asset_key=asset.key)
            if own_event:
                log.info("%s : annonce propre à l'actif (%s) → pas de signal", asset.label, own_event.name)
                continue
            weights = self._weights_for(adj, asset.key)
            # Avant l'ouverture américaine : un trade ouvert maintenant subirait le pic de l'ouverture.
            # Ces entrées sont suivies en silence (variante), sauf si la variante a été promue.
            pre_open = (asset.session_utc is not None and PRE_OPEN not in promoted
                        and self._before_us_open(now))
            if pre_open and not trial_key and not session_variant and not variants_on:
                log.info("%s : juste avant l'ouverture américaine → pas de signal", asset.label)
                continue
            # Une seule variante à la fois : un actif à l'essai n'est testé que dans ses réglages normaux,
            # et hors session seul l'horizon standard est testé, pour que les statistiques de chaque
            # variante ne mélangent pas deux changements.
            asset_horizons = horizons
            if asset.key in self.cfg.long_horizon_own_variant and not self.cfg.scan_bases and not caution:
                # horizon 3 h jugé pour cet actif seul : réel s'il a fait ses preuves ici, sinon testé en ombre
                own = f"horizon_3h_{asset.key}"
                rest = [x for x in horizons if x[1] != self.cfg.long_horizon_base_minutes]
                if self.cfg.long_horizon_enabled or own in promoted:
                    asset_horizons = rest + [(long_key, self.cfg.long_horizon_base_minutes, None)]
                elif variants_on:
                    asset_horizons = rest + [(long_key, self.cfg.long_horizon_base_minutes, own)]
                else:
                    asset_horizons = rest
            if trial_key:
                plan = [(h, base, trial_key) for h, base, v in asset_horizons if v is None and not session_variant]
            elif session_variant:
                plan = [(h, base, session_variant) for h, base, v in asset_horizons if base == 5 and v is None]
            elif pre_open:
                plan = [(h, base, PRE_OPEN) for h, base, v in asset_horizons if v is None]
            else:
                plan = list(asset_horizons)
            if not plan:
                continue
            blocked = {h: self._scan_block(asset, h, base, variant, all_sigs, now) for h, base, variant in plan}
            # Juste après un stop, l'actif est bloqué (refroidissement) : la reprise est testée en silence
            # (variante « reprise_apres_stop »), ou autorisée si la variante a fait ses preuves.
            for i, (h, base, variant) in enumerate(plan):
                if variant is None and blocked[h] and all(r.startswith(POST_STOP_REASON) for r in blocked[h]):
                    if RESTART in promoted:
                        blocked[h] = []
                    elif variants_on:
                        plan[i] = (h, base, RESTART)
                        blocked[h] = self._variant_block(asset.key, RESTART, h, all_sigs, now)
            if all(blocked.values()):
                # (motifs du premier horizon : « 1h » pour le bot principal, « 12h » pour le mode halal)
                log.info("%s : pas de scan (%s)", asset.label, "; ".join(next(iter(blocked.values()))))
                continue
            try:
                raw = market.fetch_candles_5m(asset, days=self.cfg.scan_days)
            except ProviderError as exc:
                log.warning("%s : données indisponibles (%s)", asset.label, exc)
                continue
            candles = ind.closed_candles(raw, int(now.timestamp()), 300)
            if not candles or now.timestamp() - candles[-1].ts > self.cfg.max_candle_age_minutes * 60:
                log.info("%s : dernière bougie clôturée trop ancienne (marché fermé ?)", asset.label)
                continue

            news_ctx = risk = None
            for hkey, base, variant in plan:
                if blocked[hkey]:
                    log.info("%s [%s] : %s", asset.label, hkey, "; ".join(blocked[hkey]))
                    continue
                a = assess(asset, candles, scan_cfg, weights, base_minutes=base, context=context)
                if asset.key == "bitcoin" and base == 5:
                    context["btc_dir"] = a.direction if a.direction else self._quick_direction(candles)
                if a.direction is None:
                    log.info("%s [%s] : %s", asset.label, hkey, "; ".join(a.reasons_rejected) or "aucune direction")
                    continue
                if self.cfg.long_only and a.direction != "long":
                    log.info("%s [%s] : tendance baissière, achat seulement → pas de signal", asset.label, hkey)
                    continue
                stubborn = self._direction_block(asset.key, a.direction, all_sigs, now)
                if stubborn and variant is None and RESTART not in promoted:
                    if variants_on and not self._variant_block(asset.key, RESTART, hkey, all_sigs, now):
                        variant = RESTART          # même sens qu'un stop récent : testé en silence
                    else:
                        log.info("%s [%s] : %s", asset.label, hkey, stubborn)
                        continue
                if news_ctx is None:
                    items: list[newsmod.NewsItem] = []
                    for c in NEWS_CATEGORIES.get(asset.key, ["macro"]):
                        if c not in news_cache:
                            news_cache[c] = newsmod.fetch_news([c], self.cfg.news_lookback_minutes, now)
                        items += news_cache[c]
                    risk, hits = newsmod.risk_score(items, asset.news_keywords)
                    news_ctx = ("actualité calme sur les 2 dernières heures" if risk == 0
                                else f"actualité à surveiller (score {risk}) : " + " | ".join(hits[:2]))
                if risk is not None and risk > self.cfg.max_news_risk_score:
                    log.info("%s [%s] : actualité incertaine (score %d) → pas de signal", asset.label, hkey, risk)
                    continue
                if caution:
                    news_ctx = f"prudence post-{caution.name} : critères renforcés · " + (news_ctx or "")
                sig, why = build_signal(asset, a, scan_cfg, news_ctx, now)
                if sig is not None:
                    sig.meta["price_time"] = self._candle_close_iso(candles)
                if sig is None:
                    log.info("%s [%s] : pas de signal (%s)", asset.label, hkey, "; ".join(why))
                    if self.cfg.shadow_enabled and not dry_run and base == 5 and not variant:
                        self._maybe_shadow(asset, a, news_ctx, now, all_sigs, scan_cfg)
                    continue
                if variant:
                    # même exigence qu'un signal réel, mais suivi en silence pour mesurer la variante
                    self._record_shadow(sig, variant, all_sigs)
                    log.info("%s [%s] : variante « %s » testée en fantôme (id %s)", asset.label, hkey, variant, sig.id)
                    continue
                if self.cfg.variants_enabled:
                    # Filtres testés hors échantillon : le signal est marqué, et écarté seulement si le
                    # filtre a fait ses preuves sur les trades marqués depuis sa mise en place
                    flags = []
                    if ctxmod.in_us_open_window(asset.key, now):
                        flags.append("sans_ouverture_us")
                    hits = ctxmod.context_hits(sig.meta.get("ctx"), adj.get("context"))
                    if hits:
                        flags.append("filtre_contexte")
                        sig.meta["ctx_avoid"] = hits
                    if asset.key == "gold" and base == 5 and ctxmod.stretched(candles, sig.direction):
                        flags.append("sans_etirement_or")
                    if asset.key == "gold" and base == 5 and ctxmod.day_limit_hit(asset.key, all_sigs, now):
                        flags.append("limites_jour_or")
                    if base == 5 and bot_model.rejects(sig):
                        flags.append("modele_arbres")
                    if asset.key in SHADOW_ASSETS:
                        flags.append("bot_en_ombre")
                    if asset.key == "nasdaq" and vix.blocked(self.store.dir, now):
                        flags.append(vix.FLAG)     # essai 81 : lendemain d'un bond du VIX ≥ 10 %
                    if asset.key == "nasdaq":
                        hit, sig.meta["filters_known"] = self._bot_filters(asset, sig, candles, now)
                        flags += hit               # essais 82 et 83 : notés seulement, jamais appliqués seuls
                    sig.meta["filters"] = flags
                    sig.meta["filters_checked"] = True
                    applied = [f for f in flags if f in promoted]
                    if applied:
                        if not dry_run:
                            self._record_shadow(sig, applied[0], all_sigs)
                        log.info("%s [%s] : écarté par le filtre « %s » (suivi en silence)", asset.label, hkey, applied[0])
                        continue
                # PC allumé qui calcule le bot (mt5_bot) : ce sont les prix MT5 qui décident (20/10/2026)
                owner = "github" if dry_run else pc_link.entry_owner(
                    os.environ.get(pc_link.VAR), "bot", int(parse_iso(sig.created_at).timestamp()), sig.direction,
                    now.timestamp(), window=1800)          # bot : même idée à une demi-heure près
                if owner == "absent":
                    log.info("%s [%s] : pas de signal sur les prix MT5 du PC → rien d'annoncé", asset.label, hkey)
                    continue
                if owner == "pc":
                    sig.meta["pc"] = True
                produced.append(sig)
                all_sigs.append(sig)
                sizing = None
                if not dry_run:
                    # même idée déjà calculée par le PC : la Simulation prend le trade du PC (PC_TRADES), pas les deux
                    sizing = None if owner == "pc" else self.portfolio.on_open(sig, asset)
                    sig.meta["sim"] = sizing
                    self.store.add_signal(sig)
                if owner != "pc":                     # « wait » : le PC ne calcule pas le bot, on n'attend pas
                    self._notify_signal(sig, sizing, now=now, avis=not dry_run)
                log.info("%s [%s] : signal %s %s émis (id %s)", asset.label, hkey, sig.direction, sig.entry, sig.id)
        self._touch_state(now, note=f"{len(produced)} signal(aux)")
        if not dry_run:
            self.write_report()
        return produced

    # --------------------------------------------------------- messages Telegram
    def _asset_stats(self, asset_key: str) -> dict[str, Any]:
        """Trades notifiés et clôturés sur cet actif : base de la ligne « Historique » du signal."""
        closed = [s for s in self.store.history() if s.asset == asset_key and s.source != "shadow" and s.status != "open"]
        return {"n": len(closed), "tp": sum(1 for s in closed if s.status == "tp"),
                "sl": sum(1 for s in closed if s.status == "sl"),
                "win_rate": win_rate(closed), "neutral_win_rate": neutral_win_rate(closed)}

    def _digits(self, asset_key: str) -> int:
        asset = self.cfg.assets.get(asset_key)
        return max(2, asset.price_decimals) if asset else 2

    def _signal_text(self, sig: Signal, sizing: dict[str, Any] | None, header: str | None = None,
                     now: datetime | None = None) -> str:
        cur = self.portfolio.data.get("currency", self.cfg.portfolio_currency)
        asset = self.cfg.assets.get(sig.asset)
        return msg.signal_text(sig, self.cfg.timezone, header=header, now=now, digits=self._digits(sig.asset),
                               tick=asset.tick_size if asset else None,
                               history=msg.history_line(sig.asset_label, self._asset_stats(sig.asset)),
                               sim=msg.sizing_line(sizing, cur))

    def _notify_signal(self, sig: Signal, sizing: dict[str, Any] | None, header: str | None = None,
                       footer: str | None = None, now: datetime | None = None, avis: bool = False) -> str:
        text = self._signal_text(sig, sizing, header=header, now=now)
        if footer:
            text += "\n\n" + footer
        data = None
        if avis:
            data = self._avis(sig.id, "bot", sig.asset, sig.direction, sig.entry, sig.stop_loss, sig.take_profit,
                              "TP, SL ou expiration du signal", parse_iso(sig.created_at))
        notify(text, html=True, key=sig.id, buttons=msg.site_buttons(self.cfg.site_url, sig.asset), avis=data)
        return text

    def _avis(self, sid: str, strat: str, asset_key: str, direction: str, entry: float, stop: float,
              target: float | None, exit_txt: str, created: datetime) -> dict[str, Any] | None:
        """Signal réel pour l'agent IA (dépôt privé), envoyé avec le message Telegram ; rien sans jeton."""
        if not os.environ.get("AGENT_DISPATCH_TOKEN"):
            return None
        until = created.timestamp()
        rows = [[c.ts, c.open, c.high, c.low, c.close] for c in self.store.load_candles(asset_key) if c.ts < until]
        asset = self.cfg.assets.get(asset_key)
        return {"id": sid, "strategie": strat, "asset": asset_key, "asset_label": asset.label if asset else asset_key,
                "direction": direction, "entry": entry, "stop_loss": stop, "take_profit": target, "sortie": exit_txt,
                "created_at": iso(created), "candles_5m": rows[-288:]}

    def _notify_outcome(self, sig: Signal, row: dict[str, Any] | None) -> None:
        if (sig.meta or {}).get("pc") and pc_link.alive(os.environ.get(pc_link.VAR), utcnow().timestamp()):
            return                                     # annoncé par le PC : c'est lui qui donne la sortie MT5
        if (sig.meta or {}).get("manual_exit"):
            # déjà arrêté à la main : la fin réelle est donnée pour information, sans son
            notify(msg.after_manual_text(sig, digits=self._digits(sig.asset)), html=True, silent=True, reply_to=sig.id)
            return
        cur = self.portfolio.data.get("currency", self.cfg.portfolio_currency)
        visible = sorted((s for s in self.store.history() if s.source != "shadow" and s.closed_at),
                         key=lambda s: s.closed_at)
        text = msg.outcome_text(sig, row, cur, streak=msg.streak_text(visible), digits=self._digits(sig.asset),
                                initial=float(self.portfolio.data.get("balance_initial") or 0) or None)
        if self.TOPSTEP:
            text += self._topstep_line(sig)
        text += "\nMT5 démo : résultat dans l'onglet Démo MT5"
        notify(text, html=True, reply_to=sig.id)

    def _topstep_line(self, sig: Signal) -> str:
        """« Topstep : +48,00 $ (3 MNQ) · balance 50 048,00 $ » si ce trade est dans le compte Topstep."""
        try:
            data = self.topstep_update()
            r = next((t for t in data["trades"] if t["id"] == sig.id), None)
            if not r:
                sk = next((t for t in data.get("skipped", []) if t["id"] == sig.id), None)
                return f"\n🏁 Topstep : pas pris, {msg.esc(sk['reason'])}" if sk else ""
            return (f"\n🏁 Topstep : <b>{msg.money(r['pnl'], '$', sign=True)}</b> ({r['contracts']} {r['symbol']}) · "
                    f"balance {msg.money(r['balance_after'], '$')} · perte maximale {msg.money(data['mll'], '$')}")
        except Exception:  # noqa: BLE001
            log.exception("ligne Topstep")
            return ""

    @staticmethod
    def _candle_close_iso(candles: list) -> str:
        """Heure de clôture de la dernière bougie 5 min : l'heure du prix de référence du signal."""
        return iso(datetime.fromtimestamp(candles[-1].ts + 300, tz=timezone.utc))

    @staticmethod
    def _weights_for(adj: dict[str, Any], asset_key: str) -> dict[str, float] | None:
        """Poids appris pour cet actif : socle global, corrigé pour l'actif s'il a assez de preuves."""
        return (adj.get("weights_by_asset") or {}).get(asset_key) or adj.get("weights") or None

    def _before_us_open(self, now: datetime) -> bool:
        """Dans l'heure qui précède l'ouverture de Wall Street (jusqu'à quelques minutes après)."""
        open_ts = ind.us_open_ts(int(now.timestamp()))
        t = now.timestamp()
        return open_ts - self.cfg.pre_open_minutes * 60 <= t < open_ts + self.cfg.pre_open_after_minutes * 60

    def _scan_block(self, asset, horizon: str, base: int, variant: str | None, all_sigs: list[Signal],
                    now: datetime) -> list[str]:
        if base != 5 and not asset.long_horizon:
            return ["horizon 3 h désactivé pour cet actif"]
        if variant:
            return self._variant_block(asset.key, variant, horizon, all_sigs, now)
        return self._policy_block(asset.key, all_sigs, now, horizon=horizon)

    @staticmethod
    def _same_horizon(s: Signal, horizon: str) -> bool:
        """Le signal vient-il du scan de cet horizon ? Les sorties élargies (signals.EXIT_OVERRIDE) changent l'étiquette
        (« 24h » sur le Nasdaq) : sans cette équivalence, « un seul signal ouvert », le plafond du jour et le délai entre
        deux signaux ne s'appliquaient plus au Nasdaq (14/10 au 27/12/2026, audit)."""
        label = s.horizon or "1h"
        wide = signals.EXIT_OVERRIDE.get(s.asset)
        return label == horizon or bool(wide and label == signals.short_horizon(wide[2]))

    def _variant_block(self, asset_key: str, variant: str, horizon: str, all_sigs: list[Signal],
                       now: datetime) -> list[str]:
        """Contraintes d'une variante en test : les mêmes que pour un signal réel, sur ses propres fantômes."""
        today = now.astimezone(self.tz).date()
        # compteurs propres à la variante : les fantômes « faibles » ne doivent pas l'évincer
        mine = sorted((s for s in all_sigs if s.asset == asset_key and s.source == "shadow"
                       and (s.meta or {}).get("variant") == variant and self._same_horizon(s, horizon)),
                      key=lambda s: s.created_at)
        reasons = []
        if sum(1 for s in mine if parse_iso(s.created_at).astimezone(self.tz).date() == today) >= self.cfg.shadow_max_per_asset_per_day:
            reasons.append("plafond quotidien de la variante atteint")
        if any(s.status == "open" for s in mine):
            reasons.append(f"variante « {variant} » déjà ouverte sur cet actif")
        if mine and now - parse_iso(mine[-1].created_at) < timedelta(minutes=self.cfg.cooldown_minutes):
            reasons.append("délai de refroidissement de la variante")
        return reasons

    def _record_shadow(self, sig: Signal, variant: str, all_sigs: list[Signal]) -> Signal:
        sig.source = "shadow"
        sig.meta["variant"] = variant
        self.store.add_shadow(sig)
        all_sigs.append(sig)
        return sig

    def _maybe_shadow(self, asset, a, news_ctx: str, now: datetime, all_sigs: list[Signal],
                      cfg: Config | None = None) -> Signal | None:
        """Signal fantôme : même construction TP / SL, seuils de confiance relâchés, jamais notifié.

        Étiquette « confiance_moyenne » s'il aurait passé la barre « moyen » (variante testée pour
        une éventuelle promotion), « faible » sinon (sert seulement à l'apprentissage)."""
        cfg = cfg or self.cfg
        if a.direction is None or a.n_criteria < self.cfg.shadow_min_criteria:
            return None
        today = now.astimezone(self.tz).date()
        mine = [s for s in all_sigs if s.asset == asset.key and s.source == "shadow"]
        if sum(1 for s in mine if parse_iso(s.created_at).astimezone(self.tz).date() == today) >= self.cfg.shadow_max_per_asset_per_day:
            return None
        if sum(1 for s in mine if s.status == "open") >= self.cfg.shadow_max_open_per_asset:
            return None
        sig, variant = None, "faible"
        if cfg.min_confidence == "fort":
            sig, _ = build_signal(asset, a, replace(cfg, min_confidence="moyen"), news_ctx, now)
            variant = "confiance_moyenne" if sig is not None else "faible"
        if sig is None:
            relaxed = copy.copy(cfg)
            relaxed.min_criteria = self.cfg.shadow_min_criteria
            relaxed.min_score = 0.0
            relaxed.min_confidence = "moyen"
            sig, why = build_signal(asset, a, relaxed, news_ctx, now)
            variant = "faible"
        if sig is None:
            return None
        self._record_shadow(sig, variant, all_sigs)
        log.info("%s : signal fantôme %s %s (id %s, %d critères)", asset.label, sig.direction, sig.entry, sig.id, sig.score and a.n_criteria)
        return sig

    def _bot_filters(self, asset, sig: Signal, candles: list, now: datetime) -> tuple[list[str], list[str]]:
        try:
            hours = market.fetch_candles_1h_long(asset)
        except (ProviderError, ValueError):
            hours = []
        zone = self.store.lab_shadow().get("noise_area_v2:nasdaq", {}).get("trades")
        try:
            return bot_filters.flags(sig.direction, sig.entry, now.timestamp(), candles, hours, zone)
        except Exception:                                   # une mesure ratée ne doit jamais bloquer un signal
            log.exception("filtres du bot Nasdaq non notés")
            return [], []

    def _policy_block(self, asset_key: str, all_sigs: list[Signal], now: datetime, horizon: str = "1h") -> list[str]:
        """Raisons de ne pas chercher de signal sur cet actif pour cet horizon (liste vide = autorisé)."""
        reasons = []
        today = now.astimezone(self.tz).date()
        visible = [s for s in all_sigs if s.asset == asset_key and s.source != "shadow"]
        # un trade arrêté à la main n'est plus qu'un suivi silencieux : il ne bloque pas un nouveau signal
        live = lambda s: s.status == "open" and not (s.meta or {}).get("manual_exit")  # noqa: E731
        mine = sorted((s for s in visible if self._same_horizon(s, horizon)), key=lambda s: s.created_at)
        todays = [s for s in mine if parse_iso(s.created_at).astimezone(self.tz).date() == today]
        cap = self.cfg.max_signals_per_asset_per_day if horizon == "1h" else self.cfg.max_long_signals_per_asset_per_day
        if len(todays) >= cap:
            reasons.append(f"maximum quotidien atteint ({cap}, horizon {horizon})")
        losses_today = sum(1 for s in visible if s.status == "sl" and parse_iso(s.created_at).astimezone(self.tz).date() == today)
        if losses_today >= self.cfg.max_losses_per_asset_per_day:
            reasons.append(f"protection quotidienne : {self.cfg.max_losses_per_asset_per_day} stops déjà touchés")
        if any(live(s) for s in mine):
            reasons.append(f"un signal {horizon} est déjà ouvert sur cet actif")
        if sum(1 for s in all_sigs if live(s) and s.source != "shadow") >= self.cfg.max_open_signals:
            reasons.append(f"plafond de signaux ouverts atteint ({self.cfg.max_open_signals})")
        if mine:
            last = mine[-1]
            if now - parse_iso(last.created_at) < timedelta(minutes=self.cfg.cooldown_minutes):
                reasons.append("délai de refroidissement en cours")
        # Après un stop (quel que soit l'horizon), délai compté depuis la clôture, pas depuis l'émission.
        last_sl = max((parse_iso(s.closed_at) for s in visible if s.status == "sl" and s.closed_at), default=None)
        if last_sl and now - last_sl < timedelta(minutes=self.cfg.cooldown_after_loss_minutes):
            reasons.append("stop touché récemment sur cet actif : délai de refroidissement")
        return reasons

    def _direction_block(self, asset_key: str, direction: str, all_sigs: list[Signal], now: datetime) -> str | None:
        """Ne pas s'obstiner : après un stop dans un sens, pas de nouveau signal dans ce sens pendant N minutes."""
        minutes = self.cfg.same_direction_after_loss_minutes
        if minutes <= 0:
            return None
        recent = [s for s in all_sigs if s.asset == asset_key and s.source != "shadow" and s.status == "sl"
                  and s.direction == direction and s.closed_at
                  and now - parse_iso(s.closed_at) < timedelta(minutes=minutes)]
        if not recent:
            return None
        since = int((now - parse_iso(max(s.closed_at for s in recent))).total_seconds() // 60)
        return (f"stop {direction} touché il y a {since} min sur cet actif : pas de nouvelle tentative "
                f"dans le même sens avant {minutes} min")

    def post_event_caution(self, now: datetime, events: list[newsmod.MacroEvent]) -> newsmod.MacroEvent | None:
        """Événement majeur (FOMC, CPI, emploi) passé depuis moins de N heures : marché en repositionnement."""
        hours = self.cfg.post_event_caution_hours
        if hours <= 0:
            return None
        major = [ev for ev in events if ev.impact == "high" and not ev.assets and MAJOR_EVENT_RE.search(ev.name)
                 and timedelta(0) <= now - ev.at <= timedelta(hours=hours)]
        return max(major, key=lambda ev: ev.at) if major else None

    @staticmethod
    def _quick_direction(candles_5m: list) -> str | None:
        closes = [c.close for c in candles_5m]
        e20 = ind.ema(closes, 20)
        e50 = ind.ema(closes, 50)
        if e20[-1] is None or e50[-1] is None:
            return None
        if e20[-1] > e50[-1] * 1.0005:
            return "long"
        if e20[-1] < e50[-1] * 0.9995:
            return "short"
        return None

    # ------------------------------------------------------- simulation
    def set_balance(self, balance: float, risk_pct: float | None = None, now: datetime | None = None) -> dict[str, Any]:
        data = self.portfolio.set_balance(balance, risk_pct, now)
        self.write_report()
        return data

    # ------------------------------------------------------- contexte marché
    def correlation_context(self, now: datetime) -> dict[str, Any]:
        """Variations récentes des marchés meneurs (VIX 15 min, DXY et taux 10 ans sur 1 h)."""
        ctx: dict[str, Any] = {}
        for key, minutes, field in (("vix", 15, "vix_ret15"), ("dxy", 60, "dxy_ret60"), ("tnx", 60, "tnx_ret60")):
            try:
                candles = ind.closed_candles(market.fetch_leader_candles(key), int(now.timestamp()), 300)
                if candles and now.timestamp() - candles[-1].ts <= 30 * 60:
                    ctx[field] = ind.pct_change(candles, minutes)
            except ProviderError as exc:
                log.info("marché meneur %s indisponible (%s)", key, exc)
        return ctx

    def macro_events(self, now: datetime) -> list[newsmod.MacroEvent]:
        """Calendrier : événements manuels + rapport emploi + calendrier économique en ligne (cache)."""
        events = newsmod.load_calendar(self.store.calendar()) + newsmod.recurring_macro_events(now)
        try:
            events += calmod.fetch_events(self.store.calendar_cache_file)
        except Exception as exc:  # noqa: BLE001 — le calendrier ne doit jamais bloquer un passage
            log.warning("calendrier économique : %s", exc)
        return events

    def agenda(self, now: datetime | None = None, days: int = 7) -> list[dict[str, Any]]:
        """Annonces des `days` prochains jours pour le site, sans réseau : calendrier manuel (CPI, Fed),
        dates officielles du rapport emploi et dernier calendrier économique téléchargé (prévisions)."""
        now = now or utcnow()
        events = newsmod.load_calendar(self.store.calendar()) + calmod.load_cache(self.store.calendar_cache_file)
        for k in range(days + 1):
            events += newsmod.recurring_macro_events(now + timedelta(days=k))
        end = now + timedelta(days=days)
        out, seen = [], set()
        for e in sorted(events, key=lambda e: e.at):
            if not (now - timedelta(hours=2) <= e.at <= end) or e.impact == "low":
                continue
            if e.name[:4] in OTHER_CURRENCIES:
                continue                                  # autres devises (CAD, JPY…) : sans effet sur nos actifs
            key = (e.at, e.name.split(" (")[0].lower())
            if key in seen:
                continue
            seen.add(key)
            out.append({"name": e.name, "at": iso(e.at), "impact": e.impact, "assets": list(e.assets or ()),
                        "blackout": e.impact == "high"})
        return out[:30]

    def _touch_state(self, now: datetime, note: str = "") -> None:
        st = self.store.state()
        st["last_scan"] = iso(now)
        st["last_scan_note"] = note
        self.store.save_state(st)

    # ----------------------------------------------------------------- track
    def track(self, now: datetime | None = None) -> list[Signal]:
        """Met à jour les signaux ouverts (notifiés, manuels et fantômes). Renvoie ceux clôturés."""
        now = now or utcnow()
        open_sigs = self.store.open_signals()
        shadow = self.store.open_shadow()
        if not open_sigs and not shadow:
            return []
        cache: dict[str, tuple[list | None, float | None]] = {}

        def market_data(asset):
            if asset.key not in cache:
                candles = price = None
                try:
                    candles = market.fetch_candles_1m(asset)
                except ProviderError as exc:
                    log.warning("%s : bougies 1 min indisponibles (%s)", asset.label, exc)
                try:
                    price = market.fetch_price(asset)
                except ProviderError as exc:
                    log.warning("%s : prix indisponible (%s)", asset.label, exc)
                cache[asset.key] = (candles, price)
            return cache[asset.key]

        closed: list[Signal] = []
        remaining: list[Signal] = []
        for sig in open_sigs:
            asset = self.cfg.assets[sig.asset]
            candles, price = market_data(asset)
            done = update_signal(sig, candles, price, now, asset.cost_pct)
            if done is None:
                remaining.append(sig)
            else:
                closed.append(done)
                self.store.append_history(done)
                row = self.portfolio.on_close(done, asset)
                self._notify_outcome(done, row)
        self.store.save_open(remaining)

        remaining_shadow: list[Signal] = []
        closed_shadow = 0
        for sig in shadow:
            asset = self.cfg.assets[sig.asset]
            candles, price = market_data(asset)
            done = update_signal(sig, candles, price, now, asset.cost_pct)
            if done is None:
                remaining_shadow.append(sig)
            else:
                closed_shadow += 1
                self.store.append_history(done)
        self.store.save_shadow(remaining_shadow)
        if closed_shadow:
            log.info("%d signal(aux) fantôme(s) clôturé(s)", closed_shadow)

        if closed or closed_shadow:
            self._relearn()
            self.write_report()
        st = self.store.state()
        st["last_track"] = iso(now)
        self.store.save_state(st)
        return closed

    def _relearn(self) -> dict[str, Any]:
        """Recalcule entièrement les poids à partir de tous les trades clôturés (réels, fantômes,
        backtest) et annonce les variantes promues ou retirées."""
        before = set(self.store.adjustments().get("promoted_variants") or [])
        sample = self.store.history()
        if self.cfg.learn_from_backtest:
            sample = sample + self.store.backtest_trades()
        adj = learn(sample, self.cfg)
        self.store.save_adjustments(adj)
        if self.cfg.variants_enabled:
            after = set(adj.get("promoted_variants") or [])
            for key in sorted(after - before):
                v = adj["variants"][key]
                notify(f"🧪 VARIANTE PROMUE : {v['label']}\nSur {v['n']} trades suivis en silence, elle fait au moins "
                       f"aussi bien que les signaux réels ({v['mean_net_r']:+.2f} R net par trade). "
                       f"Elle passe désormais en signaux réels.")
            for key in sorted(before - after):
                v = (adj.get("variants") or {}).get(key, {"label": key})
                notify(f"🧪 VARIANTE RETIRÉE : {v['label']}\nSes résultats sont repassés sous ceux des signaux "
                       f"réels : elle retourne en test silencieux.")
        return adj

    # ---------------------------------------------------------------- manuel
    @staticmethod
    def _apply_custom_levels(sig: Signal, asset, take_profit: float | None, stop_loss: float | None) -> list[str]:
        """Remplace l'objectif et/ou le stop calculés par ceux demandés. Renvoie les mentions à afficher."""
        entry = sig.entry
        tp = round_to_tick(float(take_profit), asset.tick_size) if take_profit is not None else sig.take_profit
        sl = round_to_tick(float(stop_loss), asset.tick_size) if stop_loss is not None else sig.stop_loss
        side = "au-dessus" if sig.direction == "long" else "en dessous"
        other = "en dessous" if sig.direction == "long" else "au-dessus"
        ok_tp = tp > entry if sig.direction == "long" else tp < entry
        ok_sl = sl < entry if sig.direction == "long" else sl > entry
        if not ok_tp:
            raise ValueError(f"pour un {sig.direction}, l'objectif ({tp:g}) doit être {side} de l'entrée ({entry:g})")
        if not ok_sl:
            raise ValueError(f"pour un {sig.direction}, le stop ({sl:g}) doit être {other} de l'entrée ({entry:g})")
        sig.take_profit, sig.stop_loss = tp, sl
        risk = abs(entry - sl)
        sig.risk_reward = round(abs(tp - entry) / risk, 2) if risk else 0.0
        mentions = []
        if take_profit is not None:
            mentions.append(f"objectif imposé {tp:g}")
        if stop_loss is not None:
            mentions.append(f"stop imposé {sl:g}")
        return mentions

    def manual(self, asset_key: str, direction: str, now: datetime | None = None, note: str = "",
               take_profit: float | None = None, stop_loss: float | None = None) -> Signal:
        """Signal demandé par l'utilisateur. Objectif et stop calibrés par le bot, ou imposés si fournis."""
        from dataclasses import replace

        now = now or utcnow()
        if asset_key not in self.cfg.assets:
            raise ValueError(f"actif inconnu : {asset_key}")
        if direction not in ("long", "short"):
            raise ValueError("direction attendue : long ou short")
        asset = self.cfg.assets[asset_key]
        raw = market.fetch_candles_5m(asset, days=5)
        candles = ind.closed_candles(raw, int(now.timestamp()), 300) or raw
        a = assess(asset, candles, self.cfg)
        price_time = self._candle_close_iso(candles)
        try:
            a.price = market.fetch_price(asset)
            price_time = None                    # cotation instantanée : son âge exact n'est pas connu
        except ProviderError:
            pass
        a = replace(a, direction=direction, reasons_rejected=[])
        relaxed = copy.copy(self.cfg)
        relaxed.min_criteria = 0
        relaxed.min_score = 0.0
        relaxed.min_confidence = "moyen"
        relaxed.min_resolution_probability = 0.0
        relaxed.min_tp_to_cost_ratio = 0.0  # décision explicite de l'utilisateur : on avertit, on ne bloque pas
        # les niveaux clés ne doivent pas empêcher une demande explicite : on garde le calibrage sur le range
        a = replace(a, support=None, resistance=None)
        sig, why = build_signal(asset, a, relaxed, f"demande manuelle{(' : ' + note) if note else ''}", now)
        if sig is None:
            raise RuntimeError("impossible de construire des niveaux réalistes : " + "; ".join(why))
        sig.source = "manual"
        sig.confidence = "manuel"
        if price_time:
            sig.meta["price_time"] = price_time
        custom = self._apply_custom_levels(sig, asset, take_profit, stop_loss) if (take_profit is not None or stop_loss is not None) else []
        crit = ", ".join(sig.criteria) if sig.criteria else "aucun"
        sig.rationale = (f"Demande manuelle {direction}. Critères du bot alignés dans ce sens : {crit}. " + sig.rationale.split(". ", 1)[-1])
        if custom:
            # le calibrage automatique (fractions du range, probabilité de résolution) ne décrit plus
            # les niveaux réellement suivis : on le retire pour ne pas induire en erreur
            sig.rationale = re.sub(r",\s*TP = .*?probabilité de résolution[^.]*\.", ".", sig.rationale)
            sig.rationale += f" Niveaux fournis par vous : {', '.join(custom)} (rapport gain/risque {sig.risk_reward})."
            sig.meta["custom_levels"] = True
        tp_pct = abs(sig.take_profit - sig.entry) / sig.entry * 100.0
        if asset.cost_pct > 0 and tp_pct < self.cfg.min_tp_to_cost_ratio * asset.cost_pct:
            sig.rationale += f" ⚠️ Cible petite face aux coûts estimés ({tp_pct:.2f} % pour {asset.cost_pct:.2f} % de frais)."
        sizing = self.portfolio.on_open(sig, asset)
        sig.meta["sim"] = sizing
        self.store.add_signal(sig)
        self._notify_signal(sig, sizing, header="🖐️ <b>TRADE MANUEL</b>" + (" · niveaux fournis par vous" if custom else ""))
        self.write_report()
        return sig

    # ------------------------------------------------------------ arrêt manuel
    def eur_rate(self) -> float | None:
        """Dollars par euro (EUR/USD), pour les montants en euros ; None si indisponible."""
        try:
            return yahoo.fetch_price("EURUSD=X")
        except ProviderError:
            pass
        if "euro" in self.cfg.assets:
            try:
                return market.fetch_price(self.cfg.assets["euro"])
            except ProviderError:
                pass
        return None

    def find_open(self, ref: str | None) -> Signal:
        """Trade ouvert désigné par son identifiant (ou son début), ou par son actif ; sans référence,
        le seul trade ouvert. Les trades déjà arrêtés à la main sont exclus."""
        sigs = [s for s in self.store.open_signals() if not (s.meta or {}).get("manual_exit")]
        if not sigs:
            raise ValueError("aucun trade ouvert à arrêter")
        if not ref:
            if len(sigs) == 1:
                return sigs[0]
            raise ValueError("plusieurs trades ouverts, précisez lequel : "
                             + " · ".join(f"/stop {s.id} ({s.asset_label})" for s in sigs))
        ref = ref.strip().lower()
        by_id = [s for s in sigs if s.id.lower().startswith(ref)]
        if len(by_id) == 1:
            return by_id[0]
        key = self.ASSET_ALIASES.get(ref, ref)
        by_asset = sorted((s for s in sigs if s.asset == key), key=lambda s: s.created_at)
        if by_asset:
            return by_asset[-1]
        raise ValueError(f"aucun trade ouvert pour « {ref} »")

    def stop_trade(self, ref: str | None = None, now: datetime | None = None, price: float | None = None) -> dict[str, Any]:
        """Arrêt manuel d'un trade : la simulation encaisse la sortie au prix du moment, et le signal
        reste suivi en silence jusqu'à son vrai dénouement (TP, SL, expiration) pour l'apprentissage."""
        now = now or utcnow()
        sig = self.find_open(ref)
        asset = self.cfg.assets[sig.asset]
        if price is None:
            try:
                price = market.fetch_price(asset)
            except ProviderError as exc:
                raise RuntimeError(f"prix de {asset.label} indisponible, arrêt impossible pour l'instant ({exc})")
        sign = 1.0 if sig.direction == "long" else -1.0
        gross = sign * (price - sig.entry) / sig.entry * 100.0
        sig.meta["manual_exit"] = {"price": price, "at": iso(now), "pnl_gross_pct": round(gross, 4),
                                   "pnl_pct": round(gross - asset.cost_pct, 4)}
        self.store.save_open([sig if s.id == sig.id else s for s in self.store.open_signals()])
        row = self.portfolio.close_manual(sig, asset, price, now)
        cur = self.portfolio.data.get("currency", self.cfg.portfolio_currency)
        notify(msg.manual_stop_text(sig, row, cur, digits=self._digits(sig.asset), eur_rate=self.eur_rate()),
               html=True, reply_to=sig.id)
        self.write_report()
        return {"signal": sig.to_dict(), "row": row}

    # --------------------------------------------------------------- summary
    def summary_day(self, now: datetime | None = None):
        """Jour résumé par défaut : la journée de trading la plus récente. Lancé après minuit (jusqu'à
        midi heure locale), le résumé porte sur la veille ; lancé l'après-midi ou le soir, sur le jour même."""
        local = (now or utcnow()).astimezone(self.tz)
        return (local - timedelta(days=1)).date() if local.hour < 12 else local.date()

    def summary(self, day=None, send: bool = True, force: bool = False) -> str:
        """Résumé quotidien (HTML). Envoyé une seule fois par jour résumé : le planificateur de GitHub
        et le cron externe le déclenchent tous les deux, le second passage ne renvoie rien
        (sauf `force`, et sauf la commande /resume qui répond toujours sans diffuser)."""
        day = day or self.summary_day()
        st = self.store.state()
        if send and not force and st.get("last_summary_day") == day.isoformat():
            log.info("résumé du %s déjà envoyé (%s) : rien à renvoyer", day, st.get("last_summary"))
            return ""
        adj = self._relearn()
        text = daily_summary(self.store.all_signals(), self.cfg, day, adj, self.store.lab_shadow())
        text += "\n\n" + self.portfolio.format_summary(html=True)
        try:
            now = utcnow()
            agenda = calmod.upcoming(self.macro_events(now), now, hours=30, min_impact="high")
            text += ("\n\n<b>Annonces à fort impact dans les 30 prochaines heures</b>\n"
                     + msg.esc(calmod.format_agenda(agenda, self.cfg.timezone)))
        except Exception as exc:  # noqa: BLE001
            log.warning("agenda indisponible : %s", exc)
        if send:
            notify(text, html=True, silent=True, buttons=msg.site_buttons(self.cfg.site_url))
        self.write_report()
        st = self.store.state()
        st["last_summary"] = iso(utcnow())
        if send:
            st["last_summary_day"] = day.isoformat()
        self.store.save_state(st)
        return text

    # ------------------------------------------------------------ proposition
    def propose(self, asset_key: str, now: datetime | None = None) -> dict[str, Any]:
        """Analyse immédiate d'un actif à la demande : le bot dit ce qu'il voit et, s'il y a une
        direction, propose un trade calibré (suivi comme les autres, source « request »).
        S'il n'y a pas de direction, il s'abstient et l'explique."""
        from .analysis import confidence_label
        from .signals import criterion_label

        now = now or utcnow()
        if asset_key not in self.cfg.assets:
            raise ValueError(f"actif inconnu : {asset_key}")
        asset = self.cfg.assets[asset_key]
        raw = market.fetch_candles_5m(asset, days=5)
        candles = ind.closed_candles(raw, int(now.timestamp()), 300) or raw
        stale = now.timestamp() - candles[-1].ts > 30 * 60
        a = assess(asset, candles, self.cfg, self._weights_for(self.store.adjustments(), asset.key))
        try:
            a.price = market.fetch_price(asset)
        except ProviderError:
            pass
        items: list[newsmod.NewsItem] = []
        for c in NEWS_CATEGORIES.get(asset.key, ["macro"]):
            items += newsmod.fetch_news([c], self.cfg.news_lookback_minutes, now)
        risk, hits = newsmod.risk_score(items, asset.news_keywords)
        news_ctx = ("actualité calme sur les 2 dernières heures" if risk == 0
                    else f"actualité à surveiller (score {risk}) : " + " | ".join(hits[:2]))

        lecture = "\n".join(f"  • {criterion_label(k)} : {v}" for k, v in a.details.items())
        header = f"🔎 ANALYSE À LA DEMANDE — {asset.label} — prix {a.price:.{asset.price_decimals}f}"
        already = next((s for s in self.store.open_signals() if s.asset == asset_key), None)

        if stale:
            text = header + "\n\nMarché fermé ou données trop anciennes : pas de proposition.\n\nLecture des indicateurs :\n" + lecture
            notify(text)
            return {"proposed": False, "reason": "marché fermé", "text": text}
        if already is not None:
            text = (header + f"\n\nUn signal est déjà ouvert sur cet actif (id {already.id}, {already.direction} @ {already.entry}, "
                    f"TP {already.take_profit}, SL {already.stop_loss}). Attendez son issue.\n\nLecture des indicateurs :\n" + lecture)
            notify(text)
            return {"proposed": False, "reason": "signal déjà ouvert", "text": text, "signal": already.to_dict()}
        if a.direction is None:
            why = "; ".join(a.reasons_rejected) or "aucune direction dominante"
            text = (header + f"\n\n❌ Je m'abstiens : {why}.\nActualité : {news_ctx}\n\nLecture des indicateurs :\n" + lecture)
            notify(text)
            return {"proposed": False, "reason": why, "text": text}

        relaxed = copy.copy(self.cfg)
        relaxed.min_criteria = 1
        relaxed.min_score = 0.0
        relaxed.min_confidence = "moyen"
        sig, why = build_signal(asset, a, relaxed, news_ctx, now)
        if sig is None:
            text = (header + f"\n\n❌ Direction {a.direction} ({a.n_criteria} critère(s)) mais pas de niveaux réalistes : "
                    + "; ".join(why) + f"\nActualité : {news_ctx}\n\nLecture des indicateurs :\n" + lecture)
            notify(text)
            return {"proposed": False, "reason": "; ".join(why), "text": text}

        conf = confidence_label(a.score, a.n_criteria, self.cfg)
        sig.source = "request"
        sig.confidence = conf or "faible"
        verdict = {"fort": "✅ Ce setup passe mes critères (confiance forte).",
                   "moyen": "✅ Ce setup passe mes critères (confiance moyenne)."}.get(
            conf, f"⚠️ Ce setup ne passe PAS mes critères ({a.n_criteria} critère(s) aligné(s), score {a.score}) : je ne l'aurais pas envoyé seul.")
        if risk > self.cfg.max_news_risk_score:
            verdict += f" ⚠️ Actualité à risque (score {risk})."
        sizing = self.portfolio.on_open(sig, asset)
        sig.meta["sim"] = sizing
        self.store.add_signal(sig)
        text = self._notify_signal(sig, sizing, header=msg.esc(header) + "\n" + msg.esc(verdict),
                                   footer="<b>Lecture des indicateurs</b>\n" + msg.esc(lecture))
        self.write_report()
        return {"proposed": True, "verdict": verdict, "text": text, "signal": sig.to_dict()}

    # ---------------------------------------------------------------- report
    def write_report(self) -> str:
        backtests = self.store.backtests()
        all_sigs = self.store.all_signals()
        adjustments = self.store.adjustments()
        text = build_report(all_sigs, self.cfg, adjustments, backtests)
        self.store.save_report(text)
        dash = build_dashboard(all_sigs, self.cfg, adjustments, backtests, self.store.state())
        dash["portfolio"] = self.portfolio.summary()
        dash["stress"] = self.store.stress()
        dash["setups"] = self.store.setups()       # évaluation des setups (sans le détail des trades)
        dash["strategies"] = self.store.strategies()
        dash["lab_shadow"] = self.store.lab_shadow()
        dash["tendance_longue"] = tendance_longue.summary(self.store.tendance_longue())
        dash["drift"] = self.store.drift()
        try:
            dash["agenda"] = self.agenda()
            dash["agenda_rules"] = {"before": self.cfg.news_blackout_before_minutes,
                                    "after": self.cfg.news_blackout_after_minutes,
                                    "max_news_risk": self.cfg.max_news_risk_score}
        except Exception:  # noqa: BLE001 — l'agenda ne doit jamais bloquer le rapport
            log.exception("agenda")
        self.store.save_dashboard(dash)
        pc = pc_link.trades(os.environ.get(pc_link.TRADES))
        if pc is not None:                             # trades du bot classique calculés sur le PC (prix MT5)
            self.store.save_live("bot_pc", {"updated_at": iso(utcnow()), "trades": pc})
        ts_data: dict[str, Any] = {}
        if self.TOPSTEP:
            try:
                ts_data = self.topstep_update(all_sigs)
            except Exception:  # noqa: BLE001 — le compte Topstep ne doit jamais casser un passage
                log.exception("compte Topstep")
        try:                                           # les singes traders (page « Les traders »)
            from . import humeur
            prev = self.store._read(self.store.dir / "live" / "traders.json", None)
            prices = {}                                # dernier prix par actif, pour les trades en cours
            for key in self.cfg.assets:
                last = (self.store._read(self.store.dir / "live" / f"{key}.json", None) or {}).get("last")
                if last is not None:
                    prices[key] = float(last)
            self.store.save_live("traders", humeur.build(
                portfolio=self.store.portfolio(), topstep_acct=ts_data, lab_shadow=dash.get("lab_shadow"),
                pc_raw=os.environ.get(humeur.VAR), previous=prev, now=utcnow().timestamp(), prices=prices))
        except Exception:  # noqa: BLE001 — l'humeur des singes ne doit jamais casser un passage
            log.exception("singes traders")
        try:                                           # démo MT5 vu du site : copie écrite par le pont (PC_DEMO)
            raw = os.environ.get("PC_DEMO")
            demo = json.loads(raw) if raw else None
            if isinstance(demo, dict) and demo.get("updated_at"):
                self.store.save_live("demo", demo)
        except Exception:  # noqa: BLE001 — la page Démo MT5 ne doit jamais casser un passage
            log.exception("démo MT5 du site")
        return text

    # ------------------------------------------------------------ compte Topstep (simulation séparée)
    TOPSTEP = True                    # le mode halal n'a pas de compte Topstep

    def topstep(self):
        from .topstep import TopstepAccount
        # à côté des données du bot (data/topstep ; dossier temporaire dans les tests)
        return TopstepAccount(self.store.dir / "topstep")

    def topstep_mirror(self) -> set[str]:
        """Trades de la simulation du bot (onglet Simulation) : le compte Topstep les rejoue tous."""
        d = self.portfolio.data
        return {h["id"] for h in d.get("history", [])} | set(d.get("open", {}))

    def _price_at(self):
        """Prix de clôture de la dernière bougie 5 min finie avant une heure donnée (bougies récentes, puis historique)."""
        cache: dict[str, list] = {}

        def price(asset: str, when: datetime) -> float | None:
            if asset not in cache:
                recent = self.store.load_candles(asset)
                old = self.store.load_history(asset)
                cache[asset] = sorted({c.ts: c for c in old + recent}.values(), key=lambda c: c.ts)
            t = int(when.timestamp())
            done = [c for c in cache[asset] if c.ts + 300 <= t]
            return done[-1].close if done and t - (done[-1].ts + 300) <= 3600 else None
        return price

    def topstep_update(self, all_sigs: list[Signal] | None = None) -> dict[str, Any]:
        acct = self.topstep()
        data = acct.compute(all_sigs if all_sigs is not None else self.store.all_signals(), self.cfg,
                            mirror_ids=self.topstep_mirror(), price_at=self._price_at())
        acct.publish(data)
        return data

    def topstep_command(self, cmd: str, args: list[str], now: datetime | None = None) -> str:
        """/pris [actif|id] [micros] · /retirer <id> · /journal … · /topstep [risque <montant>]. Renvoie la réponse (HTML)."""
        from . import topstep as ts
        acct = self.topstep()
        if cmd == "pris":
            micros = None
            if args and args[-1].isdigit() and len(args[-1]) <= 2:
                micros = int(args.pop())
            ref = args[0] if args else None
            sig = self._find_signal(ref)
            acct.take(sig, micros)
            data = self.topstep_update()
            row = next((r for r in data["open"] + data["trades"] if r["id"] == sig.id), None)
            n = row["contracts"] if row else micros
            return (f"✅ Dans le compte Topstep : {msg.esc(sig.asset_label)} "
                    f"{'achat' if sig.direction == 'long' else 'vente'}, {n} micros "
                    f"{ts.PRODUCTS[sig.asset][0]}.\n\n" + ts.summary_text(data))
        if cmd == "sortie":
            price = None
            if args and re.fullmatch(r"\d+([.,]\d+)?", args[-1]) and len(args[-1]) > 2:
                price = float(args.pop().replace(",", "."))
            sig = self._find_topstep_open(args[0] if args else None, acct)
            if price is None:
                price = market.fetch_price(self.cfg.assets[sig.asset])
            acct.exit(sig, price, now)
            data = self.topstep_update()
            r = next((t for t in data["trades"] if t["id"] == sig.id), None)
            res = f" : <b>{msg.money(r['pnl'], '$', sign=True)}</b>" if r else ""
            return (f"🏁 Sortie Topstep enregistrée à {msg.esc(str(price))} pour {msg.esc(sig.asset_label)}{res}. "
                    "Le signal du bot et sa simulation ne changent pas.\n\n" + ts.summary_text(data))
        if cmd == "retirer":
            if not args:
                raise ValueError("précisez le trade : /retirer <id> (identifiant visible sur la page Topstep)")
            key = acct.remove(args[0])
            return f"Retiré du compte Topstep : {msg.esc(key)}.\n\n" + ts.summary_text(self.topstep_update())
        if cmd == "journal":
            j = ts.parse_journal(args, self.cfg.timezone)
            row = acct.add_journal(**j)
            return (f"📝 Trade ajouté au journal Topstep ({msg.esc(row['id'])}).\n\n" + ts.summary_text(self.topstep_update()))
        if cmd == "topstep" and len(args) >= 2 and args[0].lower() in ("objectif", "cible"):
            acct.set_daily_target(float(args[1].replace(",", ".").replace("$", "")))
            return "Objectif du jour Topstep enregistré (0 : désactivé).\n\n" + ts.summary_text(self.topstep_update())
        if cmd == "topstep" and args and args[0].lower() in ("reset", "reinitialiser", "réinitialiser", "nouveau"):
            acct.reset(self.topstep_update(), now)
            return ("🆕 Nouveau compte Topstep à 50 000 $ : seuls les trades ouverts à partir de maintenant comptent. "
                    "L'ancien est résumé sur la page.\n\n" + ts.summary_text(self.topstep_update()))
        if cmd == "topstep" and len(args) >= 2 and args[0].lower() in ("risque", "risk"):
            acct.set_risk(float(args[1].replace(",", ".").replace("%", "")))
            return "Risque par trade Topstep enregistré (en % de la balance).\n\n" + ts.summary_text(self.topstep_update())
        return ts.summary_text(self.topstep_update())

    def _find_topstep_open(self, ref: str | None, acct) -> Signal:
        """Trade encore ouvert dans le compte Topstep (par identifiant ou actif ; le seul ouvert sinon)."""
        data = acct.compute(self.store.all_signals(), self.cfg, mirror_ids=self.topstep_mirror(),
                            price_at=self._price_at())
        open_ids = [o["id"] for o in data["open"]]
        if not open_ids:
            raise ValueError("aucun trade ouvert dans le compte Topstep")
        by_id = {s.id: s for s in self.store.all_signals()}
        rows = [by_id[i] for i in open_ids if i in by_id]
        if ref:
            ref = ref.strip().lower()
            key = self.ASSET_ALIASES.get(ref, ref)
            rows = [s for s in rows if s.id.lower().startswith(ref) or s.asset == key]
        if len(rows) != 1:
            raise ValueError("précisez le trade : /sortie <actif ou id> [prix] (" + ", ".join(
                f"{s.asset} {s.id[:8]}" for s in rows) + ")" if rows else "aucun trade Topstep ouvert ne correspond")
        return rows[0]

    def _find_signal(self, ref: str | None) -> Signal:
        """Signal envoyé (ouvert ou clôturé) : par identifiant, par actif (le plus récent), ou le dernier envoyé."""
        sigs = sorted((s for s in self.store.history() + self.store.open_signals() if s.source != "shadow"),
                      key=lambda s: s.created_at)
        if not sigs:
            raise ValueError("aucun signal envoyé pour l'instant")
        if not ref:
            return sigs[-1]
        ref = ref.strip().lower()
        by_id = [s for s in sigs if s.id.lower().startswith(ref)]
        if len(by_id) == 1:
            return by_id[0]
        key = self.ASSET_ALIASES.get(ref, ref)
        by_asset = [s for s in sigs if s.asset == key]
        if by_asset:
            return by_asset[-1]
        raise ValueError(f"aucun signal trouvé pour « {ref} »")

    # ------------------------------------------------------------ données
    def fetch_data(self, days: int = 60, asset_keys: list[str] | None = None) -> dict[str, int]:
        """Enregistre l'historique 5 min dans data/candles/ (backtests hors ligne, reproductibles)."""
        out: dict[str, int] = {}
        for key, asset in self.cfg.assets.items():
            if asset_keys and key not in asset_keys:
                continue
            try:
                fresh = market.fetch_candles_5m(asset, days=days)
            except ProviderError as exc:
                log.warning("%s : données indisponibles (%s)", asset.label, exc)
                continue
            known = {c.ts: c for c in self.store.load_candles(key)}
            known.update({c.ts: c for c in fresh})
            merged = [known[ts] for ts in sorted(known)]
            self.store.save_candles(key, merged)
            out[key] = len(merged)
            log.info("%s : %d bougies 5 min enregistrées", asset.label, len(merged))
        return out

    def check_data(self) -> dict[str, Any]:
        """Vérifie que chaque actif répond (nombre de bougies, dernier prix) : utile après un changement de symbole."""
        out: dict[str, Any] = {}
        for key, asset in self.cfg.assets.items():
            try:
                candles = market.fetch_candles_5m(asset, days=self.cfg.scan_days)
                out[key] = {"symbol": asset.yahoo_symbol, "candles": len(candles), "last": candles[-1].close,
                            "last_at": iso(datetime.fromtimestamp(candles[-1].ts, tz=timezone.utc)),
                            "zero_volume_last_300": sum(1 for c in candles[-300:] if c.volume <= 0)}
            except ProviderError as exc:
                out[key] = {"symbol": asset.yahoo_symbol, "error": str(exc)[:300]}
        return out

    # -------------------------------------------------------------- backtest
    def backtest(self, days: int = 30, asset_keys: list[str] | None = None, send: bool = False,
                 offline: bool = False) -> dict[str, Any]:
        results: dict[str, Any] = {}
        used_candles: dict[str, list] = {}
        for key, asset in self.cfg.assets.items():
            if asset_keys and key not in asset_keys:
                continue
            if offline:
                candles = self.store.load_candles(key)
                if candles:
                    cutoff = candles[-1].ts - days * 86400
                    candles = [c for c in candles if c.ts >= cutoff]
                if not candles:
                    log.warning("%s : aucune bougie hors ligne (lancez d'abord `fetch-data`)", asset.label)
                    continue
            else:
                try:
                    candles = market.fetch_candles_5m(asset, days=days)
                except ProviderError as exc:
                    log.warning("%s : données indisponibles pour le backtest (%s)", asset.label, exc)
                    continue
            used_candles[key] = candles
            bases = [5] + ([self.cfg.long_horizon_base_minutes] if (self.cfg.long_horizon_enabled and asset.long_horizon) else [])
            extra: dict[str, Any] = {}
            if self.cfg.scan_bases:
                # réglage imposé : même historique qu'en production, départ après une demi-profondeur d'historique
                bases = list(self.cfg.scan_bases)
                start = candles[0].ts + self.cfg.scan_days * 86400 // 2
                extra = {"lookback": self.cfg.scan_days * 288,
                         "warmup": next((i for i, c in enumerate(candles) if c.ts >= start), len(candles))}
            for base in bases:
                if extra:
                    extra["step"] = max(3, base // 5)
                res = run_backtest(asset, candles, self.cfg, base_minutes=base, **extra)
                results[key if base == 5 else f"{key}_{res['horizon']}"] = res
                text = format_backtest(res)
                print(text, flush=True)
                if send:
                    notify(text)
        if results:
            # backtest complet (tous les actifs) : il remplace l'ancien, rien de figé ne subsiste
            self.store.save_backtests(results, replace=not asset_keys)
            if not asset_keys:
                # tests de résistance : les mêmes trades rejoués dans des conditions dégradées
                from .stress import stress_test
                try:
                    stress = stress_test(results, used_candles, {k: a.cost_pct for k, a in self.cfg.assets.items()})
                    if stress:
                        # prix d'exécution possibles ? (sauts de prix au-delà du stop, sorties hors bougie…)
                        from .fill_audit import audit
                        stress["fills"] = audit(results, used_candles, {k: a.tick_size for k, a in self.cfg.assets.items()})
                        stress["updated_at"] = iso(utcnow())
                        self.store.save_stress(stress)
                except Exception:  # noqa: BLE001 — le backtest reste valable même si l'analyse échoue
                    log.exception("tests de résistance")
            self.write_report()
        return results

    # -------------------------------------------------------------- commandes
    ASSET_ALIASES = {
        "nasdaq": "nasdaq", "nq": "nasdaq", "ndx": "nasdaq",
        "sp500": "sp500", "sp": "sp500", "spx": "sp500", "es": "sp500", "s&p": "sp500", "s&p500": "sp500",
        "bitcoin": "bitcoin", "btc": "bitcoin",
        "ethereum": "ethereum", "eth": "ethereum",
        "gold": "gold", "or": "gold", "xau": "gold", "xauusd": "gold",
        "oil": "oil", "petrole": "oil", "pétrole": "oil", "wti": "oil", "cl": "oil", "mcl": "oil", "crude": "oil",
        "euro": "euro", "eur": "euro", "eurusd": "euro", "eur/usd": "euro", "6e": "euro", "m6e": "euro",
    }
    HELP = (
        "📖 GUIDE DU BOT — toutes les commandes\n"
        "\n"
        "Ce bot repère des opportunités de scalping sur 5 marchés et vous les envoie ici. "
        "Il n'exécute AUCUN ordre réel : il propose, vous décidez.\n"
        "\n"
        "▶️ CONSULTER\n"
        "/status — les signaux actuellement ouverts (entrée, objectif, stop)\n"
        "/resume — le bilan de la dernière journée : trades, réussite, enseignements\n"
        "/balance — l'état de la simulation de compte, sans rien modifier\n"
        "/help — ce message\n"
        "\n"
        "▶️ DEMANDER UNE ANALYSE\n"
        "/propose <actif> — l'agent IA (Claude, PC allumé) analyse l'actif maintenant et propose un trade s'il en voit un ; PC éteint, c'est le bot qui répond\n"
        "/long <actif> [objectif] [stop] [commentaire] — signal manuel à l'achat\n"
        "/short <actif> [objectif] [stop] [commentaire] — signal manuel à la vente\n"
        "/stop [actif] — arrêter un trade ouvert au prix du moment (le bot le suit ensuite en silence pour apprendre)\n"
        "/hugo — l'agent IA du PC analyse le nq avec la méthode Hugo (BPR) et dit s'il y a un trade ou quoi surveiller (PC allumé)\n"
        "/avis <question> — pose une question à l'agent IA du PC (ex. /avis ton avis sur le nasdaq, je garde mes trades ou je sécurise ?) : avis seulement, aucun ordre (PC allumé)\n"
        "\n"
        "▶️ COMPTE TOPSTEP 50K (les trades de la simulation, en micros Topstep)\n"
        "/topstep — état du compte : balance, perte maximale, objectif · /topstep risque 0,5 (% de la balance) · /topstep objectif 1200 (0 = sans) · /topstep reset\n"
        "/pris [actif] [micros] — ajouter un signal, ou imposer vos micros (le dernier de l'actif ; calculés sinon)\n"
        "/sortie [actif] [prix] — je suis sorti de ce trade sur Topstep (prix du moment sinon ; le bot n'est pas touché)\n"
        "/retirer <id> — retirer un trade du compte Topstep\n"
        "/journal <actif> <long|short> <entrée> <sortie> <micros> [AAAA-MM-JJTHH:MM] — trade fait hors du bot\n"
        "Sans chiffres, le bot calibre l'objectif et le stop sur la volatilité du moment. "
        "Avec, ce sont vos niveaux qui sont suivis : l'objectif d'abord, le stop ensuite.\n"
        "\n"
        "Actifs : nasdaq (nq) · sp500 (es) · bitcoin (btc) · ethereum (eth) · gold (or) · "
        "petrole (wti) · euro (eurusd).{trial}\n"
        "Exemples : /propose btc — /long nasdaq cassure du plus haut — /short eth 2450 2530 rejet\n"
        "\n"
        "⛔ À NE PAS UTILISER\n"
        "/balance <montant> — ne changez PAS la balance. Suivie d'un montant, cette commande "
        "remet la simulation de compte à zéro pour tout le monde et archive les trades en cours. "
        "Elle est réservée au propriétaire du bot. Un mode invité viendra l'empêcher ; "
        "en attendant, tapez /balance seul pour consulter, jamais avec un montant.\n"
        "\n"
        "📊 Tableau de bord : https://yxnisse7.github.io/Trading-Bot/\n"
        "💼 Simulation de compte : https://yxnisse7.github.io/Trading-Bot/portfolio.html"
    )

    def help_text(self) -> str:
        """Guide des commandes, avec la liste à jour des actifs à l'essai."""
        promoted = set(self.store.adjustments().get("promoted_variants") or [])
        trial = [a.label for k, a in self.cfg.assets.items() if a.trial and f"essai_{k}" not in promoted]
        line = (f" À l'essai : {', '.join(trial)}. Le bot les suit en silence et ne les annoncera qu'une fois "
                f"qu'ils auront fait leurs preuves." if trial else "")
        return self.HELP.replace("{trial}", line)

    def welcome_new_chats(self) -> list[str]:
        """Envoie le guide aux chats autorisés qui ne l'ont jamais reçu (une fois par chat)."""
        st = self.store.state()
        stored = list(st.get("telegram_welcomed", []))
        welcomed = chat_keys(stored)
        new = [c for c in telegram_chat_ids() if chat_key(c) not in welcomed]
        for chat in new:
            notify(self.help_text() + "\n\n" + DISCLAIMER, chat_id=chat)
            welcomed.append(chat_key(chat))
            log.info("guide envoyé à un nouveau chat (%s)", chat_key(chat))
        if not new and welcomed == stored:
            return []
        st = self.store.state()
        st["telegram_welcomed"] = welcomed[-50:]
        st["telegram_informed"] = chat_keys(st.get("telegram_informed", []))
        self.store.save_state(st)
        return new

    def send_help(self) -> str:
        """Envoie le guide à tous les chats configurés (et les marque comme informés)."""
        notify(self.help_text() + "\n\n" + DISCLAIMER)
        st = self.store.state()
        known = chat_keys(st.get("telegram_welcomed", [])) + [chat_key(c) for c in telegram_chat_ids()]
        st["telegram_welcomed"] = list(dict.fromkeys(known))[-50:]
        self.store.save_state(st)
        return self.help_text()

    def handle_command(self, text: str, now: datetime | None = None) -> str | None:
        """Exécute une commande texte (Telegram). Renvoie la réponse à envoyer, ou None si ignorée."""
        now = now or utcnow()
        parts = text.strip().split()
        if not parts or not parts[0].startswith("/"):
            return None
        cmd = parts[0].lower().split("@", 1)[0]
        args = parts[1:]
        if cmd in ("/help", "/start", "/aide"):
            return self.help_text()
        if cmd == "/status":
            sigs = [s for s in self.store.open_signals() if not (s.meta or {}).get("manual_exit")]
            if not sigs:
                return "Aucun signal ouvert."
            return Message("\n\n".join(self._signal_text(s, s.meta.get("sim") if s.meta else None) for s in sigs), html=True)
        if cmd in ("/resume", "/résumé", "/summary"):
            return Message(self.summary(send=False), html=True)
        if cmd == "/balance":
            if not args:
                return self.portfolio.format_summary()
            try:
                amount = float(args[0].replace(",", ".").replace("€", "").replace("$", ""))
                risk = float(args[1].replace(",", ".").replace("%", "")) if len(args) > 1 else None
                self.set_balance(amount, risk, now)
                return "Simulation réinitialisée.\n" + self.portfolio.format_summary()
            except ValueError as exc:
                return f"Balance invalide : {exc}. Exemple : /balance 1000 1"
        if self.TOPSTEP and cmd in ("/topstep", "/pris", "/sortie", "/retirer", "/journal"):
            try:
                return Message(self.topstep_command(cmd[1:], list(args), now), html=True)
            except (ValueError, KeyError, ProviderError) as exc:
                return f"Topstep : {exc}"
        if cmd in ("/stop", "/arreter", "/arrêter"):
            try:
                self.stop_trade(args[0] if args else None, now)   # notifie lui-même
                return None
            except (ProviderError, RuntimeError, ValueError) as exc:
                return f"Arrêt impossible : {exc}"
        if cmd in ("/propose", "/long", "/short"):
            if not args:
                return f"Précisez l'actif : {cmd} bitcoin"
            asset_key = self.ASSET_ALIASES.get(args[0].lower())
            if asset_key is None:
                return f"Actif inconnu « {args[0]} ». " + self.help_text()
            try:
                if cmd == "/propose":
                    if asset_key in pc_link.PROPOSE_ASSETS and pc_link.alive(os.environ.get(pc_link.VAR),
                                                                            (now or utcnow()).timestamp()):
                        return None                # PC allumé : c'est l'agent IA du PC qui répond (mt5_ask.py)
                    self.propose(asset_key, now)   # envoie lui-même la notification
                    return None
                levels, rest = self._parse_levels(args[1:])
                note = " ".join(rest)[:200]
                self.manual(asset_key, "long" if cmd == "/long" else "short", now, note=note,
                            take_profit=levels[0], stop_loss=levels[1])  # notifie lui-même
                return None
            except (ProviderError, RuntimeError, ValueError) as exc:
                return f"Impossible de traiter {cmd} {args[0]} : {exc}"
        return None

    @staticmethod
    def _parse_levels(args: list[str]) -> tuple[tuple[float | None, float | None], list[str]]:
        """Lit « <TP> <SL> » en tête des arguments : les nombres sont des niveaux, le reste un commentaire."""
        levels: list[float] = []
        rest = list(args)
        while rest and len(levels) < 2:
            token = rest[0].replace(",", ".").replace("$", "").replace("€", "")
            try:
                levels.append(float(token))
            except ValueError:
                break
            rest.pop(0)
        tp = levels[0] if levels else None
        sl = levels[1] if len(levels) > 1 else None
        return (tp, sl), rest

    def _sync_menu(self, st: dict[str, Any]) -> None:
        """Menu « / » de Telegram : republié seulement quand la liste des commandes change."""
        sig = hashlib.sha1(json.dumps(COMMAND_MENU).encode()).hexdigest()[:12]
        if st.get("telegram_menu") != sig and telegram_set_menu():
            st["telegram_menu"] = sig
            self.store.save_state(st)

    def process_commands(self, now: datetime | None = None) -> int:
        """Lit les messages Telegram reçus depuis le dernier passage et exécute les commandes.

        Seuls les messages du chat configuré (TELEGRAM_CHAT_ID) sont pris en compte.
        """
        allowed = set(telegram_chat_ids())
        if not allowed:
            return 0
        st = self.store.state()
        self._sync_menu(st)
        offset = st.get("telegram_offset")
        updates = telegram_updates(offset)
        if not updates:
            return 0
        handled = 0
        last_id = offset
        informed: list[str] = chat_keys(st.get("telegram_informed", []))
        for upd in updates:
            last_id = max(last_id or 0, (upd.get("update_id") or 0) + 1)
            if upd["chat_id"] not in allowed:
                log.warning("message Telegram ignoré (chat %s non autorisé)", upd["chat_id"])
                if chat_key(upd["chat_id"]) not in informed:
                    informed.append(chat_key(upd["chat_id"]))
                    notify("Ce bot est privé. Votre identifiant de chat est " + upd["chat_id"]
                           + " : transmettez-le au propriétaire pour qu'il vous ajoute.", chat_id=upd["chat_id"])
                continue
            # messages trop anciens (avant la mise en service) : ignorés pour ne pas rejouer d'anciens /start
            if upd.get("date") and (now or utcnow()).timestamp() - upd["date"] > 6 * 3600:
                continue
            try:
                reply = self.handle_command(upd["text"], now)
            except Exception as exc:  # noqa: BLE001 — une commande ne doit pas casser le passage
                log.exception("commande en erreur : %s", upd["text"])
                reply = f"Erreur en traitant « {upd['text']} » : {exc}"
            if isinstance(reply, Message):
                notify(reply.text, chat_id=upd["chat_id"], html=reply.html, buttons=reply.buttons)
            elif reply:
                notify(reply, chat_id=upd["chat_id"])
            handled += 1
        st = self.store.state()
        st["telegram_offset"] = last_id
        st["telegram_informed"] = informed[-50:]
        st["telegram_welcomed"] = chat_keys(st.get("telegram_welcomed", []))
        self.store.save_state(st)
        return handled

    # ------------------------------------------------------------- laboratoire en ombre
    LAB_DAYS = 8               # historique rechargé : canal de 20 h + position de 120 h au plus

    def check_drift(self, now: datetime | None = None) -> dict[str, Any] | None:
        """Essai 7 : les trades réels des stratégies en ombre restent-ils dans ce qu'attendait leur backtest ?
        Message Telegram quand l'état s'aggrave."""
        ref = self.store.drift_reference()
        if not ref:
            return None
        state = drift.run(self.store.lab_shadow(), self.store.all_signals(), ref, self.store.drift(), now,
                          send=notify)
        if state is not None:
            self.store.save_drift(state)
        return state

    def long_trend(self, now: datetime) -> bool:
        """Essai 82 : une fois par jour, note la position de la tendance longue Bitcoin et Ethereum. Aucun message."""
        data = self.store.tendance_longue()
        if not all(k in self.cfg.assets for k in tendance_longue.ASSETS) or not tendance_longue.due(data, now.timestamp()):
            return False
        candles = {}
        for k in tendance_longue.ASSETS:
            symbol = self.cfg.assets[k].yahoo_symbol
            candles[k] = tendance_longue.fill(yahoo.fetch_candles(symbol, "1d", "10y"),
                                              yahoo.fetch_candles(symbol, "1h", "1mo"))
        fee = self.cfg.assets["bitcoin"].cost_pct / 100 / 2
        self.store.save_tendance_longue(tendance_longue.update(data, candles, fee, now.timestamp()))
        return True

    def lab_shadow(self, now: datetime | None = None) -> dict[str, Any]:
        """Rejoue, une fois par heure, les stratégies du laboratoire suivies en ombre (strategies.SHADOW) sur
        les dernières bougies réelles, avec exactement la même règle que le test, et garde leurs trades.
        Aucune notification : c'est une preuve qui s'accumule, jugée plus tard sur ses résultats réels."""
        from . import strategies as sl
        from .topstep import FEES, PRODUCTS

        now = now or utcnow()
        data = self.store.lab_shadow()
        changed = False
        for (strat, key), since in sl.SHADOW.items():
            name = f"{strat}:{key}"
            rec = data.setdefault(name, {"strategy": strat, "asset": key, "since": since, "trades": []})
            live_since = sl.LIVE.get((strat, key))
            live_end = parse_iso(sl.LIVE_END[(strat, key)]) if (strat, key) in sl.LIVE_END else None
            rec["live"] = bool(live_since) and (live_end is None or now < live_end)
            slot = sl.LIVE_SLOT.get(strat, 3600) if rec["live"] else 3600
            hour = datetime.fromtimestamp(int(now.timestamp()) // slot * slot, timezone.utc)
            if rec.get("checked_hour") == iso(hour) or key not in self.cfg.assets:
                continue
            asset = self.cfg.assets[key]
            try:
                if strat in sl.DAILY_1H:
                    raw = market.fetch_candles_1h_long(asset)
                else:
                    raw = market.fetch_candles_5m(asset, days=sl.LAB_DAYS.get(strat, self.LAB_DAYS))
            except ProviderError as exc:
                log.info("laboratoire en ombre %s : données indisponibles (%s)", name, exc)
                continue
            candles = ind.closed_candles(raw, int(now.timestamp()), 3600 if strat in sl.DAILY_1H else 300)
            # signal réel : on revient à chaque passage (5 min) tant que la bougie 1 h close n'est pas arrivée
            # (données Yahoo des contrats CME en retard d'environ 10 min), 40 min au plus
            hour_seen = strat in sl.DAILY_1H or bool(candles) and candles[-1].ts >= int(hour.timestamp())
            if live_since and not hour_seen and now - hour < timedelta(minutes=40):
                continue
            runner = sl.RUNNERS_1H.get(strat) or sl.RUNNERS_5M.get(strat)
            trades = runner(candles, key) if strat in sl.RUNNERS_1H else runner(sl._Series(candles), key)
            fee = FEES.get(key)
            tcost = (sum(fee), PRODUCTS[key][1]) if fee and key in PRODUCTS else None
            start = parse_iso(since).timestamp()
            done = [t for t in rec["trades"] if t["status"] == "closed"]
            before = {t["entry_ts"]: t for t in rec["trades"]}
            last_exit = max((t["exit_ts"] for t in done), default=0)
            kept = {t["entry_ts"]: t for t in done}
            for t in trades:
                if t.entry_ts < start or t.entry_ts < last_exit or t.entry_ts in kept:
                    continue                                    # une position à la fois, comme dans le test
                rs = sl.trade_rs(t, asset.cost_pct, tcost)
                # sortie lue sur la bougie en cours (pas encore close) : la position reste ouverte
                still_open = t.reason == "fin des données" or t.exit_ts > int(now.timestamp())
                kept[t.entry_ts] = {"entry_ts": t.entry_ts, "entry_at": iso(datetime.fromtimestamp(t.entry_ts, timezone.utc)),
                                    "direction": t.direction, "entry": t.entry, "risk": round(t.risk, 6),
                                    "stop": round(t.entry - t.risk if t.direction == "long" else t.entry + t.risk, 6),
                                    "status": "open" if still_open else "closed", "reason": None if still_open else t.reason,
                                    "exit_ts": None if still_open else t.exit_ts, "exit": None if still_open else t.exit,
                                    "last": t.exit if still_open else None,
                                    "r_topstep": None if still_open else round(rs.get("net_topstep", rs["net_bot"]), 4),
                                    "r_bot": None if still_open else round(rs["net_bot"], 4)}
                for flag in ("notified_entry", "notified_exit", "micros", "close_at", "pc", "pc_absent"):
                    if flag in before.get(t.entry_ts, {}):
                        kept[t.entry_ts][flag] = before[t.entry_ts][flag]
            try:
                lv = sl.chart_levels(strat, candles) if strat not in sl.DAILY_1H else None
            except Exception:  # noqa: BLE001 — un niveau de graphique ne doit jamais casser le suivi
                log.exception("niveaux graphique %s", name)
                lv = None
            if lv:
                rec["levels"] = lv
            else:
                rec.pop("levels", None)
            self._keep_announced(before, kept, int(now.timestamp()))
            if live_since:
                self._live_signals(name, asset, list(kept.values()), parse_iso(live_since), now, live_end)
            rec["trades"] = sorted(kept.values(), key=lambda t: t["entry_ts"])
            rec["checked_hour"] = iso(hour)
            closed_rs = [t["r_topstep"] for t in rec["trades"] if t["status"] == "closed"]
            rec["n"] = len(closed_rs)
            rec["mean_r"] = round(sum(closed_rs) / len(closed_rs), 4) if closed_rs else None
            changed = True
        if changed:
            self.store.save_lab_shadow(data)
        return data

    def _topstep_balance(self) -> float:
        try:
            import json as _json
            return float(_json.loads((self.store.dir / "topstep" / "dashboard.json").read_text(encoding="utf-8"))["balance"])
        except (OSError, ValueError, KeyError, TypeError):
            return 50_000.0

    KEEP_MAX = 3 * 86400

    @staticmethod
    def _keep_announced(before: dict[int, dict[str, Any]], kept: dict[int, dict[str, Any]], now: int) -> None:
        """Un trade déjà annoncé sur Telegram que le recalcul ne retrouve plus (bougies Yahoo revues entre deux
        passages) reste ouvert tel quel. Avant le 19/10, il disparaissait sans message de sortie (et la copie MT5
        était fermée), puis revenait plus tard comme un nouveau signal : message envoyé deux fois."""
        for ts, old in before.items():
            if ts in kept or old.get("status") != "open" or not old.get("notified_entry"):
                continue
            old = dict(old)
            end = old.get("close_at") or ts + Engine.KEEP_MAX
            if now >= end and old.get("last"):
                sg = 1 if old["direction"] == "long" else -1
                r = round(sg * (old["last"] - old["entry"]) / old["risk"], 4) if old["risk"] else 0.0
                old.update(status="closed", reason="sortie à l'heure prévue", exit_ts=end, exit=old["last"],
                           last=None, r_topstep=r, r_bot=r)
            kept[ts] = old
            if old["status"] == "open":                  # une position à la fois : pas de nouveau signal par-dessus
                for k in [k for k, t in kept.items() if k > ts and not t.get("notified_entry")]:
                    del kept[k]

    def _taille(self, asset, opened: datetime) -> float | None:
        """Taille conseillée de l'essai 56 (information), sur les bougies 1 h Yahoo (2 ans) regroupées par jour de
        New York, jours d'avant celui du trade."""
        try:
            rows = market.fetch_candles_1h_long(asset)
        except (ProviderError, ValueError):
            return None
        ny = ZoneInfo("America/New_York")
        day = opened.astimezone(ny).date()
        days: dict[Any, list[float]] = {}
        for c in rows:
            d = datetime.fromtimestamp(c.ts, ny).date()
            if d >= day:
                continue
            r = days.get(d)
            days[d] = [c.high, c.low, c.close] if r is None else [max(r[0], c.high), min(r[1], c.low), c.close]
        k = taille.factor([days[d] for d in sorted(days)])
        return None if k is None else round(k, 2)

    def _live_signals(self, name: str, asset, trades: list[dict[str, Any]], since: datetime, now: datetime,
                      until: datetime | None = None) -> None:
        """Stratégie passée en signaux réels (strategies.LIVE) : message Telegram à l'entrée (avec les micros
        Topstep) et à la sortie ; la sortie est aussi inscrite au journal du compte Topstep simulé."""
        from . import strategies as sl
        from .topstep import FEES as TOPSTEP_FEES, PRODUCTS, in_session as topstep_session
        tz = ZoneInfo(self.cfg.timezone)
        acct = self.topstep()
        mult = PRODUCTS[asset.key][1] if asset.key in PRODUCTS else 1.0
        symbol = PRODUCTS[asset.key][0] if asset.key in PRODUCTS else asset.label
        digits = self._digits(asset.key)
        money = lambda x: f"{x:,.0f}".replace(",", " ")  # noqa: E731
        for t in sorted(trades, key=lambda x: x["entry_ts"]):
            opened = datetime.fromtimestamp(t["entry_ts"], timezone.utc)
            if opened < since or now - opened > timedelta(hours=6) and not t.get("notified_entry"):
                continue                                    # rien d'ancien n'est envoyé au lancement
            if until is not None and opened >= until and not t.get("notified_entry"):
                continue                                    # signaux réels arrêtés : plus de nouvelle entrée
            long = t["direction"] == "long"
            if not t.get("notified_entry"):
                strat = name.split(":")[0]
                # PC allumé : c'est le pont MT5 qui annonce (pc_link) ; GitHub tient quand même Topstep et la Simulation
                owner = pc_link.entry_owner(os.environ.get(pc_link.VAR), strat, t["entry_ts"], t["direction"],
                                            now.timestamp())
                if owner == "wait":
                    continue
                if owner == "absent":
                    # PC allumé, pas de signal sur les prix MT5 : ni Telegram, ni copie, ni Topstep, ni Simulation
                    t.update(notified_entry=iso(now), pc=True, pc_absent=True)
                    continue
                if strat in sl.OVERNIGHT:
                    hold = sl.OVERNIGHT[strat]
                    close_at = t["entry_ts"] + hold if hold else None
                else:
                    close_at = sl.session_close_ts(t["entry_ts"])
                risk_usd = self._topstep_balance() * acct.risk_pct() / 100.0
                per_micro = t["risk"] * mult
                micros = max(1, min(50, int(risk_usd // per_micro))) if per_micro > 0 else 1
                if not topstep_session(opened):
                    micros = None                   # entrée de nuit : pas dans le compte Topstep (29/10/2026)
                t["micros"], t["close_at"] = micros, close_at
                fmt_end = "%d/%m %H:%M" if close_at and close_at - t["entry_ts"] > 86400 else "%H:%M"
                end = datetime.fromtimestamp(close_at, timezone.utc).astimezone(tz).strftime(fmt_end) if close_at else "?"
                strat = name.split(":")[0]
                label = LIVE_SUMMARY.get(strat, (strat, ""))[0]
                hh = opened.astimezone(tz).strftime("%H:%M")
                bar15 = (opened - timedelta(minutes=15)).astimezone(tz).strftime("%H:%M")
                bar5 = (opened - timedelta(minutes=5)).astimezone(tz).strftime("%H:%M")
                target = None
                if strat == "creux_repris_15m":
                    target = t["entry"] + (3 if long else -3) * t["risk"]
                    why = f"creux repris sur la bougie 15 min de {bar15}"
                    exit_txt = f"objectif, SL, au bout de 4 h, ou au plus tard à {end}"
                    note = "Creux repris Nasdaq (essai 15) : pas encore prouvé en réel."
                elif strat.startswith("noise_area"):
                    why = f"le prix sort de sa zone de bruit (bougie 5 min de {bar5})"
                    exit_txt = (f"quand le prix revient dans la zone (contrôlé chaque demi-heure), au SL, "
                                f"ou au plus tard à {end}")
                    note = ("Zone de bruit Nasdaq, prouvée sur 2014-2026 (essai 24) : beaucoup de petites pertes, "
                            "quelques gros gains." + (" SL d'au moins 1 ATR 15 min." if strat == "noise_area_v2" else ""))
                elif strat == "swing_w3":
                    why = f"reprise de la tendance (bougie 15 min de {bar15})"
                    exit_txt = f"SL suiveur remonté sous les creux 1 h, au plus tard le {end}"
                    note = "Swing W3 Bitcoin, prouvé sur 2017-2026 (essai 24)."
                elif strat == "nuit_asie":
                    why = f"achat à l'ouverture de la nuit asiatique ({hh}, 18:00 à New York)"
                    exit_txt = f"vente à {end} (03:00 à New York), ou au SL de sécurité (1 % sous l'entrée)"
                    note = ("Nuit asiatique or, prouvée sur 2014-2026 (essai 27). L'écart du courtier est souvent "
                            "large juste à la réouverture.")
                elif strat == "cassure_williams":
                    midnight = datetime.combine(opened.date() + timedelta(days=1), datetime.min.time(), timezone.utc)
                    why = f"le prix dépasse l'ouverture du jour + la moitié de l'amplitude d'hier (bougie de {hh})"
                    exit_txt = (f"vente à {midnight.astimezone(tz).strftime('%H:%M')} (00:00 UTC), "
                                "ou au SL (ouverture du jour)")
                    note = "Cassure Larry Williams Bitcoin, prouvée sur 2017-2026 (essai 30), mais 2022 et 2025 négatives."
                elif strat == "double7":
                    why = "plus basse clôture des 7 derniers jours, au-dessus de la moyenne 200 jours"
                    exit_txt = "vente à la 1re clôture (16:00 New York) au plus haut des 7 jours, au SL, ou au bout de 10 jours"
                    note = ("Double 7 Nasdaq (essai 52) : 65 % de gagnants sur 2014-2026, environ 1 trade par mois, "
                            "gardé plusieurs jours. Seule réussite sur 18 essais : à confirmer en direct.")
                elif strat == "donchian_1h":
                    why = f"cassure du canal des 10 dernières heures (bougie 1 h de {hh})"
                    exit_txt = "cassure du canal dans l'autre sens, ou au SL"
                    note = "Donchian 1 h Bitcoin, prouvé sur 2017-2026 (essai 24)."
                else:
                    why = f"cassure du canal des 10 dernières heures (bougie 1 h de {hh})"
                    exit_txt = f"cassure du canal dans l'autre sens, ou au plus tard à {end}"
                    note = "Donchian or (essai 8) : validé en backtest, pas prouvé en réel."
                chg = lambda v, e=t["entry"]: msg.pct((v / e - 1) * 100.0)  # noqa: E731
                lines = [f"<b>{'↗️ ACHAT' if long else '↘️ VENTE'} · {msg.esc(asset.label)}</b> · {msg.esc(label)}",
                         f"Entrée {msg.code_price(t['entry'], digits)}",
                         f"SL     {msg.code_price(t['stop'], digits)}  {chg(t['stop'])}",
                         (f"TP     {msg.code_price(target, digits)}  {chg(target)}" if target is not None
                          else "TP     aucun"),
                         f"Sortie : {exit_txt} (heure de Paris).",
                         "",
                         f"Pourquoi : {why}"]
                if micros is None:
                    topstep = "Topstep : pas pris (entrée de nuit, hors des heures du compte)"
                else:
                    topstep = f"Topstep : {micros} {symbol} · risque {money(micros * per_micro)} $"
                    if strat in sl.OVERNIGHT:
                        topstep += " <i>(gardé la nuit : interdit sur un vrai compte Topstep)</i>"
                lines.append(topstep)
                sizing = self._lab_portfolio(name, asset, t, opened, open_=True)
                cur = self.portfolio.data.get("currency", self.cfg.portfolio_currency)
                if sizing:
                    lines.append(msg.sizing_line(sizing, cur))
                if strat in taille.STRATS:
                    t["taille_x"] = self._taille(asset, opened)
                    if taille.line(t["taille_x"]):
                        lines.append(taille.line(t["taille_x"]))
                lines.append("MT5 démo : copié tout seul par le pont du PC"
                             + (" (au moins 0,05 lot)" if strat == "nuit_asie" else f" ({msg.num(mt5_copy.RISK_PCT * 100, 0)} % du solde au SL)"))
                lines.append(f"<i>{msg.esc(note)} Le bot ne passe aucun ordre réel.</i>")
                if owner == "pc":
                    t["pc"] = True
                else:
                    avis = self._avis(f"lab-{strat}-{t['entry_ts']}", strat, asset.key, t["direction"], t["entry"],
                                      t["stop"], target, exit_txt, opened)
                    notify("\n".join(lines), html=True, key=f"lab-{strat}-{t['entry_ts']}",
                           buttons=msg.site_buttons(self.cfg.site_url, asset.key), avis=avis)
                t["notified_entry"] = iso(now)
            tag = "v2" if name.startswith("noise_area_v2") else ""
            if t["status"] != "closed" and t.get("notified_entry") and not t.get("pc_absent") and t.get("micros") \
                    and asset.key in PRODUCTS:
                # trade ouvert : visible dans « trades ouverts » du compte Topstep dès l'entrée (26/10/2026)
                acct.set_open(asset.key, t["direction"], t["entry"], t["stop"], None, int(t["micros"]), opened,
                              datetime.fromtimestamp(t["close_at"], timezone.utc) if t.get("close_at") else None,
                              note=f"signal réel {name}", tag=tag)
            if t["status"] == "closed" and not t.get("notified_exit") and t.get("pc_absent"):
                t["notified_exit"] = iso(now)
            if t["status"] == "closed" and not t.get("notified_exit"):
                strat = name.split(":")[0]
                label = LIVE_SUMMARY.get(strat, (strat, ""))[0]
                micros = int(t.get("micros") or 0)
                why = {"heure": "fin de séance (15:00 à Chicago)", "canal": "cassure du canal 10 h", "stop": "SL touché",
                       "durée": "durée maximale (4 h)" if name.startswith("creux_repris_15m") else
                       "durée maximale (5 jours)" if name.startswith("swing_w3") else "durée maximale",
                       "objectif": "TP touché", "trou": "trou dans les données",
                       "bornes": "retour dans la zone de bruit", "vendredi": "fin de semaine",
                       "matin": "fin de la nuit (03:00 à New York)",
                       "minuit": "fin du jour (00:00 UTC)"}.get(t.get("reason"), t.get("reason") or "")
                sign = 1 if long else -1
                fee, tick = TOPSTEP_FEES.get(asset.key, (0.0, 0.0))
                usd = (t["exit"] - t["entry"]) * sign * mult * micros - (fee + tick) * micros
                row = self._lab_portfolio(name, asset, t, opened, open_=False)
                gain = (t.get("r_topstep") or 0) > 0
                head = "✅ GAIN" if gain else "❌ PERTE"
                minutes = int((t["exit_ts"] - t["entry_ts"]) // 60)
                lines = [f"<b>{head} · {msg.esc(asset.label)} {'Achat' if long else 'Vente'}</b> · {msg.esc(label)}",
                         f"{msg.price(t['entry'], digits)} → {msg.price(t['exit'], digits)} · "
                         f"{msg.pct((t['exit'] / t['entry'] - 1) * 100.0 * sign)} · {msg.duration_text(minutes)}",
                         f"Raison : {why}",
                         "",
                         f"Topstep : <b>{msg.money(usd, sign=True)}</b> ({micros} {symbol}, frais compris)" if micros
                         else "Topstep : pas pris (entrée de nuit)"]
                cur = self.portfolio.data.get("currency", self.cfg.portfolio_currency)
                if row:
                    lines.append(f"Simulation : <b>{msg.money(row['pnl'], cur, sign=True)}</b> · "
                                 f"balance {msg.money(row['balance_after'], cur)}")
                else:
                    lines.append("Simulation : trade non pris")
                lines.append("MT5 démo : résultat dans l'onglet Démo MT5 (le pont ferme la copie tout seul)")
                if not (t.get("pc") and pc_link.alive(os.environ.get(pc_link.VAR), now.timestamp())):
                    notify("\n".join(lines), html=True, reply_to=f"lab-{strat}-{t['entry_ts']}",
                           buttons=msg.site_buttons(self.cfg.site_url, asset.key))
                t["notified_exit"] = iso(now)
                try:
                    if micros:
                        acct.add_journal(asset.key, t["direction"], t["entry"], t["exit"], micros, opened,
                                         datetime.fromtimestamp(t["exit_ts"], timezone.utc), note=f"signal réel {name}",
                                         tag="v2" if strat == "noise_area_v2" else "")
                except ValueError as exc:
                    log.info("journal Topstep : %s", exc)
                acct.drop_open(asset.key, opened, "v2" if strat == "noise_area_v2" else "")


    # ------------------------------------------------------------- trades de l'agent IA (démo MT5 du PC)
    # 29/10/2026, demande de Yanisse : la Simulation et le compte Topstep prennent aussi les trades de l'agent IA
    # (chasse et méthode Hugo), lus dans l'état du démo que le pont publie (PC_DEMO) ; Topstep sans les entrées de nuit
    AGENT_SINCE = datetime(2026, 10, 29, 17, 0, tzinfo=timezone.utc)
    AGENT_ORIGINS = {"Agent IA": "ag", "Méthode Hugo": "hu"}
    AGENT_SYMBOLS = {"XAUUSD+": "gold", "NAS100": "nasdaq", "SP500": "sp500", "BTCUSD": "bitcoin", "ETHUSD": "ethereum"}

    def agent_trades(self, demo: dict[str, Any] | None) -> list[dict[str, Any]]:
        """Trades de l'agent IA du démo (ouverts et fermés), avec stop, depuis AGENT_SINCE."""
        if not isinstance(demo, dict):
            return []
        out = []
        cols = demo.get("cols") or []
        rows = [dict(zip(cols, r)) for r in demo.get("closed") or []]
        rows += [{**p, "closed": None, "close": None} for p in demo.get("positions") or []]
        for r in rows:
            tag = self.AGENT_ORIGINS.get(r.get("origin"))
            asset = self.AGENT_SYMBOLS.get(r.get("symbol"))
            try:
                opened, entry, stop = int(r["opened"]), float(r["open"]), float(r["sl"])
            except (KeyError, TypeError, ValueError):
                continue
            if tag is None or asset is None or asset not in self.cfg.assets or entry == stop \
                    or opened < self.AGENT_SINCE.timestamp():
                continue
            out.append({"id": f"agent-{tag}-{opened}", "tag": tag, "asset": asset,
                        "direction": "long" if r.get("side") == "achat" else "short", "entry": entry, "stop": stop,
                        "target": float(r["tp"]) if r.get("tp") else None, "opened": opened,
                        "closed": int(r["closed"]) if r.get("closed") else None,
                        "exit": float(r["close"]) if r.get("close") is not None else None,
                        "label": "agent IA (chasse)" if tag == "ag" else "agent IA (méthode Hugo)"})
        return out

    # 30/10/2026, choix de Yanisse : PC allumé, la Simulation prend aussi les trades des stratégies calculés sur le PC
    # (prix MT5) au lieu de ceux de GitHub (prix Yahoo) ; Topstep garde les prix des contrats à terme (Yahoo)
    PC_LAB_SINCE = datetime(2026, 10, 30, 22, 30, tzinfo=timezone.utc)

    def pc_bot_trades(self, trades: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
        """Trades calculés sur le PC (prix MT5, variable PC_TRADES) : bot classique depuis AGENT_SINCE (Simulation et
        Topstep ; PC allumé, GitHub se tait sur ce bot), stratégies depuis PC_LAB_SINCE (Simulation seulement)."""
        out = []
        for t in trades or []:
            try:
                opened = int(parse_iso(t["created_at"]).timestamp())
                entry, stop = float(t["entry"]), float(t["stop_loss"])
            except (KeyError, TypeError, ValueError):
                continue
            lab = t.get("source") == "lab"
            since = self.PC_LAB_SINCE if lab else self.AGENT_SINCE
            if t.get("asset") not in self.cfg.assets or entry == stop or opened < since.timestamp():
                continue
            done = t.get("status") != "open" and t.get("close_price") is not None and t.get("closed_at")
            strat = t.get("strategy") or ""
            out.append({"id": t["id"], "tag": "pl" if lab else "bo", "asset": t["asset"], "direction": t["direction"],
                        "entry": entry, "stop": stop, "target": t.get("take_profit"), "opened": opened,
                        "source": "lab" if lab else "bot", "status": t.get("status"),
                        "closed": int(parse_iso(t["closed_at"]).timestamp()) if done else None,
                        "exit": float(t["close_price"]) if done else None,
                        "label": strat if lab else "bot classique (PC)"})
        return out

    def agent_accounts(self, demo: dict[str, Any] | None = None, now: datetime | None = None,
                       pc_bot: list[dict[str, Any]] | None = None) -> int:
        """Reporte les trades de l'agent IA et du bot classique du PC dans la Simulation et le compte Topstep.
        Renvoie le nombre de changements."""
        if not self.TOPSTEP:
            return 0
        if pc_bot is None:
            pc_bot = pc_link.trades(os.environ.get(pc_link.TRADES))
            if pc_bot is None:
                pc_bot = (self.store._read(self.store.dir / "live" / "bot_pc.json", None) or {}).get("trades")
        if demo is None:
            raw = os.environ.get("PC_DEMO")
            try:
                demo = json.loads(raw) if raw else self.store._read(self.store.dir / "live" / "demo.json", None)
            except ValueError:
                return 0
        from .topstep import PRODUCTS, in_session
        if self.portfolio.store is not self.store:            # magasin remplacé après coup (tests, outils)
            self.portfolio = Portfolio(self.store, self.cfg)
        items = self.pc_bot_trades(pc_bot)
        if isinstance(demo, dict) and demo.get("off"):  # sans « off » : pont d'avant le 30/10/2026, heures pas sûres
            items = self.agent_trades(demo) + items
        acct = None
        pf = self.portfolio.data
        done = {h["id"] for h in pf.get("history", [])} | {x.get("id") for x in pf.get("skipped", [])}
        seen = {self._agent_print(h["asset"], h["direction"], h["entry"], h.get("exit"), h.get("opened_at"),
                                  h.get("closed_at")) for h in pf.get("history", []) if h.get("source") == "agent"}
        changed = 0
        for t in items:
            asset = self.cfg.assets[t["asset"]]
            opened = datetime.fromtimestamp(t["opened"], timezone.utc)
            fp = None
            if t["closed"] is not None and t["tag"] != "bo":    # empreinte : relevés MT5 de l'agent seulement
                fp = self._agent_print(t["asset"], t["direction"], t["entry"], t["exit"], iso(opened),
                                       iso(datetime.fromtimestamp(t["closed"], timezone.utc)))
                if fp in seen and t["id"] not in done:
                    continue                                # même trade, heures décalées (voir _agent_print)
                seen.add(fp)
            if max(t["opened"], t["closed"] or 0) > (now or utcnow()).timestamp() + 300:
                continue                                    # heure dans le futur : heure du serveur mal lue
            sig = Signal(id=t["id"], asset=asset.key, asset_label=asset.label, direction=t["direction"],
                         entry=t["entry"], take_profit=t["target"] or t["entry"], stop_loss=t["stop"], risk_reward=0.0,
                         confidence="moyen", score=0.0, criteria=[], rationale=t["label"], news_context="",
                         created_at=iso(opened), expires_at=iso(opened), source=t.get("source", "agent"))
            if t["id"] not in done:                         # Simulation
                if t["id"] not in pf.get("open", {}):
                    self.portfolio.on_open(sig, asset)
                    changed += 1
                if t["closed"] is not None and t["id"] in self.portfolio.data.get("open", {}):
                    sig.status, sig.close_price = t.get("status") or "agent", t["exit"]
                    sig.closed_at = iso(datetime.fromtimestamp(t["closed"], timezone.utc))
                    self.portfolio.on_close(sig, asset)
                    changed += 1
            if t["tag"] == "pl" or asset.key not in PRODUCTS or not in_session(opened):
                continue                                    # Topstep : pas d'entrée de nuit, stratégies sur Yahoo
            acct = acct or self.topstep()
            rid = acct.journal_id(asset.key, opened, t["tag"])
            if any(j["id"] == rid for j in acct.state.get("journal", [])):
                continue
            if fp is not None and fp in {
                    self._agent_print(j["asset"], j["direction"], j["entry"], j.get("exit"), j.get("opened_at"),
                                      j.get("closed_at"))
                    for j in acct.state.get("journal", []) if j["id"].endswith(t["tag"])}:
                continue
            row = next((r for r in acct.state.get("open_lab", []) if r["id"] == rid), None)
            micros = int(row["contracts"]) if row else self._agent_micros(asset.key, t)
            note = f"trade de l'{t['label']}" if t["tag"] != "bo" else f"signal du {t['label']}"
            if t["closed"] is None:
                if row is None:
                    acct.set_open(asset.key, t["direction"], t["entry"], t["stop"], t["target"], micros, opened,
                                  note=note, tag=t["tag"])
                    changed += 1
                continue
            try:
                acct.add_journal(asset.key, t["direction"], t["entry"], t["exit"], micros, opened,
                                 datetime.fromtimestamp(t["closed"], timezone.utc), note=note, tag=t["tag"])
            except ValueError as exc:
                log.info("journal Topstep (agent) : %s", exc)
            acct.drop_open(asset.key, opened, t["tag"])
            changed += 1
        return changed

    @staticmethod
    def _agent_print(asset: str, direction: str, entry: float, exit_: float | None, opened_at: str | None,
                     closed_at: str | None) -> tuple | None:
        """Empreinte d'un trade fermé de l'agent, sans son heure : actif, sens, entrée, sortie et durée à la seconde.
        Le 30/10/2026, après la fermeture des marchés, le PC a mal lu l'heure du serveur Vantage et a envoyé les
        mêmes trades décalés de 30 min à 3 h : chaque décalage entrait comme un nouveau trade (le −205 $ trois fois
        en Simulation). Deux vrais trades n'ont jamais la même entrée, la même sortie et la même durée."""
        if exit_ is None or not opened_at or not closed_at:
            return None
        dur = int((parse_iso(closed_at) - parse_iso(opened_at)).total_seconds())
        return asset, direction, round(float(entry), 5), round(float(exit_), 5), dur

    def _agent_micros(self, asset_key: str, t: dict[str, Any]) -> int:
        from .topstep import PRODUCTS
        acct = self.topstep()
        per_micro = abs(t["entry"] - t["stop"]) * PRODUCTS[asset_key][1]
        risk_usd = self._topstep_balance() * acct.risk_pct() / 100.0
        return max(1, min(50, int(risk_usd // per_micro))) if per_micro > 0 else 1

    def _lab_portfolio(self, name: str, asset, t: dict[str, Any], opened: datetime,
                       open_: bool) -> dict[str, Any] | None:
        """Les signaux réels des stratégies prouvées passent aussi par la simulation de compte (onglet Simulation),
        comme ceux du bot : taille au même % de risque à l'entrée, résultat appliqué à la sortie."""
        stop = t.get("stop") or t["entry"]
        sig = Signal(id=f"lab-{name.split(':')[0]}-{t['entry_ts']}", asset=asset.key, asset_label=asset.label,
                     direction=t["direction"], entry=t["entry"], take_profit=t.get("target") or t["entry"],
                     stop_loss=stop, risk_reward=0.0, confidence="moyen", score=0.0, criteria=[],
                     rationale=name.split(":")[0], news_context="", created_at=iso(opened), expires_at=iso(opened),
                     source="lab")
        if self.portfolio.store is not self.store:            # magasin remplacé après coup (tests, outils)
            self.portfolio = Portfolio(self.store, self.cfg)
        raw = os.environ.get(pc_link.VAR)
        if open_ and pc_link.alive(raw, utcnow().timestamp()) and name.split(":")[0] in pc_link.local_strats(raw):
            return None                     # PC allumé : la Simulation prend le trade du PC (prix MT5, agent_accounts)
        try:
            if open_:
                return self.portfolio.on_open(sig, asset)
            sig.status, sig.close_price = t.get("reason") or "closed", t["exit"]
            sig.closed_at = iso(datetime.fromtimestamp(t["exit_ts"], timezone.utc))
            return self.portfolio.on_close(sig, asset)
        except (KeyError, TypeError, ValueError) as exc:
            log.info("simulation (%s) : %s", name, exc)
            return None

    # ------------------------------------------------------------- live
    LIVE_CANDLES = 288         # 24 h de bougies 5 min (le site en tire aussi les vues 15 min et 1 h)
    LIVE_DAYS = 2              # historique chargé pour l'instantané

    def write_live_snapshot(self, now: datetime | None = None) -> list[str]:
        """Publie, pour chaque actif, les dernières bougies 5 min et les niveaux des signaux ouverts.

        Sert le graphique « live » du site : rafraîchi à chaque passage du bot (≈ 5 min).
        """
        now = now or utcnow()
        open_sigs = [s for s in self.store.open_signals() if s.source != "shadow"]
        closed = [s for s in self.store.history() if s.source != "shadow" and s.closed_at]
        written = []
        for key, asset in self.cfg.assets.items():
            try:
                raw = market.fetch_candles_5m(asset, days=self.LIVE_DAYS)
            except ProviderError as exc:
                log.info("%s : instantané live indisponible (%s)", asset.label, exc)
                continue
            # closed_candles attend la DURÉE d'une bougie (5 min), pas un nombre : on tronque ensuite
            candles = ind.closed_candles(raw, int(now.timestamp()), 300)[-self.LIVE_CANDLES:]
            if not candles:
                continue
            digits = max(0, len(str(asset.tick_size).split(".")[-1])) if asset.tick_size < 1 else 2
            r = lambda v: round(float(v), digits)  # noqa: E731
            levels = [{"id": s.id, "direction": s.direction, "entry": s.entry, "take_profit": s.take_profit,
                       "stop_loss": s.stop_loss, "source": s.source, "horizon": s.horizon or "1h",
                       "created_at": s.created_at, "expires_at": s.expires_at,
                       "manual_exit": (s.meta or {}).get("manual_exit")}
                      for s in open_sigs if s.asset == key]
            # trades clôturés pendant la fenêtre affichée : flèches d'entrée et de sortie sur le graphique
            first = candles[0].ts
            trades = [{"id": s.id, "direction": s.direction, "entry": s.entry, "created_at": s.created_at,
                       "closed_at": s.closed_at, "close_price": s.close_price, "status": s.status,
                       "pnl_pct": s.pnl_pct, "source": s.source}
                      for s in closed if s.asset == key and parse_iso(s.created_at).timestamp() >= first]
            self.store.save_live(key, {
                "asset": key, "label": asset.label, "updated_at": iso(now), "interval": "5m", "digits": digits,
                "candles": [[c.ts, r(c.open), r(c.high), r(c.low), r(c.close)] for c in candles],
                "last": r(candles[-1].close), "open_signals": levels, "trades": trades[-40:],
            })
            written.append(key)
        return written

    # ------------------------------------------------------------------ tick
    def check_pc(self, now: datetime) -> str | None:
        """Prévient sur Telegram quand le PC (pont MT5) ne donne plus signe de vie, puis quand il revient."""
        raw = os.environ.get(pc_link.VAR)
        st = self.store.state()
        event, down = pc_link.watch(raw, now.timestamp(), st.get("pc_down"),
                                    st.get("pc_down_told"))
        told = int(now.timestamp()) if event == "down" else st.get("pc_down_told") if down else None
        if (down, told) != (st.get("pc_down"), st.get("pc_down_told")):
            st["pc_down"], st["pc_down_told"] = down, told
            self.store.save_state(st)
        if event == "down":
            at = datetime.fromtimestamp(down, ZoneInfo("Europe/Paris"))
            long_ago = now.timestamp() - down >= 86400
            since = at.strftime("le %d/%m à %H:%M" if long_ago else "%H:%M")
            notify(f"⚠️ <b>Le PC ne répond plus</b> depuis {since} (heure de Paris).\n"
                   "Le pont MT5 est arrêté : les trades démo ne sont plus copiés ni fermés par les règles. "
                   "Telegram, Topstep et la Simulation continuent depuis GitHub.\n"
                   "À faire : rallumer le PC, ouvrir MetaTrader 5 puis l'icône TradingBot.", html=True)
        elif event == "up":
            notify("✅ <b>Le PC est revenu</b> : le pont MT5 tourne de nouveau.", html=True, silent=True)
        return event

    def check_stop_rules(self, now: datetime) -> list[str]:
        """Règles d'arrêt (arret.py) des stratégies en réel, bot classique compris, sans dépendre du PC : prévient sur
        Telegram quand une stratégie passe à « surveiller » ou « ombre ». Rien n'est coupé tout seul."""
        rows = arret.from_lab(self.store.lab_shadow(), live_only=True)
        bot = arret.from_history(self.store.history())
        if bot:
            rows.append(bot)
        st = self.store.state()
        before = st.get("stop_rules") or {}
        after = {r["strategy"]: r["state"] for r in rows}
        rank = {"ok": 0, "surveiller": 1, "ombre": 2}
        worse = [r for r in rows if rank[r["state"]] > rank.get(before.get(r["strategy"], "ok"), 0)]
        if after != before:
            st["stop_rules"] = after
            self.store.save_state(st)
        out = arret.lines(worse)
        if out:
            notify("<b>Règles d'arrêt</b>\n" + "\n".join(msg.esc(x) for x in out), html=True)
        return out

    def tick(self, now: datetime | None = None) -> dict[str, Any]:
        """Un passage complet : commandes reçues, suivi des signaux ouverts, puis scan si l'intervalle est écoulé."""
        now = now or utcnow()
        try:
            self.welcome_new_chats()
        except Exception:  # noqa: BLE001 — un guide non envoyé ne doit pas casser le passage
            log.exception("envoi du guide aux nouveaux chats")
        try:
            self.process_commands(now)
        except Exception:  # noqa: BLE001
            log.exception("traitement des commandes Telegram")
        closed = self.track(now)
        try:
            self.write_live_snapshot(now)
        except Exception:  # noqa: BLE001 — le graphique ne doit jamais casser un passage
            log.exception("instantané live")
        try:
            self.lab_shadow(now)
        except Exception:  # noqa: BLE001 — le suivi en ombre ne doit jamais casser un passage
            log.exception("laboratoire en ombre")
        try:
            self.long_trend(now)
        except Exception:  # noqa: BLE001 — suivi en silence : ne doit jamais casser un passage
            log.exception("tendance longue Bitcoin et Ethereum")
        try:
            self.agent_accounts()
        except Exception:  # noqa: BLE001 — les trades de l'agent ne doivent jamais casser un passage
            log.exception("trades de l'agent IA (Simulation, Topstep)")
        try:
            self.check_drift(now)
        except Exception:  # noqa: BLE001 — l'alerte de décrochage ne doit jamais casser un passage
            log.exception("alerte de décrochage")
        try:
            self.check_pc(now)
        except Exception:  # noqa: BLE001 — l'alerte de panne du PC ne doit jamais casser un passage
            log.exception("alerte de panne du PC")
        try:
            self.check_stop_rules(now)
        except Exception:  # noqa: BLE001 — les règles d'arrêt ne doivent jamais casser un passage
            log.exception("règles d'arrêt")
        st = self.store.state()
        last_scan = parse_iso(st["last_scan"]) if st.get("last_scan") else None
        new: list[Signal] = []
        if last_scan is None or now - last_scan >= timedelta(minutes=self.cfg.scan_interval_minutes - 1):
            new = self.scan(now)
        return {"closed": [s.id for s in closed], "new": [s.id for s in new]}
