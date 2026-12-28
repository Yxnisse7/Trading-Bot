# Trading-Bot — rapport

_Mis à jour le 29/12/2026 à 00:06 (Europe/Paris)._

## Vue d'ensemble

- Trades clôturés : **228**
- Taux de réussite cumulé (TP / (TP+SL)) : **33%** — hasard attendu 36%, avantage **-2%**
- P&L théorique cumulé, net des coûts estimés (somme des % par trade, sans levier) : **-8.41 %** (brut -3.77 %)
- Signaux ouverts : **0**
- Signaux fantômes (suivis en silence pour l'apprentissage) : **2760** clôturés, 0 ouverts, taux de réussite 35% (hasard attendu 37%)

## Statistiques

### Par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 24 | 6 | 9 | 9 | 40% | -0.050 % |
| ethereum | 11 | 2 | 6 | 3 | 25% | -0.163 % |
| gold | 39 | 13 | 17 | 9 | 43% | -0.034 % |
| nasdaq | 125 | 33 | 79 | 13 | 29% | -0.028 % |
| sp500 | 29 | 8 | 13 | 8 | 38% | -0.018 % |

### Par sens

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| long | 126 | 28 | 69 | 29 | 29% | -0.031 % |
| short | 102 | 34 | 55 | 13 | 38% | -0.044 % |

### Par confiance

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| fort | 224 | 61 | 122 | 41 | 33% | -0.036 % |
| manuel | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| moyen | 3 | 1 | 2 | 0 | 33% | -0.052 % |

### Par critère technique

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 227 | 62 | 124 | 41 | 33% | -0.036 % |
| corr | 25 | 6 | 13 | 6 | 32% | -0.020 % |
| level | 23 | 4 | 15 | 4 | 21% | -0.084 % |
| macd | 65 | 14 | 37 | 14 | 27% | -0.047 % |
| orb | 39 | 9 | 21 | 9 | 30% | +0.046 % |
| pdhl | 29 | 9 | 12 | 8 | 43% | +0.127 % |
| rsi | 194 | 55 | 103 | 36 | 35% | -0.041 % |
| trend_15m | 227 | 62 | 124 | 41 | 33% | -0.036 % |
| trend_1h | 227 | 62 | 124 | 41 | 33% | -0.036 % |
| trend_5m | 209 | 58 | 113 | 38 | 34% | -0.030 % |
| volume | 6 | 2 | 3 | 1 | 40% | -0.114 % |
| vwap | 225 | 62 | 122 | 41 | 34% | -0.034 % |

### Par contexte d'actualité

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| actualité calme | 85 | 22 | 42 | 21 | 34% | -0.017 % |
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
| 15h | 49 | 19 | 21 | 9 | 48% | +0.171 % |
| 16h | 36 | 3 | 27 | 6 | 10% | -0.191 % |
| 17h | 26 | 4 | 19 | 3 | 17% | -0.140 % |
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
| signaux du bot | 227 | 62 | 124 | 41 | 33% | -0.036 % |

### Par horizon

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 145 | 48 | 62 | 35 | 44% | -0.026 % |
| 24h | 81 | 14 | 60 | 7 | 19% | -0.050 % |
| 3h | 2 | 0 | 2 | 0 | 0% | -0.280 % |

Trades expirés : 42, 64% terminés dans le bon sens, P&L moyen +0.148 %.

## Signaux fantômes (apprentissage)

Setups rejetés pour confiance insuffisante, suivis sans notification. Ils servent uniquement aux statistiques par critère et à l'apprentissage.

### Fantômes par critère

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 2760 | 803 | 1468 | 489 | 35% | -0.027 % |
| corr | 330 | 101 | 173 | 56 | 37% | -0.005 % |
| level | 289 | 80 | 138 | 71 | 37% | -0.049 % |
| macd | 729 | 201 | 398 | 130 | 34% | +0.002 % |
| orb | 179 | 59 | 77 | 43 | 43% | +0.128 % |
| pdhl | 330 | 107 | 160 | 63 | 40% | +0.050 % |
| rsi | 2144 | 634 | 1152 | 358 | 35% | -0.030 % |
| trend_15m | 2760 | 803 | 1468 | 489 | 35% | -0.027 % |
| trend_1h | 2734 | 795 | 1456 | 483 | 35% | -0.027 % |
| trend_5m | 2514 | 747 | 1350 | 417 | 36% | -0.023 % |
| volume | 104 | 36 | 61 | 7 | 37% | -0.021 % |
| vwap | 2700 | 789 | 1436 | 475 | 35% | -0.024 % |

### Fantômes par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 273 | 87 | 133 | 53 | 40% | -0.075 % |
| ethereum | 239 | 69 | 130 | 40 | 35% | -0.148 % |
| euro | 112 | 44 | 59 | 9 | 43% | -0.011 % |
| gold | 850 | 261 | 372 | 217 | 41% | -0.011 % |
| nasdaq | 890 | 220 | 561 | 109 | 28% | +0.003 % |
| oil | 229 | 73 | 115 | 41 | 39% | -0.035 % |
| sp500 | 167 | 49 | 98 | 20 | 33% | -0.018 % |

## Derniers trades

| Émis | Actif | Sens | Entrée | Clôture | Résultat | P&L | Durée |
|---|---|---|---:|---:|---|---:|---:|
| 24/12 17:06 | Nasdaq 100 (NQ) | long | 28349.0 | 28279.0 | ❌ SL | -0.26 % | 91 min |
| 24/12 17:02 | Nasdaq 100 (NQ) | long | 28355.0 | 28285.0 | ❌ SL | -0.26 % | 95 min |
| 24/12 16:56 | Nasdaq 100 (NQ) | long | 28355.75 | 28278.5 | ❌ SL | -0.28 % | 101 min |
| 24/12 16:51 | Nasdaq 100 (NQ) | long | 28350.25 | 28273.0 | ❌ SL | -0.28 % | 108 min |
| 22/12 18:41 | Nasdaq 100 (NQ) | short | 27599.75 | 27658.0 | ❌ SL | -0.22 % | 3 min |
| 22/12 18:36 | Nasdaq 100 (NQ) | short | 27606.25 | 27669.25 | ❌ SL | -0.24 % | 23 min |
| 22/12 18:31 | Nasdaq 100 (NQ) | short | 27607.25 | 27682.0 | ❌ SL | -0.28 % | 32 min |
| 22/12 18:26 | Nasdaq 100 (NQ) | short | 27643.75 | 27720.25 | ❌ SL | -0.29 % | 62 min |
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
| orb | 1.324 |
| pdhl | 1.201 |
| corr | 0.5 |

Tranches horaires évitées (UTC) : [10, 12, 17, 18, 19]

Corrections par actif :

- bitcoin : {'macd': 0.782, 'pdhl': 0.905}
- ethereum : {'pdhl': 0.601}
- nasdaq : {'pdhl': 1.5}
- sp500 : {'trend_5m': 0.924, 'trend_15m': 0.924, 'trend_1h': 0.924, 'adx': 0.924, 'vwap': 0.697, 'rsi': 0.944, 'pdhl': 0.866}

| Variante testée en fantôme | Trades | Gain net moyen | Statut |
|---|---:|---:|---|
| indices le matin européen | 220 | -0.26 R | en test |
| horizon ~3 h | 448 | -0.13 R | en test |
| confiance moyenne | 109 | -0.06 R | en test |
| entrées dans l'heure avant l'ouverture américaine | 37 | +0.21 R | en test |
| reprise juste après un stop | 33 | -0.06 R | en test |
| nouvel actif : S&P 500 (ES) | 93 | -0.07 R | en test |
| nouvel actif : Bitcoin (BTC/USD) | 251 | -0.21 R | en test |
| nouvel actif : Ethereum (ETH/USD) | 233 | -0.25 R | en test |
| horizon ~3 h sur Or (XAU/USD) | 104 | +0.00 R | en test |
| nouvel actif : Pétrole WTI (CL) | 229 | -0.10 R | en test |
| nouvel actif : Euro / dollar (6E) | 112 | -0.17 R | en test |

Notes :

- trades réels : -0,01 R ± 0,17 R par trade avant frais sur 228 trades (0 R = hasard)
- orb : +0,32 R ± 0,19 R sur 244 trades éq. → poids ×1,32
- pdhl : +0,21 R ± 0,13 R sur 468 trades éq. → poids ×1,20
- tranche 10h UTC : -0,24 R sur 131 trades éq. → évitée
- tranche 12h UTC : -0,35 R sur 84 trades éq. → évitée
- tranche 17h UTC : -0,17 R sur 375 trades éq. → évitée
- tranche 18h UTC : -0,17 R sur 343 trades éq. → évitée
- tranche 19h UTC : -0,27 R sur 103 trades éq. → évitée
- bitcoin, macd : -0,27 R contre +0,01 R en global sur 117 trades éq. → poids ×0,78 sur cet actif
- bitcoin, pdhl : -0,13 R contre +0,21 R en global sur 81 trades éq. → poids ×0,75 sur cet actif
- ethereum, pdhl : -0,24 R contre +0,21 R en global sur 71 trades éq. → poids ×0,50 sur cet actif
- nasdaq, pdhl : +0,82 R contre +0,21 R en global sur 125 trades éq. → poids ×1,50 sur cet actif
- sp500, tendance (trend_5m, trend_15m, trend_1h, adx) : -0,14 R contre +0,02 R en global sur 306 trades éq. → poids ×0,92 sur cet actif
- sp500, vwap : -0,13 R contre +0,03 R en global sur 301 trades éq. → poids ×0,93 sur cet actif
- sp500, rsi : -0,14 R contre +0,02 R en global sur 253 trades éq. → poids ×0,94 sur cet actif
- sp500, pdhl : -0,24 R contre +0,21 R en global sur 40 trades éq. → poids ×0,72 sur cet actif
- variante « indices le matin européen » en test : 220 trades, -0,26 R net, pas meilleure que les signaux réels
- variante « horizon ~3 h » en test : 448 trades, -0,13 R net, pas meilleure que les signaux réels
- variante « confiance moyenne » en test : 109 trades, -0,06 R net, pas meilleure que les signaux réels
- variante « entrées dans l'heure avant l'ouverture américaine » en test : 37 trades, +0,21 R net, encore 63 trades avant décision

## Backtests (données historiques 5 min)

| Actif | Période | Signaux | TP | SL | Expirés | Taux de réussite | Hasard attendu | Avantage | P&L net | Espérance nette / trade |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nasdaq 100 (NQ) | 09/07/2026 → 27/12/2026 | 100 | 22 | 70 | 8 | 24% | 25% | -1% | +2.45 % | +0.025 % |
| S&P 500 (ES) | 09/07/2026 → 27/12/2026 | 186 | 57 | 105 | 24 | 35% | 42% | -6% | -4.70 % | -0.025 % |
| Bitcoin (BTC/USD) | 20/07/2026 → 27/12/2026 | 198 | 65 | 98 | 35 | 40% | 41% | -1% | -7.99 % | -0.040 % |
| Ethereum (ETH/USD) | 20/07/2026 → 27/12/2026 | 196 | 61 | 91 | 44 | 40% | 41% | -1% | -9.03 % | -0.046 % |
| Or (XAU/USD) | 09/07/2026 → 27/12/2026 | 223 | 68 | 98 | 57 | 41% | 42% | -1% | -2.48 % | -0.011 % |
| Pétrole WTI (CL) | 14/07/2026 → 27/12/2026 | 286 | 77 | 154 | 55 | 33% | 41% | -8% | -17.05 % | -0.060 % |
| Euro / dollar (6E) | 14/07/2026 → 27/12/2026 | 97 | 36 | 51 | 10 | 41% | 40% | +1% | -1.00 % | -0.010 % |

---

⚠️ Signaux générés automatiquement à partir de données publiques gratuites et d'une analyse algorithmique. Ceci n'est PAS un conseil financier. Aucune stratégie ne garantit un gain. Validez d'abord en paper trading (compte simulé) avant tout passage en argent réel. Vous seul décidez et exécutez vos trades.
