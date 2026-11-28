# Trading-Bot — rapport

_Mis à jour le 28/11/2026 à 17:01 (Europe/Paris)._

## Vue d'ensemble

- Trades clôturés : **192**
- Taux de réussite cumulé (TP / (TP+SL)) : **38%** — hasard attendu 38%, avantage **-0%**
- P&L théorique cumulé, net des coûts estimés (somme des % par trade, sans levier) : **-8.34 %** (brut -4.06 %)
- Signaux ouverts : **2**
- Signaux fantômes (suivis en silence pour l'apprentissage) : **2035** clôturés, 21 ouverts, taux de réussite 34% (hasard attendu 36%)

## Signaux ouverts

| Heure | Actif | Sens | Entrée | TP | SL | Confiance | Source | Expire |
|---|---|---|---:|---:|---:|---|---|---|
| 27/11 17:05 | Nasdaq 100 (NQ) | long | 26570.0 | 27017.75 | 26420.75 | fort | signaux du bot | 17:05 |
| 27/11 17:11 | Nasdaq 100 (NQ) | long | 26542.75 | 27040.0 | 26377.0 | fort | signaux du bot | 17:11 |

## Statistiques

### Par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 24 | 6 | 9 | 9 | 40% | -0.050 % |
| ethereum | 11 | 2 | 6 | 3 | 25% | -0.163 % |
| gold | 39 | 13 | 17 | 9 | 43% | -0.034 % |
| nasdaq | 89 | 29 | 51 | 9 | 36% | -0.039 % |
| sp500 | 29 | 8 | 13 | 8 | 38% | -0.018 % |

### Par sens

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| long | 97 | 24 | 48 | 25 | 33% | -0.058 % |
| short | 95 | 34 | 48 | 13 | 41% | -0.029 % |

### Par confiance

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| fort | 188 | 57 | 94 | 37 | 38% | -0.043 % |
| manuel | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| moyen | 3 | 1 | 2 | 0 | 33% | -0.052 % |

### Par critère technique

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 191 | 58 | 96 | 37 | 38% | -0.043 % |
| corr | 23 | 5 | 12 | 6 | 29% | -0.050 % |
| level | 20 | 4 | 12 | 4 | 25% | -0.059 % |
| macd | 56 | 14 | 29 | 13 | 33% | -0.033 % |
| orb | 31 | 7 | 17 | 7 | 29% | -0.062 % |
| pdhl | 26 | 9 | 12 | 5 | 43% | +0.016 % |
| rsi | 164 | 53 | 78 | 33 | 40% | -0.028 % |
| trend_15m | 191 | 58 | 96 | 37 | 38% | -0.043 % |
| trend_1h | 191 | 58 | 96 | 37 | 38% | -0.043 % |
| trend_5m | 173 | 54 | 85 | 34 | 39% | -0.036 % |
| volume | 6 | 2 | 3 | 1 | 40% | -0.114 % |
| vwap | 189 | 58 | 94 | 37 | 38% | -0.040 % |

### Par contexte d'actualité

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| actualité calme | 73 | 22 | 32 | 19 | 41% | -0.002 % |
| actualité chargée | 119 | 36 | 64 | 19 | 36% | -0.069 % |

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
| 13h | 9 | 0 | 7 | 2 | 0% | -0.128 % |
| 14h | 20 | 8 | 8 | 4 | 50% | +0.020 % |
| 15h | 41 | 15 | 19 | 7 | 44% | +0.039 % |
| 16h | 25 | 3 | 18 | 4 | 14% | -0.210 % |
| 17h | 19 | 4 | 12 | 3 | 25% | -0.087 % |
| 18h | 14 | 7 | 5 | 2 | 58% | +0.003 % |
| 19h | 17 | 6 | 9 | 2 | 40% | -0.035 % |
| 20h | 1 | 0 | 1 | 0 | 0% | -0.138 % |
| 21h | 1 | 0 | 0 | 1 | n/a | -0.272 % |
| 22h | 2 | 0 | 0 | 2 | n/a | -0.195 % |
| 23h | 1 | 0 | 1 | 0 | 0% | -0.460 % |

### Par source

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| demandes manuelles | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| signaux du bot | 191 | 58 | 96 | 37 | 38% | -0.043 % |

### Par horizon

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 145 | 48 | 62 | 35 | 44% | -0.026 % |
| 24h | 45 | 10 | 32 | 3 | 24% | -0.087 % |
| 3h | 2 | 0 | 2 | 0 | 0% | -0.280 % |

Trades expirés : 38, 61% terminés dans le bon sens, P&L moyen +0.059 %.

## Signaux fantômes (apprentissage)

Setups rejetés pour confiance insuffisante, suivis sans notification. Ils servent uniquement aux statistiques par critère et à l'apprentissage.

### Fantômes par critère

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 2035 | 580 | 1107 | 348 | 34% | -0.039 % |
| corr | 216 | 61 | 126 | 29 | 33% | -0.001 % |
| level | 188 | 58 | 89 | 41 | 39% | -0.041 % |
| macd | 517 | 137 | 291 | 89 | 32% | -0.032 % |
| orb | 129 | 43 | 57 | 29 | 43% | +0.054 % |
| pdhl | 218 | 76 | 111 | 31 | 41% | +0.033 % |
| rsi | 1566 | 464 | 850 | 252 | 35% | -0.029 % |
| trend_15m | 2035 | 580 | 1107 | 348 | 34% | -0.039 % |
| trend_1h | 2009 | 572 | 1095 | 342 | 34% | -0.038 % |
| trend_5m | 1849 | 539 | 1016 | 294 | 35% | -0.036 % |
| volume | 55 | 12 | 37 | 6 | 24% | -0.122 % |
| vwap | 1989 | 568 | 1086 | 335 | 34% | -0.038 % |

### Fantômes par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 134 | 33 | 70 | 31 | 32% | -0.111 % |
| ethereum | 108 | 25 | 67 | 16 | 27% | -0.217 % |
| euro | 82 | 31 | 44 | 7 | 41% | -0.013 % |
| gold | 690 | 215 | 308 | 167 | 41% | -0.013 % |
| nasdaq | 708 | 180 | 452 | 76 | 28% | -0.032 % |
| oil | 165 | 50 | 82 | 33 | 38% | -0.038 % |
| sp500 | 148 | 46 | 84 | 18 | 35% | -0.011 % |

## Derniers trades

| Émis | Actif | Sens | Entrée | Clôture | Résultat | P&L | Durée |
|---|---|---|---:|---:|---|---:|---:|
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
| 09/11 17:15 | Nasdaq 100 (NQ) | long | 27923.25 | 27744.5 | ❌ SL | -0.65 % | 1274 min |
| 03/11 18:26 | Nasdaq 100 (NQ) | long | 28369.75 | 28306.0 | ❌ SL | -0.23 % | 128 min |
| 03/11 18:16 | Nasdaq 100 (NQ) | long | 28365.5 | 28297.0 | ❌ SL | -0.25 % | 138 min |
| 02/11 16:20 | Nasdaq 100 (NQ) | short | 28704.0 | 28794.25 | ❌ SL | -0.32 % | 0 min |
| 02/11 16:15 | Nasdaq 100 (NQ) | short | 28699.0 | 28789.5 | ❌ SL | -0.33 % | 1 min |
| 27/10 16:20 | Nasdaq 100 (NQ) | long | 29717.0 | 29927.5 | ✅ TP | +0.70 % | 744 min |
| 27/10 16:15 | Nasdaq 100 (NQ) | long | 29732.5 | 29953.0 | ✅ TP | +0.73 % | 765 min |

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

- bitcoin : {'macd': 0.5, 'pdhl': 0.728}
- ethereum : {'trend_5m': 0.828, 'trend_15m': 0.828, 'trend_1h': 0.828, 'adx': 0.828, 'vwap': 0.685, 'rsi': 0.679, 'macd': 0.932, 'level': 0.5, 'pdhl': 0.5}
- nasdaq : {'pdhl': 1.223}

| Variante testée en fantôme | Trades | Gain net moyen | Statut |
|---|---:|---:|---|
| indices le matin européen | 166 | -0.49 R | en test |
| horizon ~3 h | 326 | -0.26 R | en test |
| confiance moyenne | 91 | -0.11 R | en test |
| entrées dans l'heure avant l'ouverture américaine | 31 | +0.30 R | en test |
| reprise juste après un stop | 33 | -0.06 R | en test |
| nouvel actif : S&P 500 (ES) | 74 | +0.06 R | en test |
| nouvel actif : Bitcoin (BTC/USD) | 112 | -0.43 R | en test |
| nouvel actif : Ethereum (ETH/USD) | 102 | -0.44 R | en test |
| horizon ~3 h sur Or (XAU/USD) | 79 | +0.06 R | en test |
| nouvel actif : Pétrole WTI (CL) | 165 | -0.10 R | en test |
| nouvel actif : Euro / dollar (6E) | 82 | -0.21 R | en test |

Notes :

- trades réels : +0,03 R ± 0,18 R par trade avant frais sur 192 trades (0 R = hasard)
- tranche 09h UTC : -0,21 R sur 167 trades éq. → évitée
- tranche 10h UTC : -0,27 R sur 110 trades éq. → évitée
- tranche 12h UTC : -0,42 R sur 71 trades éq. → évitée
- tranche 19h UTC : -0,28 R sur 94 trades éq. → évitée
- bitcoin, macd : -0,47 R contre -0,03 R en global sur 65 trades éq. → poids ×0,50 sur cet actif
- bitcoin, pdhl : -0,27 R contre +0,13 R en global sur 45 trades éq. → poids ×0,73 sur cet actif
- ethereum, tendance (trend_5m, trend_15m, trend_1h, adx) : -0,21 R contre +0,01 R en global sur 187 trades éq. → poids ×0,83 sur cet actif
- ethereum, vwap : -0,22 R contre +0,01 R en global sur 116 trades éq. → poids ×0,91 sur cet actif
- ethereum, rsi : -0,27 R contre +0,03 R en global sur 136 trades éq. → poids ×0,68 sur cet actif
- ethereum, macd : -0,29 R contre -0,03 R en global sur 72 trades éq. → poids ×0,93 sur cet actif
- ethereum, level : -0,59 R contre +0,02 R en global sur 31 trades éq. → poids ×0,50 sur cet actif
- ethereum, pdhl : -0,54 R contre +0,13 R en global sur 35 trades éq. → poids ×0,50 sur cet actif
- nasdaq, pdhl : +0,62 R contre +0,13 R en global sur 79 trades éq. → poids ×1,22 sur cet actif
- variante « indices le matin européen » en test : 166 trades, -0,49 R net, pas meilleure que les signaux réels
- variante « horizon ~3 h » en test : 326 trades, -0,26 R net, pas meilleure que les signaux réels
- variante « confiance moyenne » en test : 91 trades, -0,11 R net, encore 9 trades avant décision
- variante « entrées dans l'heure avant l'ouverture américaine » en test : 31 trades, +0,30 R net, encore 69 trades avant décision
- variante « reprise juste après un stop » en test : 33 trades, -0,06 R net, encore 67 trades avant décision
- variante « nouvel actif : S&P 500 (ES) » en test : 74 trades, +0,06 R net, encore 26 trades avant décision

## Backtests (données historiques 5 min)

| Actif | Période | Signaux | TP | SL | Expirés | Taux de réussite | Hasard attendu | Avantage | P&L net | Espérance nette / trade |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nasdaq 100 (NQ) | 09/07/2026 → 23/11/2026 | 79 | 19 | 55 | 5 | 26% | 25% | +1% | +3.84 % | +0.049 % |
| S&P 500 (ES) | 09/07/2026 → 23/11/2026 | 157 | 57 | 78 | 22 | 42% | 42% | +1% | +1.39 % | +0.009 % |
| Bitcoin (BTC/USD) | 20/07/2026 → 23/11/2026 | 115 | 34 | 61 | 20 | 36% | 41% | -5% | -7.48 % | -0.065 % |
| Ethereum (ETH/USD) | 20/07/2026 → 23/11/2026 | 109 | 29 | 57 | 23 | 34% | 40% | -7% | -11.66 % | -0.107 % |
| Or (XAU/USD) | 09/07/2026 → 23/11/2026 | 185 | 56 | 85 | 44 | 40% | 42% | -2% | -4.10 % | -0.022 % |
| Pétrole WTI (CL) | 14/07/2026 → 23/11/2026 | 238 | 62 | 129 | 47 | 32% | 41% | -9% | -14.99 % | -0.063 % |
| Euro / dollar (6E) | 14/07/2026 → 23/11/2026 | 60 | 15 | 38 | 7 | 28% | 40% | -12% | -1.46 % | -0.024 % |

---

⚠️ Signaux générés automatiquement à partir de données publiques gratuites et d'une analyse algorithmique. Ceci n'est PAS un conseil financier. Aucune stratégie ne garantit un gain. Validez d'abord en paper trading (compte simulé) avant tout passage en argent réel. Vous seul décidez et exécutez vos trades.
