# Trading-Bot — rapport

_Mis à jour le 30/11/2026 à 19:36 (Europe/Paris)._

## Vue d'ensemble

- Trades clôturés : **194**
- Taux de réussite cumulé (TP / (TP+SL)) : **38%** — hasard attendu 38%, avantage **-0%**
- P&L théorique cumulé, net des coûts estimés (somme des % par trade, sans levier) : **-6.79 %** (brut -2.49 %)
- Signaux ouverts : **4**
- Signaux fantômes (suivis en silence pour l'apprentissage) : **2067** clôturés, 6 ouverts, taux de réussite 34% (hasard attendu 36%)

## Signaux ouverts

| Heure | Actif | Sens | Entrée | TP | SL | Confiance | Source | Expire |
|---|---|---|---:|---:|---:|---|---|---|
| 30/11 19:11 | Nasdaq 100 (NQ) | long | 27198.75 | 27475.5 | 27106.5 | fort | signaux du bot | 19:11 |
| 30/11 19:16 | Nasdaq 100 (NQ) | long | 27185.25 | 27462.0 | 27093.0 | fort | signaux du bot | 19:16 |
| 30/11 19:21 | Nasdaq 100 (NQ) | long | 27172.5 | 27449.25 | 27080.25 | fort | signaux du bot | 19:21 |
| 30/11 19:31 | Nasdaq 100 (NQ) | long | 27214.75 | 27491.5 | 27122.5 | fort | signaux du bot | 19:31 |

## Statistiques

### Par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 24 | 6 | 9 | 9 | 40% | -0.050 % |
| ethereum | 11 | 2 | 6 | 3 | 25% | -0.163 % |
| gold | 39 | 13 | 17 | 9 | 43% | -0.034 % |
| nasdaq | 91 | 29 | 51 | 11 | 36% | -0.021 % |
| sp500 | 29 | 8 | 13 | 8 | 38% | -0.018 % |

### Par sens

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| long | 99 | 24 | 48 | 27 | 33% | -0.041 % |
| short | 95 | 34 | 48 | 13 | 41% | -0.029 % |

### Par confiance

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| fort | 190 | 57 | 94 | 39 | 38% | -0.034 % |
| manuel | 1 | 0 | 0 | 1 | n/a | -0.159 % |
| moyen | 3 | 1 | 2 | 0 | 33% | -0.052 % |

### Par critère technique

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 193 | 58 | 96 | 39 | 38% | -0.034 % |
| corr | 23 | 5 | 12 | 6 | 29% | -0.050 % |
| level | 20 | 4 | 12 | 4 | 25% | -0.059 % |
| macd | 56 | 14 | 29 | 13 | 33% | -0.033 % |
| orb | 31 | 7 | 17 | 7 | 29% | -0.062 % |
| pdhl | 27 | 9 | 12 | 6 | 43% | +0.046 % |
| rsi | 166 | 53 | 78 | 35 | 40% | -0.018 % |
| trend_15m | 193 | 58 | 96 | 39 | 38% | -0.034 % |
| trend_1h | 193 | 58 | 96 | 39 | 38% | -0.034 % |
| trend_5m | 175 | 54 | 85 | 36 | 39% | -0.027 % |
| volume | 6 | 2 | 3 | 1 | 40% | -0.114 % |
| vwap | 191 | 58 | 94 | 39 | 38% | -0.032 % |

### Par contexte d'actualité

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| actualité calme | 75 | 22 | 32 | 21 | 41% | +0.019 % |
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
| 16h | 27 | 3 | 18 | 6 | 14% | -0.137 % |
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
| signaux du bot | 193 | 58 | 96 | 39 | 38% | -0.034 % |

### Par horizon

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| 1h | 145 | 48 | 62 | 35 | 44% | -0.026 % |
| 24h | 47 | 10 | 32 | 5 | 24% | -0.051 % |
| 3h | 2 | 0 | 2 | 0 | 0% | -0.280 % |

Trades expirés : 40, 62% terminés dans le bon sens, P&L moyen +0.094 %.

## Signaux fantômes (apprentissage)

Setups rejetés pour confiance insuffisante, suivis sans notification. Ils servent uniquement aux statistiques par critère et à l'apprentissage.

### Fantômes par critère

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| adx | 2067 | 583 | 1114 | 370 | 34% | -0.033 % |
| corr | 217 | 61 | 126 | 30 | 33% | +0.002 % |
| level | 192 | 58 | 92 | 42 | 39% | -0.048 % |
| macd | 536 | 138 | 296 | 102 | 32% | -0.017 % |
| orb | 135 | 44 | 57 | 34 | 44% | +0.071 % |
| pdhl | 233 | 76 | 111 | 46 | 41% | +0.077 % |
| rsi | 1587 | 466 | 855 | 266 | 35% | -0.024 % |
| trend_15m | 2067 | 583 | 1114 | 370 | 34% | -0.033 % |
| trend_1h | 2041 | 575 | 1102 | 364 | 34% | -0.032 % |
| trend_5m | 1878 | 542 | 1020 | 316 | 35% | -0.029 % |
| volume | 55 | 12 | 37 | 6 | 24% | -0.122 % |
| vwap | 2016 | 571 | 1089 | 356 | 34% | -0.031 % |

### Fantômes par actif

| Segment | Trades | TP | SL | Expirés | Taux de réussite | P&L moyen |
|---|---:|---:|---:|---:|---:|---:|
| bitcoin | 134 | 33 | 70 | 31 | 32% | -0.111 % |
| ethereum | 108 | 25 | 67 | 16 | 27% | -0.217 % |
| euro | 85 | 33 | 45 | 7 | 42% | -0.012 % |
| gold | 696 | 216 | 312 | 168 | 41% | -0.015 % |
| nasdaq | 730 | 180 | 453 | 97 | 28% | -0.013 % |
| oil | 166 | 50 | 83 | 33 | 38% | -0.041 % |
| sp500 | 148 | 46 | 84 | 18 | 35% | -0.011 % |

## Derniers trades

| Émis | Actif | Sens | Entrée | Clôture | Résultat | P&L | Durée |
|---|---|---|---:|---:|---|---:|---:|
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
| 09/11 17:15 | Nasdaq 100 (NQ) | long | 27923.25 | 27744.5 | ❌ SL | -0.65 % | 1274 min |
| 03/11 18:26 | Nasdaq 100 (NQ) | long | 28369.75 | 28306.0 | ❌ SL | -0.23 % | 128 min |
| 03/11 18:16 | Nasdaq 100 (NQ) | long | 28365.5 | 28297.0 | ❌ SL | -0.25 % | 138 min |
| 02/11 16:20 | Nasdaq 100 (NQ) | short | 28704.0 | 28794.25 | ❌ SL | -0.32 % | 0 min |
| 02/11 16:15 | Nasdaq 100 (NQ) | short | 28699.0 | 28789.5 | ❌ SL | -0.33 % | 1 min |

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
| orb | 1.034 |
| pdhl | 1.07 |
| corr | 0.5 |

Tranches horaires évitées (UTC) : [9, 10, 12, 19]

Corrections par actif :

- bitcoin : {'macd': 0.5, 'pdhl': 0.718}
- ethereum : {'trend_5m': 0.796, 'trend_15m': 0.796, 'trend_1h': 0.796, 'adx': 0.796, 'vwap': 0.669, 'rsi': 0.644, 'macd': 0.819, 'level': 0.5, 'pdhl': 0.535}
- nasdaq : {'rsi': 1.026, 'macd': 1.011, 'pdhl': 1.5}

| Variante testée en fantôme | Trades | Gain net moyen | Statut |
|---|---:|---:|---|
| indices le matin européen | 167 | -0.49 R | en test |
| horizon ~3 h | 347 | -0.19 R | en test |
| confiance moyenne | 91 | -0.11 R | en test |
| entrées dans l'heure avant l'ouverture américaine | 32 | +0.33 R | en test |
| reprise juste après un stop | 33 | -0.06 R | en test |
| nouvel actif : S&P 500 (ES) | 74 | +0.06 R | en test |
| nouvel actif : Bitcoin (BTC/USD) | 112 | -0.43 R | en test |
| nouvel actif : Ethereum (ETH/USD) | 102 | -0.44 R | en test |
| horizon ~3 h sur Or (XAU/USD) | 81 | +0.04 R | en test |
| nouvel actif : Pétrole WTI (CL) | 166 | -0.10 R | en test |
| nouvel actif : Euro / dollar (6E) | 85 | -0.18 R | en test |

Notes :

- trades réels : +0,05 R ± 0,18 R par trade avant frais sur 194 trades (0 R = hasard)
- orb : +0,21 R ± 0,20 R sur 188 trades éq. → poids ×1,03
- pdhl : +0,17 R ± 0,14 R sur 342 trades éq. → poids ×1,07
- tranche 09h UTC : -0,20 R sur 171 trades éq. → évitée
- tranche 10h UTC : -0,28 R sur 110 trades éq. → évitée
- tranche 12h UTC : -0,41 R sur 73 trades éq. → évitée
- tranche 19h UTC : -0,28 R sur 95 trades éq. → évitée
- bitcoin, macd : -0,46 R contre -0,03 R en global sur 66 trades éq. → poids ×0,50 sur cet actif
- bitcoin, pdhl : -0,25 R contre +0,17 R en global sur 47 trades éq. → poids ×0,67 sur cet actif
- ethereum, tendance (trend_5m, trend_15m, trend_1h, adx) : -0,22 R contre +0,01 R en global sur 196 trades éq. → poids ×0,80 sur cet actif
- ethereum, vwap : -0,22 R contre +0,02 R en global sur 116 trades éq. → poids ×0,89 sur cet actif
- ethereum, rsi : -0,28 R contre +0,04 R en global sur 143 trades éq. → poids ×0,64 sur cet actif
- ethereum, macd : -0,32 R contre -0,03 R en global sur 77 trades éq. → poids ×0,82 sur cet actif
- ethereum, level : -0,58 R contre -0,00 R en global sur 34 trades éq. → poids ×0,50 sur cet actif
- ethereum, pdhl : -0,52 R contre +0,17 R en global sur 40 trades éq. → poids ×0,50 sur cet actif
- nasdaq, rsi : +0,17 R contre +0,04 R en global sur 674 trades éq. → poids ×1,03 sur cet actif
- nasdaq, macd : +0,19 R contre -0,03 R en global sur 213 trades éq. → poids ×1,01 sur cet actif
- nasdaq, pdhl : +0,67 R contre +0,17 R en global sur 94 trades éq. → poids ×1,43 sur cet actif
- variante « indices le matin européen » en test : 167 trades, -0,49 R net, pas meilleure que les signaux réels
- variante « horizon ~3 h » en test : 347 trades, -0,19 R net, pas meilleure que les signaux réels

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
