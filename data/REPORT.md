# Trading-Bot — rapport

_Mis à jour le 17/12/2026 à 20:26 (Europe/Paris)._

## Vue d'ensemble

- Trades clôturés : **208**
- Taux de réussite cumulé (TP / (TP+SL)) : **35%** — hasard attendu 37%, avantage **-2%**
- P&L théorique cumulé, net des coûts estimés (somme des % par trade, sans levier) : **-11.72 %** (brut -7.28 %)
- Signaux ouverts : **4**
- Signaux fantômes (suivis en silence pour l'apprentissage) : **2519** clôturés, 12 ouverts, taux de réussite 35% (hasard attendu 37%)

## Signaux ouverts

| Heure | Actif | Sens | Entrée | TP | SL | Confiance | Source | Expire |
|---|---|---|---:|---:|---:|---|---|---|
| 17/12 16:31 | Nasdaq 100 (NQ) | long | 27338.5 | 27750.25 | 27201.25 | fort | signaux du bot | 16:31 |
| 17/12 16:36 | Nasdaq 100 (NQ) | long | 27368.25 | 27759.75 | 27237.75 | fort | signaux du bot | 16:36 |
| 17/12 19:31 | Nasdaq 100 (NQ) | long | 27585.5 | 27965.75 | 27458.75 | fort | signaux du bot | 19:31 |
| 17/12 19:46 | Nasdaq 100 (NQ) | long | 27609.0 | 27941.0 | 27498.5 | fort | signaux du bot | 19:46 |

## Statistiques

### Par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 24 | 6 | 9 | 9 | 40% | -0.050 % |
| ethereum | 11 | 2 | 6 | 3 | 25% | -0.163 % |
| gold | 39 | 13 | 17 | 9 | 43% | -0.034 % |
| nasdaq | 105 | 29 | 65 | 11 | 31% | -0.065 % |
| sp500 | 29 | 8 | 13 | 8 | 38% | -0.018 % |

### Par sens

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| long | 112 | 24 | 61 | 27 | 28% | -0.078 % |
| short | 96 | 34 | 49 | 13 | 41% | -0.031 % |

### Par confiance

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| fort | 204 | 57 | 108 | 39 | 35% | -0.056 % |
| manuel | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| moyen | 3 | 1 | 2 | 0 | 33% | -0.052 % |

### Par critère technique

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 207 | 58 | 110 | 39 | 35% | -0.056 % |
| corr | 24 | 5 | 13 | 6 | 28% | -0.061 % |
| level | 20 | 4 | 12 | 4 | 25% | -0.059 % |
| macd | 60 | 14 | 33 | 13 | 30% | -0.056 % |
| orb | 35 | 7 | 21 | 7 | 25% | -0.102 % |
| pdhl | 27 | 9 | 12 | 6 | 43% | +0.046 % |
| rsi | 179 | 53 | 91 | 35 | 37% | -0.043 % |
| trend_15m | 207 | 58 | 110 | 39 | 35% | -0.056 % |
| trend_1h | 207 | 58 | 110 | 39 | 35% | -0.056 % |
| trend_5m | 189 | 54 | 99 | 36 | 35% | -0.051 % |
| volume | 6 | 2 | 3 | 1 | 40% | -0.114 % |
| vwap | 205 | 58 | 108 | 39 | 35% | -0.053 % |

### Par contexte d'actualité

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| actualité calme | 76 | 22 | 33 | 21 | 40% | +0.014 % |
| actualité chargée | 132 | 36 | 77 | 19 | 32% | -0.097 % |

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
| 16h | 34 | 3 | 25 | 6 | 11% | -0.187 % |
| 17h | 20 | 4 | 13 | 3 | 24% | -0.100 % |
| 18h | 19 | 7 | 10 | 2 | 41% | -0.084 % |
| 19h | 17 | 6 | 9 | 2 | 40% | -0.035 % |
| 20h | 1 | 0 | 1 | 0 | 0% | -0.138 % |
| 21h | 1 | 0 | 0 | 1 | n/a | -0.272 % |
| 22h | 2 | 0 | 0 | 2 | n/a | -0.195 % |
| 23h | 1 | 0 | 1 | 0 | 0% | -0.460 % |

### Par source

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| demandes manuelles | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| signaux du bot | 207 | 58 | 110 | 39 | 35% | -0.056 % |

### Par horizon

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 145 | 48 | 62 | 35 | 44% | -0.026 % |
| 24h | 61 | 10 | 46 | 5 | 18% | -0.120 % |
| 3h | 2 | 0 | 2 | 0 | 0% | -0.280 % |

Trades expirés : 40, 62% terminés dans le bon sens, P&L moyen +0.094 %.

## Signaux fantômes (apprentissage)

Setups rejetés pour confiance insuffisante, suivis sans notification. Ils servent uniquement aux statistiques par critère et à l'apprentissage.

### Fantômes par critère

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 2519 | 716 | 1352 | 451 | 35% | -0.040 % |
| corr | 275 | 78 | 153 | 44 | 34% | -0.024 % |
| level | 259 | 72 | 124 | 63 | 37% | -0.046 % |
| macd | 655 | 170 | 365 | 120 | 32% | -0.031 % |
| orb | 155 | 50 | 69 | 36 | 42% | +0.043 % |
| pdhl | 285 | 88 | 143 | 54 | 38% | +0.028 % |
| rsi | 1977 | 578 | 1062 | 337 | 35% | -0.033 % |
| trend_15m | 2519 | 716 | 1352 | 451 | 35% | -0.040 % |
| trend_1h | 2493 | 708 | 1340 | 445 | 35% | -0.040 % |
| trend_5m | 2290 | 663 | 1241 | 386 | 35% | -0.037 % |
| volume | 82 | 25 | 50 | 7 | 33% | -0.047 % |
| vwap | 2460 | 703 | 1320 | 437 | 35% | -0.037 % |

### Fantômes par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 231 | 74 | 112 | 45 | 40% | -0.073 % |
| ethereum | 184 | 49 | 108 | 27 | 31% | -0.202 % |
| euro | 108 | 42 | 58 | 8 | 42% | -0.011 % |
| gold | 816 | 251 | 353 | 212 | 42% | -0.010 % |
| nasdaq | 810 | 186 | 522 | 102 | 26% | -0.034 % |
| oil | 210 | 66 | 106 | 38 | 38% | -0.037 % |
| sp500 | 160 | 48 | 93 | 19 | 34% | -0.016 % |

## Derniers trades

| Émis | Actif | Sens | Entrée | Clôture | Résultat | P&L | Durée |
|---|---|---|---:|---:|---|---:|---:|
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
| pdhl | 1.0 |
| corr | 0.5 |

Tranches horaires évitées (UTC) : [9, 10, 12, 19]

Corrections par actif :

- bitcoin : {'macd': 0.988, 'level': 1.314}
- ethereum : {'trend_5m': 0.916, 'trend_15m': 0.916, 'trend_1h': 0.916, 'adx': 0.916, 'rsi': 0.867, 'macd': 0.948, 'level': 0.579, 'pdhl': 0.571}
- nasdaq : {'pdhl': 1.235}
- sp500 : {'pdhl': 0.961}

| Variante testée en fantôme | Trades | Gain net moyen | Statut |
|---|---:|---:|---|
| indices le matin européen | 186 | -0.50 R | en test |
| horizon ~3 h | 403 | -0.24 R | en test |
| confiance moyenne | 103 | -0.08 R | en test |
| entrées dans l'heure avant l'ouverture américaine | 34 | +0.25 R | en test |
| reprise juste après un stop | 33 | -0.06 R | en test |
| nouvel actif : S&P 500 (ES) | 86 | -0.04 R | en test |
| nouvel actif : Bitcoin (BTC/USD) | 209 | -0.21 R | en test |
| nouvel actif : Ethereum (ETH/USD) | 178 | -0.34 R | en test |
| horizon ~3 h sur Or (XAU/USD) | 96 | +0.01 R | en test |
| nouvel actif : Pétrole WTI (CL) | 210 | -0.10 R | en test |
| nouvel actif : Euro / dollar (6E) | 108 | -0.18 R | en test |

Notes :

- trades réels : -0,02 R ± 0,17 R par trade avant frais sur 208 trades (0 R = hasard)
- tranche 09h UTC : -0,20 R sur 179 trades éq. → évitée
- tranche 10h UTC : -0,25 R sur 120 trades éq. → évitée
- tranche 12h UTC : -0,36 R sur 79 trades éq. → évitée
- tranche 19h UTC : -0,29 R sur 98 trades éq. → évitée
- bitcoin, macd : -0,26 R contre -0,04 R en global sur 102 trades éq. → poids ×0,99 sur cet actif
- bitcoin, level : +0,45 R contre -0,01 R en global sur 40 trades éq. → poids ×1,31 sur cet actif
- ethereum, tendance (trend_5m, trend_15m, trend_1h, adx) : -0,16 R contre -0,00 R en global sur 293 trades éq. → poids ×0,92 sur cet actif
- ethereum, rsi : -0,18 R contre +0,02 R en global sur 234 trades éq. → poids ×0,87 sur cet actif
- ethereum, macd : -0,27 R contre -0,04 R en global sur 96 trades éq. → poids ×0,95 sur cet actif
- ethereum, level : -0,45 R contre -0,01 R en global sur 48 trades éq. → poids ×0,58 sur cet actif
- ethereum, pdhl : -0,34 R contre +0,11 R en global sur 56 trades éq. → poids ×0,57 sur cet actif
- nasdaq, pdhl : +0,52 R contre +0,11 R en global sur 104 trades éq. → poids ×1,23 sur cet actif
- sp500, pdhl : -0,24 R contre +0,11 R en global sur 38 trades éq. → poids ×0,96 sur cet actif
- variante « indices le matin européen » en test : 186 trades, -0,50 R net, pas meilleure que les signaux réels
- variante « horizon ~3 h » en test : 403 trades, -0,24 R net, pas meilleure que les signaux réels
- variante « confiance moyenne » en test : 103 trades, -0,08 R net, pas meilleure que les signaux réels
- variante « entrées dans l'heure avant l'ouverture américaine » en test : 34 trades, +0,25 R net, encore 66 trades avant décision
- variante « reprise juste après un stop » en test : 33 trades, -0,06 R net, encore 67 trades avant décision
- variante « nouvel actif : S&P 500 (ES) » en test : 86 trades, -0,04 R net, encore 14 trades avant décision

## Backtests (données historiques 5 min)

| Actif | Période | Signaux | TP | SL | Expirés | Taux de réussite | Hasard attendu | Avantage | P&L net | Espérance nette / trade |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nasdaq 100 (NQ) | 09/07/2026 → 14/12/2026 | 91 | 20 | 65 | 6 | 24% | 25% | -1% | -0.29 % | -0.003 % |
| S&P 500 (ES) | 09/07/2026 → 14/12/2026 | 176 | 57 | 97 | 22 | 37% | 42% | -5% | -3.25 % | -0.018 % |
| Bitcoin (BTC/USD) | 20/07/2026 → 14/12/2026 | 159 | 51 | 82 | 26 | 38% | 41% | -2% | -5.84 % | -0.037 % |
| Ethereum (ETH/USD) | 20/07/2026 → 14/12/2026 | 152 | 43 | 81 | 28 | 35% | 41% | -6% | -15.69 % | -0.103 % |
| Or (XAU/USD) | 09/07/2026 → 14/12/2026 | 210 | 64 | 94 | 52 | 41% | 42% | -1% | -2.74 % | -0.013 % |
| Pétrole WTI (CL) | 14/07/2026 → 14/12/2026 | 267 | 70 | 144 | 53 | 33% | 41% | -9% | -16.46 % | -0.062 % |
| Euro / dollar (6E) | 14/07/2026 → 14/12/2026 | 80 | 28 | 45 | 7 | 38% | 40% | -2% | -1.09 % | -0.014 % |

---

⚠️ Signaux générés automatiquement à partir de données publiques gratuites et d'une analyse algorithmique. Ceci n'est PAS un conseil financier. Aucune stratégie ne garantit un gain. Validez d'abord en paper trading (compte simulé) avant tout passage en argent réel. Vous seul décidez et exécutez vos trades.
