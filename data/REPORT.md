# Trading-Bot — rapport

_Mis à jour le 03/12/2026 à 18:16 (Europe/Paris)._

## Vue d'ensemble

- Trades clôturés : **203**
- Taux de réussite cumulé (TP / (TP+SL)) : **36%** — hasard attendu 37%, avantage **-2%**
- P&L théorique cumulé, net des coûts estimés (somme des % par trade, sans levier) : **-10.13 %** (brut -5.74 %)
- Signaux ouverts : **4**
- Signaux fantômes (suivis en silence pour l'apprentissage) : **2192** clôturés, 2 ouverts, taux de réussite 34% (hasard attendu 36%)

## Signaux ouverts

| Heure | Actif | Sens | Entrée | TP | SL | Confiance | Source | Expire |
|---|---|---|---:|---:|---:|---|---|---|
| 03/12 17:21 | Nasdaq 100 (NQ) | long | 27728.75 | 27997.5 | 27639.0 | fort | signaux du bot | 17:21 |
| 03/12 17:51 | Nasdaq 100 (NQ) | long | 27725.5 | 27995.5 | 27635.5 | fort | signaux du bot | 17:51 |
| 03/12 17:56 | Nasdaq 100 (NQ) | long | 27729.5 | 27999.5 | 27639.5 | fort | signaux du bot | 17:56 |
| 03/12 18:01 | Nasdaq 100 (NQ) | long | 27727.0 | 27998.0 | 27636.5 | fort | signaux du bot | 18:01 |

## Statistiques

### Par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 24 | 6 | 9 | 9 | 40% | -0.050 % |
| ethereum | 11 | 2 | 6 | 3 | 25% | -0.163 % |
| gold | 39 | 13 | 17 | 9 | 43% | -0.034 % |
| nasdaq | 100 | 29 | 60 | 11 | 33% | -0.053 % |
| sp500 | 29 | 8 | 13 | 8 | 38% | -0.018 % |

### Par sens

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| long | 108 | 24 | 57 | 27 | 30% | -0.068 % |
| short | 95 | 34 | 48 | 13 | 41% | -0.029 % |

### Par confiance

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| fort | 199 | 57 | 103 | 39 | 36% | -0.049 % |
| manuel | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| moyen | 3 | 1 | 2 | 0 | 33% | -0.052 % |

### Par critère technique

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 202 | 58 | 105 | 39 | 36% | -0.049 % |
| corr | 23 | 5 | 12 | 6 | 29% | -0.050 % |
| level | 20 | 4 | 12 | 4 | 25% | -0.059 % |
| macd | 59 | 14 | 32 | 13 | 30% | -0.051 % |
| orb | 35 | 7 | 21 | 7 | 25% | -0.102 % |
| pdhl | 27 | 9 | 12 | 6 | 43% | +0.046 % |
| rsi | 175 | 53 | 87 | 35 | 38% | -0.036 % |
| trend_15m | 202 | 58 | 105 | 39 | 36% | -0.049 % |
| trend_1h | 202 | 58 | 105 | 39 | 36% | -0.049 % |
| trend_5m | 184 | 54 | 94 | 36 | 36% | -0.044 % |
| volume | 6 | 2 | 3 | 1 | 40% | -0.114 % |
| vwap | 200 | 58 | 103 | 39 | 36% | -0.047 % |

### Par contexte d'actualité

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| actualité calme | 76 | 22 | 33 | 21 | 40% | +0.014 % |
| actualité chargée | 127 | 36 | 72 | 19 | 33% | -0.088 % |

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
| 16h | 31 | 3 | 22 | 6 | 12% | -0.173 % |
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
| signaux du bot | 202 | 58 | 105 | 39 | 36% | -0.049 % |

### Par horizon

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 145 | 48 | 62 | 35 | 44% | -0.026 % |
| 24h | 56 | 10 | 41 | 5 | 20% | -0.102 % |
| 3h | 2 | 0 | 2 | 0 | 0% | -0.280 % |

Trades expirés : 40, 62% terminés dans le bon sens, P&L moyen +0.094 %.

## Signaux fantômes (apprentissage)

Setups rejetés pour confiance insuffisante, suivis sans notification. Ils servent uniquement aux statistiques par critère et à l'apprentissage.

### Fantômes par critère

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 2192 | 605 | 1199 | 388 | 34% | -0.039 % |
| corr | 228 | 64 | 130 | 34 | 33% | +0.002 % |
| level | 207 | 59 | 99 | 49 | 37% | -0.051 % |
| macd | 568 | 141 | 321 | 106 | 31% | -0.025 % |
| orb | 147 | 44 | 69 | 34 | 39% | +0.029 % |
| pdhl | 249 | 78 | 123 | 48 | 39% | +0.058 % |
| rsi | 1697 | 483 | 931 | 283 | 34% | -0.033 % |
| trend_15m | 2192 | 605 | 1199 | 388 | 34% | -0.039 % |
| trend_1h | 2166 | 597 | 1187 | 382 | 33% | -0.039 % |
| trend_5m | 1994 | 560 | 1100 | 334 | 34% | -0.036 % |
| volume | 56 | 12 | 38 | 6 | 24% | -0.129 % |
| vwap | 2141 | 593 | 1174 | 374 | 34% | -0.038 % |

### Fantômes par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 138 | 34 | 73 | 31 | 32% | -0.114 % |
| ethereum | 112 | 27 | 69 | 16 | 28% | -0.208 % |
| euro | 86 | 33 | 46 | 7 | 42% | -0.012 % |
| gold | 736 | 229 | 329 | 178 | 41% | -0.014 % |
| nasdaq | 784 | 180 | 502 | 102 | 26% | -0.035 % |
| oil | 181 | 55 | 91 | 35 | 38% | -0.038 % |
| sp500 | 155 | 47 | 89 | 19 | 35% | -0.014 % |

## Derniers trades

| Émis | Actif | Sens | Entrée | Clôture | Résultat | P&L | Durée |
|---|---|---|---:|---:|---|---:|---:|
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
| 12/11 18:16 | Nasdaq 100 (NQ) | long | 28503.25 | 28425.0 | ❌ SL | -0.28 % | 92 min |
| 11/11 17:46 | Nasdaq 100 (NQ) | long | 28540.75 | 28306.25 | ❌ SL | -0.83 % | 373 min |
| 11/11 17:40 | Nasdaq 100 (NQ) | long | 28543.25 | 28439.75 | ❌ SL | -0.37 % | 315 min |
| 11/11 17:35 | Nasdaq 100 (NQ) | long | 28553.25 | 28448.0 | ❌ SL | -0.38 % | 259 min |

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

- bitcoin : {'macd': 0.531, 'pdhl': 0.714}
- ethereum : {'trend_5m': 0.872, 'trend_15m': 0.872, 'trend_1h': 0.872, 'adx': 0.872, 'vwap': 0.735, 'rsi': 0.747, 'macd': 0.883, 'level': 0.5, 'pdhl': 0.5}
- nasdaq : {'pdhl': 1.378}
- sp500 : {'pdhl': 0.989}

| Variante testée en fantôme | Trades | Gain net moyen | Statut |
|---|---:|---:|---|
| indices le matin européen | 175 | -0.52 R | en test |
| horizon ~3 h | 391 | -0.26 R | en test |
| confiance moyenne | 97 | -0.10 R | en test |
| entrées dans l'heure avant l'ouverture américaine | 34 | +0.25 R | en test |
| reprise juste après un stop | 33 | -0.06 R | en test |
| nouvel actif : S&P 500 (ES) | 81 | -0.00 R | en test |
| nouvel actif : Bitcoin (BTC/USD) | 116 | -0.43 R | en test |
| nouvel actif : Ethereum (ETH/USD) | 106 | -0.42 R | en test |
| horizon ~3 h sur Or (XAU/USD) | 86 | +0.03 R | en test |
| nouvel actif : Pétrole WTI (CL) | 181 | -0.10 R | en test |
| nouvel actif : Euro / dollar (6E) | 86 | -0.19 R | en test |

Notes :

- trades réels : +0,00 R ± 0,18 R par trade avant frais sur 203 trades (0 R = hasard)
- tranche 09h UTC : -0,20 R sur 171 trades éq. → évitée
- tranche 10h UTC : -0,28 R sur 110 trades éq. → évitée
- tranche 12h UTC : -0,41 R sur 73 trades éq. → évitée
- tranche 19h UTC : -0,28 R sur 95 trades éq. → évitée
- bitcoin, macd : -0,47 R contre -0,05 R en global sur 67 trades éq. → poids ×0,53 sur cet actif
- bitcoin, pdhl : -0,27 R contre +0,13 R en global sur 48 trades éq. → poids ×0,71 sur cet actif
- ethereum, tendance (trend_5m, trend_15m, trend_1h, adx) : -0,21 R contre -0,01 R en global sur 200 trades éq. → poids ×0,87 sur cet actif
- ethereum, vwap : -0,20 R contre -0,00 R en global sur 120 trades éq. → poids ×0,98 sur cet actif
- ethereum, rsi : -0,26 R contre +0,01 R en global sur 147 trades éq. → poids ×0,75 sur cet actif
- ethereum, macd : -0,32 R contre -0,05 R en global sur 77 trades éq. → poids ×0,88 sur cet actif
- ethereum, level : -0,59 R contre -0,01 R en global sur 35 trades éq. → poids ×0,50 sur cet actif
- ethereum, pdhl : -0,52 R contre +0,13 R en global sur 40 trades éq. → poids ×0,50 sur cet actif
- nasdaq, pdhl : +0,61 R contre +0,13 R en global sur 98 trades éq. → poids ×1,38 sur cet actif
- sp500, pdhl : -0,24 R contre +0,13 R en global sur 33 trades éq. → poids ×0,99 sur cet actif
- variante « indices le matin européen » en test : 175 trades, -0,52 R net, pas meilleure que les signaux réels
- variante « horizon ~3 h » en test : 391 trades, -0,26 R net, pas meilleure que les signaux réels
- variante « confiance moyenne » en test : 97 trades, -0,10 R net, encore 3 trades avant décision
- variante « entrées dans l'heure avant l'ouverture américaine » en test : 34 trades, +0,25 R net, encore 66 trades avant décision
- variante « reprise juste après un stop » en test : 33 trades, -0,06 R net, encore 67 trades avant décision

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
