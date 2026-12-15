# Trading-Bot — rapport

_Mis à jour le 15/12/2026 à 19:06 (Europe/Paris)._

## Vue d'ensemble

- Trades clôturés : **207**
- Taux de réussite cumulé (TP / (TP+SL)) : **35%** — hasard attendu 37%, avantage **-2%**
- P&L théorique cumulé, net des coûts estimés (somme des % par trade, sans levier) : **-11.47 %** (brut -7.04 %)
- Signaux ouverts : **1**
- Signaux fantômes (suivis en silence pour l'apprentissage) : **2441** clôturés, 0 ouverts, taux de réussite 34% (hasard attendu 37%)

## Signaux ouverts

| Heure | Actif | Sens | Entrée | TP | SL | Confiance | Source | Expire |
|---|---|---|---:|---:|---:|---|---|---|
| 15/12 19:06 | Nasdaq 100 (NQ) | short | 26239.75 | 26056.5 | 26301.0 | fort | signaux du bot | 19:06 |

## Statistiques

### Par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 24 | 6 | 9 | 9 | 40% | -0.050 % |
| ethereum | 11 | 2 | 6 | 3 | 25% | -0.163 % |
| gold | 39 | 13 | 17 | 9 | 43% | -0.034 % |
| nasdaq | 104 | 29 | 64 | 11 | 31% | -0.064 % |
| sp500 | 29 | 8 | 13 | 8 | 38% | -0.018 % |

### Par sens

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| long | 112 | 24 | 61 | 27 | 28% | -0.078 % |
| short | 95 | 34 | 48 | 13 | 41% | -0.029 % |

### Par confiance

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| fort | 203 | 57 | 107 | 39 | 35% | -0.055 % |
| manuel | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| moyen | 3 | 1 | 2 | 0 | 33% | -0.052 % |

### Par critère technique

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 206 | 58 | 109 | 39 | 35% | -0.055 % |
| corr | 24 | 5 | 13 | 6 | 28% | -0.061 % |
| level | 20 | 4 | 12 | 4 | 25% | -0.059 % |
| macd | 60 | 14 | 33 | 13 | 30% | -0.056 % |
| orb | 35 | 7 | 21 | 7 | 25% | -0.102 % |
| pdhl | 27 | 9 | 12 | 6 | 43% | +0.046 % |
| rsi | 178 | 53 | 90 | 35 | 37% | -0.041 % |
| trend_15m | 206 | 58 | 109 | 39 | 35% | -0.055 % |
| trend_1h | 206 | 58 | 109 | 39 | 35% | -0.055 % |
| trend_5m | 188 | 54 | 98 | 36 | 36% | -0.050 % |
| volume | 6 | 2 | 3 | 1 | 40% | -0.114 % |
| vwap | 204 | 58 | 107 | 39 | 35% | -0.052 % |

### Par contexte d'actualité

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| actualité calme | 76 | 22 | 33 | 21 | 40% | +0.014 % |
| actualité chargée | 131 | 36 | 76 | 19 | 32% | -0.096 % |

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
| signaux du bot | 206 | 58 | 109 | 39 | 35% | -0.055 % |

### Par horizon

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 145 | 48 | 62 | 35 | 44% | -0.026 % |
| 24h | 60 | 10 | 45 | 5 | 18% | -0.118 % |
| 3h | 2 | 0 | 2 | 0 | 0% | -0.280 % |

Trades expirés : 40, 62% terminés dans le bon sens, P&L moyen +0.094 %.

## Signaux fantômes (apprentissage)

Setups rejetés pour confiance insuffisante, suivis sans notification. Ils servent uniquement aux statistiques par critère et à l'apprentissage.

### Fantômes par critère

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 2441 | 675 | 1320 | 446 | 34% | -0.046 % |
| corr | 263 | 71 | 148 | 44 | 32% | -0.031 % |
| level | 255 | 69 | 123 | 63 | 36% | -0.053 % |
| macd | 635 | 161 | 355 | 119 | 31% | -0.033 % |
| orb | 152 | 47 | 69 | 36 | 41% | +0.038 % |
| pdhl | 283 | 86 | 143 | 54 | 38% | +0.025 % |
| rsi | 1913 | 546 | 1035 | 332 | 35% | -0.039 % |
| trend_15m | 2441 | 675 | 1320 | 446 | 34% | -0.046 % |
| trend_1h | 2415 | 667 | 1308 | 440 | 34% | -0.046 % |
| trend_5m | 2217 | 625 | 1211 | 381 | 34% | -0.043 % |
| volume | 73 | 16 | 50 | 7 | 24% | -0.163 % |
| vwap | 2384 | 662 | 1290 | 432 | 34% | -0.043 % |

### Fantômes par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 213 | 64 | 105 | 44 | 38% | -0.084 % |
| ethereum | 171 | 42 | 103 | 26 | 29% | -0.227 % |
| euro | 98 | 38 | 52 | 8 | 42% | -0.011 % |
| gold | 799 | 243 | 346 | 210 | 41% | -0.011 % |
| nasdaq | 801 | 180 | 519 | 102 | 26% | -0.043 % |
| oil | 201 | 61 | 103 | 37 | 37% | -0.042 % |
| sp500 | 158 | 47 | 92 | 19 | 34% | -0.017 % |

## Derniers trades

| Émis | Actif | Sens | Entrée | Clôture | Résultat | P&L | Durée |
|---|---|---|---:|---:|---|---:|---:|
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
| 12/11 18:21 | Nasdaq 100 (NQ) | long | 28496.75 | 28418.5 | ❌ SL | -0.28 % | 88 min |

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

- bitcoin : {'macd': 0.986, 'level': 1.183}
- ethereum : {'trend_5m': 0.862, 'trend_15m': 0.862, 'trend_1h': 0.862, 'adx': 0.862, 'vwap': 0.698, 'rsi': 0.803, 'macd': 0.886, 'level': 0.5, 'pdhl': 0.588}
- nasdaq : {'pdhl': 1.252}
- sp500 : {'pdhl': 0.978}

| Variante testée en fantôme | Trades | Gain net moyen | Statut |
|---|---:|---:|---|
| indices le matin européen | 181 | -0.53 R | en test |
| horizon ~3 h | 399 | -0.28 R | en test |
| confiance moyenne | 100 | -0.09 R | en test |
| entrées dans l'heure avant l'ouverture américaine | 34 | +0.25 R | en test |
| reprise juste après un stop | 33 | -0.06 R | en test |
| nouvel actif : S&P 500 (ES) | 84 | -0.04 R | en test |
| nouvel actif : Bitcoin (BTC/USD) | 191 | -0.25 R | en test |
| nouvel actif : Ethereum (ETH/USD) | 165 | -0.39 R | en test |
| horizon ~3 h sur Or (XAU/USD) | 91 | -0.01 R | en test |
| nouvel actif : Pétrole WTI (CL) | 201 | -0.12 R | en test |
| nouvel actif : Euro / dollar (6E) | 98 | -0.18 R | en test |

Notes :

- trades réels : -0,02 R ± 0,17 R par trade avant frais sur 207 trades (0 R = hasard)
- tranche 09h UTC : -0,20 R sur 179 trades éq. → évitée
- tranche 10h UTC : -0,25 R sur 120 trades éq. → évitée
- tranche 12h UTC : -0,36 R sur 79 trades éq. → évitée
- tranche 19h UTC : -0,29 R sur 98 trades éq. → évitée
- bitcoin, macd : -0,27 R contre -0,05 R en global sur 100 trades éq. → poids ×0,99 sur cet actif
- bitcoin, level : +0,39 R contre -0,02 R en global sur 38 trades éq. → poids ×1,18 sur cet actif
- ethereum, tendance (trend_5m, trend_15m, trend_1h, adx) : -0,19 R contre -0,01 R en global sur 280 trades éq. → poids ×0,86 sur cet actif
- ethereum, vwap : -0,20 R contre -0,01 R en global sur 176 trades éq. → poids ×0,93 sur cet actif
- ethereum, rsi : -0,21 R contre +0,01 R en global sur 224 trades éq. → poids ×0,80 sur cet actif
- ethereum, macd : -0,30 R contre -0,05 R en global sur 93 trades éq. → poids ×0,89 sur cet actif
- ethereum, level : -0,49 R contre -0,02 R en global sur 46 trades éq. → poids ×0,50 sur cet actif
- ethereum, pdhl : -0,34 R contre +0,11 R en global sur 56 trades éq. → poids ×0,59 sur cet actif
- nasdaq, pdhl : +0,52 R contre +0,11 R en global sur 104 trades éq. → poids ×1,25 sur cet actif
- sp500, pdhl : -0,24 R contre +0,11 R en global sur 38 trades éq. → poids ×0,98 sur cet actif
- variante « indices le matin européen » en test : 181 trades, -0,53 R net, pas meilleure que les signaux réels
- variante « horizon ~3 h » en test : 399 trades, -0,28 R net, pas meilleure que les signaux réels
- variante « confiance moyenne » en test : 100 trades, -0,09 R net, pas meilleure que les signaux réels
- variante « entrées dans l'heure avant l'ouverture américaine » en test : 34 trades, +0,25 R net, encore 66 trades avant décision
- variante « reprise juste après un stop » en test : 33 trades, -0,06 R net, encore 67 trades avant décision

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
