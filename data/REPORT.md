# Trading-Bot — rapport

_Mis à jour le 22/12/2026 à 18:46 (Europe/Paris)._

## Vue d'ensemble

- Trades clôturés : **220**
- Taux de réussite cumulé (TP / (TP+SL)) : **35%** — hasard attendu 36%, avantage **-1%**
- P&L théorique cumulé, net des coûts estimés (somme des % par trade, sans levier) : **-6.30 %** (brut -1.74 %)
- Signaux ouverts : **4**
- Signaux fantômes (suivis en silence pour l'apprentissage) : **2672** clôturés, 10 ouverts, taux de réussite 36% (hasard attendu 37%)

## Signaux ouverts

| Heure | Actif | Sens | Entrée | TP | SL | Confiance | Source | Expire |
|---|---|---|---:|---:|---:|---|---|---|
| 22/12 18:26 | Nasdaq 100 (NQ) | short | 27643.75 | 27414.25 | 27720.25 | fort | signaux du bot | 18:26 |
| 22/12 18:31 | Nasdaq 100 (NQ) | short | 27607.25 | 27383.5 | 27682.0 | fort | signaux du bot | 18:31 |
| 22/12 18:36 | Nasdaq 100 (NQ) | short | 27606.25 | 27417.25 | 27669.25 | fort | signaux du bot | 18:36 |
| 22/12 18:41 | Nasdaq 100 (NQ) | short | 27599.75 | 27425.5 | 27658.0 | fort | signaux du bot | 18:41 |

## Statistiques

### Par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 24 | 6 | 9 | 9 | 40% | -0.050 % |
| ethereum | 11 | 2 | 6 | 3 | 25% | -0.163 % |
| gold | 39 | 13 | 17 | 9 | 43% | -0.034 % |
| nasdaq | 117 | 33 | 71 | 13 | 32% | -0.012 % |
| sp500 | 29 | 8 | 13 | 8 | 38% | -0.018 % |

### Par sens

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| long | 122 | 28 | 65 | 29 | 30% | -0.023 % |
| short | 98 | 34 | 51 | 13 | 40% | -0.035 % |

### Par confiance

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| fort | 216 | 61 | 114 | 41 | 35% | -0.028 % |
| manuel | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| moyen | 3 | 1 | 2 | 0 | 33% | -0.052 % |

### Par critère technique

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 219 | 62 | 116 | 41 | 35% | -0.028 % |
| corr | 25 | 6 | 13 | 6 | 32% | -0.020 % |
| level | 20 | 4 | 12 | 4 | 25% | -0.059 % |
| macd | 63 | 14 | 35 | 14 | 29% | -0.041 % |
| orb | 39 | 9 | 21 | 9 | 30% | +0.046 % |
| pdhl | 29 | 9 | 12 | 8 | 43% | +0.127 % |
| rsi | 186 | 55 | 95 | 36 | 37% | -0.032 % |
| trend_15m | 219 | 62 | 116 | 41 | 35% | -0.028 % |
| trend_1h | 219 | 62 | 116 | 41 | 35% | -0.028 % |
| trend_5m | 201 | 58 | 105 | 38 | 36% | -0.021 % |
| volume | 6 | 2 | 3 | 1 | 40% | -0.114 % |
| vwap | 217 | 62 | 114 | 41 | 35% | -0.025 % |

### Par contexte d'actualité

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| actualité calme | 77 | 22 | 34 | 21 | 39% | +0.008 % |
| actualité chargée | 143 | 40 | 82 | 21 | 33% | -0.049 % |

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
| 13h | 12 | 0 | 10 | 2 | 0% | -0.159 % |
| 14h | 20 | 8 | 8 | 4 | 50% | +0.020 % |
| 15h | 47 | 19 | 19 | 9 | 50% | +0.191 % |
| 16h | 34 | 3 | 25 | 6 | 11% | -0.187 % |
| 17h | 22 | 4 | 15 | 3 | 21% | -0.119 % |
| 18h | 21 | 7 | 12 | 2 | 37% | -0.118 % |
| 19h | 17 | 6 | 9 | 2 | 40% | -0.035 % |
| 20h | 1 | 0 | 1 | 0 | 0% | -0.138 % |
| 21h | 1 | 0 | 0 | 1 | n/a | -0.272 % |
| 22h | 2 | 0 | 0 | 2 | n/a | -0.195 % |
| 23h | 1 | 0 | 1 | 0 | 0% | -0.460 % |

### Par source

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| demandes manuelles | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| signaux du bot | 219 | 62 | 116 | 41 | 35% | -0.028 % |

### Par horizon

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 145 | 48 | 62 | 35 | 44% | -0.026 % |
| 24h | 73 | 14 | 52 | 7 | 21% | -0.026 % |
| 3h | 2 | 0 | 2 | 0 | 0% | -0.280 % |

Trades expirés : 42, 64% terminés dans le bon sens, P&L moyen +0.148 %.

## Signaux fantômes (apprentissage)

Setups rejetés pour confiance insuffisante, suivis sans notification. Ils servent uniquement aux statistiques par critère et à l'apprentissage.

### Fantômes par critère

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 2672 | 787 | 1414 | 471 | 36% | -0.023 % |
| corr | 316 | 98 | 168 | 50 | 37% | -0.005 % |
| level | 277 | 78 | 133 | 66 | 37% | -0.047 % |
| macd | 705 | 196 | 381 | 128 | 34% | +0.007 % |
| orb | 171 | 59 | 70 | 42 | 46% | +0.146 % |
| pdhl | 316 | 106 | 150 | 60 | 41% | +0.062 % |
| rsi | 2081 | 622 | 1114 | 345 | 36% | -0.027 % |
| trend_15m | 2672 | 787 | 1414 | 471 | 36% | -0.023 % |
| trend_1h | 2646 | 779 | 1402 | 465 | 36% | -0.023 % |
| trend_5m | 2433 | 732 | 1298 | 403 | 36% | -0.019 % |
| volume | 93 | 31 | 55 | 7 | 36% | -0.019 % |
| vwap | 2613 | 774 | 1382 | 457 | 36% | -0.020 % |

### Fantômes par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 241 | 76 | 119 | 46 | 39% | -0.079 % |
| ethereum | 222 | 65 | 124 | 33 | 34% | -0.158 % |
| euro | 112 | 44 | 59 | 9 | 43% | -0.011 % |
| gold | 844 | 261 | 367 | 216 | 42% | -0.010 % |
| nasdaq | 867 | 220 | 538 | 109 | 29% | +0.012 % |
| oil | 222 | 72 | 111 | 39 | 39% | -0.031 % |
| sp500 | 164 | 49 | 96 | 19 | 34% | -0.017 % |

## Derniers trades

| Émis | Actif | Sens | Entrée | Clôture | Résultat | P&L | Durée |
|---|---|---|---:|---:|---|---:|---:|
| 22/12 14:06 | Nasdaq 100 (NQ) | short | 27784.0 | 27845.0 | ❌ SL | -0.23 % | 59 min |
| 22/12 14:02 | Nasdaq 100 (NQ) | short | 27787.25 | 27848.5 | ❌ SL | -0.23 % | 63 min |
| 18/12 18:41 | Nasdaq 100 (NQ) | long | 28058.0 | 27977.0 | ❌ SL | -0.30 % | 9 min |
| 18/12 18:26 | Nasdaq 100 (NQ) | long | 28049.25 | 27960.0 | ❌ SL | -0.33 % | 28 min |
| 18/12 16:46 | Nasdaq 100 (NQ) | long | 27780.75 | 28118.25 | ⏱️ expiré | +1.20 % | 1440 min |
| 18/12 16:36 | Nasdaq 100 (NQ) | long | 27773.0 | 28118.25 | ⏱️ expiré | +1.23 % | 1445 min |
| 18/12 16:11 | Nasdaq 100 (NQ) | long | 27637.5 | 27930.0 | ✅ TP | +1.05 % | 57 min |
| 18/12 16:06 | Nasdaq 100 (NQ) | long | 27643.25 | 27916.5 | ✅ TP | +0.98 % | 55 min |
| 17/12 19:46 | Nasdaq 100 (NQ) | long | 27609.0 | 27498.5 | ❌ SL | -0.41 % | 253 min |
| 17/12 19:31 | Nasdaq 100 (NQ) | long | 27585.5 | 27458.75 | ❌ SL | -0.47 % | 287 min |
| 17/12 16:36 | Nasdaq 100 (NQ) | long | 27368.25 | 27759.75 | ✅ TP | +1.42 % | 1395 min |
| 17/12 16:31 | Nasdaq 100 (NQ) | long | 27338.5 | 27750.25 | ✅ TP | +1.50 % | 1399 min |
| 15/12 19:06 | Nasdaq 100 (NQ) | short | 26239.75 | 26302.25 | ❌ SL | -0.25 % | 5 min |
| 03/12 18:01 | Nasdaq 100 (NQ) | long | 27727.0 | 27636.5 | ❌ SL | -0.34 % | 77 min |
| 03/12 17:56 | Nasdaq 100 (NQ) | long | 27729.5 | 27639.5 | ❌ SL | -0.33 % | 82 min |
| 03/12 17:51 | Nasdaq 100 (NQ) | long | 27725.5 | 27635.5 | ❌ SL | -0.33 % | 87 min |
| 03/12 17:21 | Nasdaq 100 (NQ) | long | 27728.75 | 27639.0 | ❌ SL | -0.33 % | 117 min |
| 01/12 17:26 | Nasdaq 100 (NQ) | long | 27463.0 | 27355.75 | ❌ SL | -0.40 % | 627 min |
| 01/12 17:21 | Nasdaq 100 (NQ) | long | 27470.5 | 27359.5 | ❌ SL | -0.41 % | 630 min |
| 01/12 17:16 | Nasdaq 100 (NQ) | long | 27477.0 | 27366.0 | ❌ SL | -0.41 % | 635 min |
| 01/12 17:06 | Nasdaq 100 (NQ) | long | 27483.5 | 27372.5 | ❌ SL | -0.41 % | 644 min |
| 01/12 14:11 | Nasdaq 100 (NQ) | long | 27337.25 | 27257.5 | ❌ SL | -0.30 % | 0 min |
| 30/11 19:31 | Nasdaq 100 (NQ) | long | 27214.75 | 27122.5 | ❌ SL | -0.35 % | 4 min |
| 30/11 19:21 | Nasdaq 100 (NQ) | long | 27172.5 | 27080.25 | ❌ SL | -0.35 % | 107 min |
| 30/11 19:16 | Nasdaq 100 (NQ) | long | 27185.25 | 27093.0 | ❌ SL | -0.35 % | 90 min |
| 30/11 19:11 | Nasdaq 100 (NQ) | long | 27198.75 | 27106.5 | ❌ SL | -0.35 % | 47 min |
| 27/11 17:11 | Nasdaq 100 (NQ) | long | 26542.75 | 26765.0 | ⏱️ expiré | +0.83 % | 1444 min |
| 27/11 17:05 | Nasdaq 100 (NQ) | long | 26570.0 | 26765.0 | ⏱️ expiré | +0.72 % | 1440 min |
| 27/11 17:01 | Nasdaq 100 (NQ) | long | 26538.5 | 26765.0 | ⏱️ expiré | +0.84 % | 1440 min |
| 27/11 16:56 | Nasdaq 100 (NQ) | long | 26611.0 | 26765.0 | ⏱️ expiré | +0.57 % | 1445 min |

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
| orb | 1.404 |
| pdhl | 1.259 |
| corr | 0.5 |

Tranches horaires évitées (UTC) : [9, 10, 12, 18, 19]

Corrections par actif :

- bitcoin : {'macd': 0.763, 'pdhl': 0.982}
- ethereum : {'trend_5m': 0.981, 'trend_15m': 0.981, 'trend_1h': 0.981, 'adx': 0.981, 'macd': 0.988, 'level': 0.972, 'pdhl': 0.629}
- nasdaq : {'macd': 1.09, 'pdhl': 1.5}
- sp500 : {'trend_5m': 0.937, 'trend_15m': 0.937, 'trend_1h': 0.937, 'adx': 0.937, 'vwap': 0.702, 'rsi': 0.954, 'pdhl': 0.943}

| Variante testée en fantôme | Trades | Gain net moyen | Statut |
|---|---:|---:|---|
| indices le matin européen | 217 | -0.25 R | en test |
| horizon ~3 h | 428 | -0.09 R | en test |
| confiance moyenne | 109 | -0.06 R | en test |
| entrées dans l'heure avant l'ouverture américaine | 37 | +0.21 R | en test |
| reprise juste après un stop | 33 | -0.06 R | en test |
| nouvel actif : S&P 500 (ES) | 90 | -0.06 R | en test |
| nouvel actif : Bitcoin (BTC/USD) | 219 | -0.23 R | en test |
| nouvel actif : Ethereum (ETH/USD) | 216 | -0.26 R | en test |
| horizon ~3 h sur Or (XAU/USD) | 102 | +0.02 R | en test |
| nouvel actif : Pétrole WTI (CL) | 222 | -0.08 R | en test |
| nouvel actif : Euro / dollar (6E) | 112 | -0.17 R | en test |

Notes :

- trades réels : +0,03 R ± 0,18 R par trade avant frais sur 220 trades (0 R = hasard)
- orb : +0,35 R ± 0,19 R sur 237 trades éq. → poids ×1,40
- pdhl : +0,23 R ± 0,13 R sur 441 trades éq. → poids ×1,26
- tranche 09h UTC : -0,20 R sur 186 trades éq. → évitée
- tranche 10h UTC : -0,24 R sur 129 trades éq. → évitée
- tranche 12h UTC : -0,36 R sur 82 trades éq. → évitée
- tranche 18h UTC : -0,17 R sur 342 trades éq. → évitée
- tranche 19h UTC : -0,29 R sur 100 trades éq. → évitée
- bitcoin, macd : -0,28 R contre +0,02 R en global sur 106 trades éq. → poids ×0,76 sur cet actif
- bitcoin, pdhl : -0,12 R contre +0,23 R en global sur 63 trades éq. → poids ×0,78 sur cet actif
- ethereum, tendance (trend_5m, trend_15m, trend_1h, adx) : -0,09 R contre +0,04 R en global sur 350 trades éq. → poids ×0,98 sur cet actif
- ethereum, macd : -0,19 R contre +0,02 R en global sur 104 trades éq. → poids ×0,99 sur cet actif
- ethereum, level : -0,28 R contre -0,01 R en global sur 59 trades éq. → poids ×0,97 sur cet actif
- ethereum, pdhl : -0,27 R contre +0,23 R en global sur 66 trades éq. → poids ×0,50 sur cet actif
- nasdaq, macd : +0,25 R contre +0,02 R en global sur 274 trades éq. → poids ×1,09 sur cet actif
- nasdaq, pdhl : +0,84 R contre +0,23 R en global sur 123 trades éq. → poids ×1,50 sur cet actif
- sp500, tendance (trend_5m, trend_15m, trend_1h, adx) : -0,12 R contre +0,04 R en global sur 303 trades éq. → poids ×0,94 sur cet actif
- sp500, vwap : -0,11 R contre +0,04 R en global sur 298 trades éq. → poids ×0,94 sur cet actif
- sp500, rsi : -0,13 R contre +0,03 R en global sur 251 trades éq. → poids ×0,95 sur cet actif
- sp500, pdhl : -0,20 R contre +0,23 R en global sur 39 trades éq. → poids ×0,75 sur cet actif

## Backtests (données historiques 5 min)

| Actif | Période | Signaux | TP | SL | Expirés | Taux de réussite | Hasard attendu | Avantage | P&L net | Espérance nette / trade |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nasdaq 100 (NQ) | 09/07/2026 → 18/12/2026 | 95 | 21 | 67 | 7 | 24% | 25% | -1% | +1.35 % | +0.014 % |
| S&P 500 (ES) | 09/07/2026 → 18/12/2026 | 186 | 61 | 102 | 23 | 37% | 42% | -4% | -3.08 % | -0.017 % |
| Bitcoin (BTC/USD) | 20/07/2026 → 20/12/2026 | 176 | 55 | 93 | 28 | 37% | 41% | -4% | -8.71 % | -0.050 % |
| Ethereum (ETH/USD) | 20/07/2026 → 20/12/2026 | 179 | 55 | 89 | 35 | 38% | 41% | -3% | -13.12 % | -0.073 % |
| Or (XAU/USD) | 09/07/2026 → 18/12/2026 | 219 | 65 | 100 | 54 | 39% | 42% | -2% | -3.75 % | -0.017 % |
| Pétrole WTI (CL) | 14/07/2026 → 18/12/2026 | 279 | 75 | 150 | 54 | 33% | 41% | -8% | -16.76 % | -0.060 % |
| Euro / dollar (6E) | 14/07/2026 → 18/12/2026 | 97 | 36 | 52 | 9 | 41% | 40% | +1% | -1.01 % | -0.010 % |

---

⚠️ Signaux générés automatiquement à partir de données publiques gratuites et d'une analyse algorithmique. Ceci n'est PAS un conseil financier. Aucune stratégie ne garantit un gain. Validez d'abord en paper trading (compte simulé) avant tout passage en argent réel. Vous seul décidez et exécutez vos trades.
