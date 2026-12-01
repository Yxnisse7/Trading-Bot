# Trading-Bot — rapport

_Mis à jour le 01/12/2026 à 19:11 (Europe/Paris)._

## Vue d'ensemble

- Trades clôturés : **199**
- Taux de réussite cumulé (TP / (TP+SL)) : **36%** — hasard attendu 37%, avantage **-1%**
- P&L théorique cumulé, net des coûts estimés (somme des % par trade, sans levier) : **-8.49 %** (brut -4.14 %)
- Signaux ouverts : **4**
- Signaux fantômes (suivis en silence pour l'apprentissage) : **2104** clôturés, 28 ouverts, taux de réussite 34% (hasard attendu 36%)

## Signaux ouverts

| Heure | Actif | Sens | Entrée | TP | SL | Confiance | Source | Expire |
|---|---|---|---:|---:|---:|---|---|---|
| 01/12 17:06 | Nasdaq 100 (NQ) | long | 27483.5 | 27816.5 | 27372.5 | fort | signaux du bot | 17:06 |
| 01/12 17:16 | Nasdaq 100 (NQ) | long | 27477.0 | 27810.0 | 27366.0 | fort | signaux du bot | 17:16 |
| 01/12 17:21 | Nasdaq 100 (NQ) | long | 27470.5 | 27803.5 | 27359.5 | fort | signaux du bot | 17:21 |
| 01/12 17:26 | Nasdaq 100 (NQ) | long | 27463.0 | 27784.75 | 27355.75 | fort | signaux du bot | 17:26 |

## Statistiques

### Par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 24 | 6 | 9 | 9 | 40% | -0.050 % |
| ethereum | 11 | 2 | 6 | 3 | 25% | -0.163 % |
| gold | 39 | 13 | 17 | 9 | 43% | -0.034 % |
| nasdaq | 96 | 29 | 56 | 11 | 34% | -0.038 % |
| sp500 | 29 | 8 | 13 | 8 | 38% | -0.018 % |

### Par sens

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| long | 104 | 24 | 53 | 27 | 31% | -0.055 % |
| short | 95 | 34 | 48 | 13 | 41% | -0.029 % |

### Par confiance

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| fort | 195 | 57 | 99 | 39 | 37% | -0.042 % |
| manuel | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| moyen | 3 | 1 | 2 | 0 | 33% | -0.052 % |

### Par critère technique

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 198 | 58 | 101 | 39 | 36% | -0.042 % |
| corr | 23 | 5 | 12 | 6 | 29% | -0.050 % |
| level | 20 | 4 | 12 | 4 | 25% | -0.059 % |
| macd | 57 | 14 | 30 | 13 | 32% | -0.038 % |
| orb | 31 | 7 | 17 | 7 | 29% | -0.062 % |
| pdhl | 27 | 9 | 12 | 6 | 43% | +0.046 % |
| rsi | 171 | 53 | 83 | 35 | 39% | -0.028 % |
| trend_15m | 198 | 58 | 101 | 39 | 36% | -0.042 % |
| trend_1h | 198 | 58 | 101 | 39 | 36% | -0.042 % |
| trend_5m | 180 | 54 | 90 | 36 | 38% | -0.036 % |
| volume | 6 | 2 | 3 | 1 | 40% | -0.114 % |
| vwap | 196 | 58 | 99 | 39 | 37% | -0.039 % |

### Par contexte d'actualité

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| actualité calme | 76 | 22 | 33 | 21 | 40% | +0.014 % |
| actualité chargée | 123 | 36 | 68 | 19 | 35% | -0.077 % |

### Par heure d'émission (UTC)

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| 00h | 2 | 1 | 1 | 0 | 50% | -0.049 % |
| 01h | 1 | 1 | 0 | 0 | 100% | +0.407 % |
| 03h | 1 | 0 | 0 | 1 | n/a | -0.034 % |
| 04h | 1 | 0 | 0 | 1 | n/a | +0.090 % |
| 05h | 1 | 0 | 0 | 1 | n/a | +0.182 % |
| 06h | 2 | 0 | 1 | 1 | 0% | -0.127 % |
| 07h | 8 | 5 | 0 | 3 | 100% | +0.118 % |
| 08h | 7 | 1 | 6 | 0 | 14% | -0.175 % |
| 09h | 5 | 1 | 3 | 1 | 25% | -0.145 % |
| 10h | 2 | 1 | 0 | 1 | 100% | +0.065 % |
| 11h | 6 | 2 | 2 | 2 | 50% | +0.045 % |
| 12h | 6 | 3 | 3 | 0 | 50% | -0.021 % |
| 13h | 10 | 0 | 8 | 2 | 0% | -0.145 % |
| 14h | 20 | 8 | 8 | 4 | 50% | +0.020 % |
| 15h | 41 | 15 | 19 | 7 | 44% | +0.039 % |
| 16h | 27 | 3 | 18 | 6 | 14% | -0.137 % |
| 17h | 19 | 4 | 12 | 3 | 25% | -0.087 % |
| 18h | 18 | 7 | 9 | 2 | 44% | -0.075 % |
| 19h | 17 | 6 | 9 | 2 | 40% | -0.035 % |
| 20h | 1 | 0 | 1 | 0 | 0% | -0.138 % |
| 21h | 1 | 0 | 0 | 1 | n/a | -0.272 % |
| 22h | 2 | 0 | 0 | 2 | n/a | -0.195 % |
| 23h | 1 | 0 | 1 | 0 | 0% | -0.460 % |

### Par source

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| demandes manuelles | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| signaux du bot | 198 | 58 | 101 | 39 | 36% | -0.042 % |

### Par horizon

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 145 | 48 | 62 | 35 | 44% | -0.026 % |
| 24h | 52 | 10 | 37 | 5 | 21% | -0.079 % |
| 3h | 2 | 0 | 2 | 0 | 0% | -0.280 % |

Trades expirés : 40, 62% terminés dans le bon sens, P&L moyen +0.094 %.

## Signaux fantômes (apprentissage)

Setups rejetés pour confiance insuffisante, suivis sans notification. Ils servent uniquement aux statistiques par critère et à l'apprentissage.

### Fantômes par critère

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 2104 | 588 | 1134 | 382 | 34% | -0.033 % |
| corr | 222 | 62 | 127 | 33 | 33% | +0.004 % |
| level | 204 | 59 | 96 | 49 | 38% | -0.046 % |
| macd | 542 | 138 | 300 | 104 | 32% | -0.016 % |
| orb | 138 | 44 | 60 | 34 | 42% | +0.062 % |
| pdhl | 243 | 77 | 118 | 48 | 39% | +0.062 % |
| rsi | 1618 | 469 | 872 | 277 | 35% | -0.025 % |
| trend_15m | 2104 | 588 | 1134 | 382 | 34% | -0.033 % |
| trend_1h | 2078 | 580 | 1122 | 376 | 34% | -0.033 % |
| trend_5m | 1913 | 546 | 1039 | 328 | 34% | -0.030 % |
| volume | 55 | 12 | 37 | 6 | 24% | -0.122 % |
| vwap | 2053 | 576 | 1109 | 368 | 34% | -0.032 % |

### Fantômes par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 136 | 33 | 72 | 31 | 31% | -0.116 % |
| ethereum | 108 | 25 | 67 | 16 | 27% | -0.217 % |
| euro | 85 | 33 | 45 | 7 | 42% | -0.012 % |
| gold | 715 | 218 | 319 | 178 | 41% | -0.015 % |
| nasdaq | 738 | 180 | 459 | 99 | 28% | -0.015 % |
| oil | 171 | 53 | 85 | 33 | 38% | -0.035 % |
| sp500 | 151 | 46 | 87 | 18 | 35% | -0.013 % |

## Derniers trades

| Émis | Actif | Sens | Entrée | Clôture | Résultat | P&L | Durée |
|---|---|---|---:|---:|---|---:|---:|
| 01/12 14:11 | Nasdaq 100 (NQ) | long | 27337.25 | 27257.5 | ❌ SL | -0.30 % | 0 min |
| 30/11 19:31 | Nasdaq 100 (NQ) | long | 27214.75 | 27122.5 | ❌ SL | -0.35 % | 4 min |
| 30/11 19:21 | Nasdaq 100 (NQ) | long | 27172.5 | 27080.25 | ❌ SL | -0.35 % | 107 min |
| 30/11 19:16 | Nasdaq 100 (NQ) | long | 27185.25 | 27093.0 | ❌ SL | -0.35 % | 90 min |
| 30/11 19:11 | Nasdaq 100 (NQ) | long | 27198.75 | 27106.5 | ❌ SL | -0.35 % | 47 min |
| 27/11 17:11 | Nasdaq 100 (NQ) | long | 26542.75 | 26765.0 | ⏱️ expiré | +0.83 % | 1444 min |
| 27/11 17:05 | Nasdaq 100 (NQ) | long | 26570.0 | 26765.0 | ⏱️ expiré | +0.72 % | 1440 min |
| 27/11 17:01 | Nasdaq 100 (NQ) | long | 26538.5 | 26765.0 | ⏱️ expiré | +0.84 % | 1440 min |
| 27/11 16:56 | Nasdaq 100 (NQ) | long | 26611.0 | 26765.0 | ⏱️ expiré | +0.57 % | 1445 min |
| 24/11 16:56 | Nasdaq 100 (NQ) | short | 26135.75 | 26288.5 | ❌ SL | -0.59 % | 73 min |
| 19/11 18:11 | Nasdaq 100 (NQ) | short | 26921.0 | 27011.0 | ❌ SL | -0.34 % | 12 min |
| 16/11 16:25 | Nasdaq 100 (NQ) | short | 27435.0 | 27603.0 | ❌ SL | -0.62 % | 57 min |
| 16/11 16:21 | Nasdaq 100 (NQ) | short | 27428.25 | 27598.5 | ❌ SL | -0.63 % | 61 min |
| 16/11 16:16 | Nasdaq 100 (NQ) | short | 27402.25 | 27593.0 | ❌ SL | -0.71 % | 40 min |
| 16/11 16:11 | Nasdaq 100 (NQ) | short | 27473.0 | 27203.75 | ⏱️ expiré | +0.97 % | 1444 min |
| 13/11 17:46 | Nasdaq 100 (NQ) | short | 27821.25 | 27911.0 | ❌ SL | -0.33 % | 19 min |
| 13/11 17:41 | Nasdaq 100 (NQ) | short | 27850.0 | 27940.5 | ❌ SL | -0.34 % | 26 min |
| 13/11 17:35 | Nasdaq 100 (NQ) | short | 27824.75 | 27923.75 | ❌ SL | -0.37 % | 31 min |
| 13/11 17:20 | Nasdaq 100 (NQ) | short | 27811.75 | 27922.75 | ❌ SL | -0.41 % | 46 min |
| 12/11 18:35 | Nasdaq 100 (NQ) | long | 28477.5 | 28398.75 | ❌ SL | -0.29 % | 75 min |
| 12/11 18:25 | Nasdaq 100 (NQ) | long | 28481.75 | 28402.5 | ❌ SL | -0.29 % | 85 min |
| 12/11 18:21 | Nasdaq 100 (NQ) | long | 28496.75 | 28418.5 | ❌ SL | -0.28 % | 88 min |
| 12/11 18:16 | Nasdaq 100 (NQ) | long | 28503.25 | 28425.0 | ❌ SL | -0.28 % | 92 min |
| 11/11 17:46 | Nasdaq 100 (NQ) | long | 28540.75 | 28306.25 | ❌ SL | -0.83 % | 373 min |
| 11/11 17:40 | Nasdaq 100 (NQ) | long | 28543.25 | 28439.75 | ❌ SL | -0.37 % | 315 min |
| 11/11 17:35 | Nasdaq 100 (NQ) | long | 28553.25 | 28448.0 | ❌ SL | -0.38 % | 259 min |
| 11/11 17:31 | Nasdaq 100 (NQ) | long | 28526.0 | 28306.25 | ❌ SL | -0.78 % | 388 min |
| 09/11 17:31 | Nasdaq 100 (NQ) | long | 27891.75 | 27729.5 | ❌ SL | -0.59 % | 1258 min |
| 09/11 17:25 | Nasdaq 100 (NQ) | long | 27900.5 | 27725.5 | ❌ SL | -0.64 % | 1264 min |
| 09/11 17:20 | Nasdaq 100 (NQ) | long | 27915.0 | 27740.0 | ❌ SL | -0.64 % | 1269 min |

## Apprentissage

| Critère | Poids actuel |
|---|---:|
| trend_5m | 1.0 |
| trend_15m | 1.0 |
| trend_1h | 1.0 |
| adx | 1.0 |
| vwap | 0.75 |
| rsi | 1.0 |
| macd | 1.0 |
| level | 1.0 |
| volume | 0.75 |
| orb | 1.0 |
| pdhl | 1.019 |
| corr | 0.5 |

Tranches horaires évitées (UTC) : [9, 10, 12, 19]

Corrections par actif :

- bitcoin : {'macd': 0.5, 'pdhl': 0.691}
- ethereum : {'trend_5m': 0.807, 'trend_15m': 0.807, 'trend_1h': 0.807, 'adx': 0.807, 'vwap': 0.679, 'rsi': 0.66, 'macd': 0.827, 'level': 0.5, 'pdhl': 0.509}
- nasdaq : {'macd': 1.02, 'pdhl': 1.368}

| Variante testée en fantôme | Trades | Gain net moyen | Statut |
|---|---:|---:|---|
| indices le matin européen | 167 | -0.49 R | en test |
| horizon ~3 h | 355 | -0.20 R | en test |
| confiance moyenne | 92 | -0.09 R | en test |
| entrées dans l'heure avant l'ouverture américaine | 32 | +0.33 R | en test |
| reprise juste après un stop | 33 | -0.06 R | en test |
| nouvel actif : S&P 500 (ES) | 77 | +0.01 R | en test |
| nouvel actif : Bitcoin (BTC/USD) | 114 | -0.44 R | en test |
| nouvel actif : Ethereum (ETH/USD) | 102 | -0.44 R | en test |
| horizon ~3 h sur Or (XAU/USD) | 81 | +0.04 R | en test |
| nouvel actif : Pétrole WTI (CL) | 171 | -0.09 R | en test |
| nouvel actif : Euro / dollar (6E) | 85 | -0.18 R | en test |

Notes :

- trades réels : +0,02 R ± 0,18 R par trade avant frais sur 199 trades (0 R = hasard)
- pdhl : +0,15 R ± 0,14 R sur 352 trades éq. → poids ×1,02
- tranche 09h UTC : -0,20 R sur 171 trades éq. → évitée
- tranche 10h UTC : -0,28 R sur 110 trades éq. → évitée
- tranche 12h UTC : -0,41 R sur 73 trades éq. → évitée
- tranche 19h UTC : -0,28 R sur 95 trades éq. → évitée
- bitcoin, macd : -0,47 R contre -0,03 R en global sur 67 trades éq. → poids ×0,50 sur cet actif
- bitcoin, pdhl : -0,27 R contre +0,15 R en global sur 48 trades éq. → poids ×0,68 sur cet actif
- ethereum, tendance (trend_5m, trend_15m, trend_1h, adx) : -0,22 R contre +0,01 R en global sur 196 trades éq. → poids ×0,81 sur cet actif
- ethereum, vwap : -0,22 R contre +0,01 R en global sur 116 trades éq. → poids ×0,91 sur cet actif
- ethereum, rsi : -0,28 R contre +0,03 R en global sur 143 trades éq. → poids ×0,66 sur cet actif
- ethereum, macd : -0,32 R contre -0,03 R en global sur 77 trades éq. → poids ×0,83 sur cet actif
- ethereum, level : -0,58 R contre -0,00 R en global sur 34 trades éq. → poids ×0,50 sur cet actif
- ethereum, pdhl : -0,52 R contre +0,15 R en global sur 40 trades éq. → poids ×0,50 sur cet actif
- nasdaq, macd : +0,19 R contre -0,03 R en global sur 217 trades éq. → poids ×1,02 sur cet actif
- nasdaq, pdhl : +0,61 R contre +0,15 R en global sur 98 trades éq. → poids ×1,34 sur cet actif
- variante « indices le matin européen » en test : 167 trades, -0,49 R net, pas meilleure que les signaux réels
- variante « horizon ~3 h » en test : 355 trades, -0,20 R net, pas meilleure que les signaux réels
- variante « confiance moyenne » en test : 92 trades, -0,09 R net, encore 8 trades avant décision
- variante « entrées dans l'heure avant l'ouverture américaine » en test : 32 trades, +0,33 R net, encore 68 trades avant décision

## Backtests (données historiques 5 min)

| Actif | Période | Signaux | TP | SL | Expirés | Taux de réussite | Hasard attendu | Avantage | P&L net | Espérance nette / trade |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nasdaq 100 (NQ) | 09/07/2026 → 30/11/2026 | 84 | 19 | 59 | 6 | 24% | 25% | -1% | +1.54 % | +0.018 % |
| S&P 500 (ES) | 09/07/2026 → 30/11/2026 | 161 | 58 | 81 | 22 | 42% | 41% | +0% | +1.28 % | +0.008 % |
| Bitcoin (BTC/USD) | 20/07/2026 → 30/11/2026 | 121 | 36 | 65 | 20 | 36% | 41% | -5% | -8.22 % | -0.068 % |
| Ethereum (ETH/USD) | 20/07/2026 → 30/11/2026 | 121 | 31 | 65 | 25 | 32% | 41% | -8% | -14.50 % | -0.120 % |
| Or (XAU/USD) | 09/07/2026 → 30/11/2026 | 196 | 61 | 88 | 47 | 41% | 42% | -1% | -2.80 % | -0.014 % |
| Pétrole WTI (CL) | 14/07/2026 → 30/11/2026 | 244 | 63 | 132 | 49 | 32% | 41% | -9% | -15.93 % | -0.065 % |
| Euro / dollar (6E) | 14/07/2026 → 30/11/2026 | 71 | 18 | 44 | 9 | 29% | 40% | -11% | -1.60 % | -0.022 % |

---

⚠️ Signaux générés automatiquement à partir de données publiques gratuites et d'une analyse algorithmique. Ceci n'est PAS un conseil financier. Aucune stratégie ne garantit un gain. Validez d'abord en paper trading (compte simulé) avant tout passage en argent réel. Vous seul décidez et exécutez vos trades.
