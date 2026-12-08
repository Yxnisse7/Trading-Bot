# Installer le bot de trading chez soi (PC Windows, compte démo)

Ce guide explique, pas à pas, comment installer sur votre propre PC Windows le bot de trading publié sur
GitHub (dépôt public `Yxnisse7/Trading-Bot`). Vous n'avez besoin d'aucun identifiant de l'auteur :
vous créez **vos propres** comptes (MetaTrader 5 démo, bot Telegram, GitHub si vous voulez) et vous
tapez **vos propres** jetons.

Deux fichiers vont ensemble :

- ce guide ;
- `installer.bat`, un installateur qui fait presque tout à votre place (étape 5).

Les deux sont dans le dossier `installation/` du dépôt. Pour récupérer l'installateur : ouvrez
<https://github.com/Yxnisse7/Trading-Bot/blob/main/installation/installer.bat> et cliquez sur le
bouton **« Download raw file »** (flèche vers le bas, en haut à droite du fichier).

> ⚠️ **À lire avant tout.**
> - Ce bot sert à **apprendre et tester sur un compte démo** (argent fictif). Il refuse lui-même de passer
>   des ordres sur un compte réel.
> - Ce n'est **pas un conseil financier**. Les résultats passés ne garantissent rien, et la plupart des
>   stratégies testées par l'auteur ont échoué. Le trading avec effet de levier (CFD) peut faire perdre
>   plus vite qu'on ne le pense.
> - Ne partagez **jamais** vos jetons (Telegram, GitHub) ni vos mots de passe, avec personne, et ne les
>   écrivez jamais dans un fichier du dépôt.

---

## 0. Ce que fait le bot, en deux mots

- Un **« pont »** tourne sur votre PC. Il lit les prix de MetaTrader 5, calcule les stratégies du bot
  (Nasdaq, Bitcoin, or…) et passe les trades **sur votre compte démo**.
- S'il connaît votre bot Telegram, il vous **envoie un message** à chaque entrée et à chaque sortie.
- Une **interface** locale (dans votre navigateur) montre le tableau de bord.
- En option, une copie du bot peut aussi tourner **sur GitHub** (partie 8), même PC éteint.

- En option, une **IA** (Claude, avec votre propre abonnement) commente chaque trade sur Telegram
  (partie 12). Elle donne un avis, elle ne passe aucun ordre.

Ce qui **n'est pas** inclus : l'agent IA privé de l'auteur (et ses règles), la copie de canaux
Telegram de signaleurs, et le compte Topstep. Le bot fonctionne très bien sans.

---

## 1. Ce qu'il vous faut

- Un PC **Windows 10 ou 11**, avec 2 Go de place libre et une connexion internet.
- Un téléphone avec **Telegram** (facultatif mais conseillé).
- Environ **45 minutes**.

---

## 2. Installer Python 3.11

1. Allez sur <https://www.python.org/downloads/windows/>.
2. Téléchargez la dernière version **3.11.x** (« Windows installer (64-bit) »). Prenez bien la 3.11 :
   c'est celle avec laquelle le bot a été testé.
3. Lancez l'installation et **cochez en bas** :
   - ☑ **Add python.exe to PATH**
   - ☑ **Use admin privileges when installing py.exe** (ou « py launcher »)
4. Cliquez sur « Install Now », puis « Close ».

Vérification : ouvrez le menu Démarrer, tapez `cmd`, ouvrez « Invite de commandes » et tapez :

```
py -3.11 --version
```

Vous devez voir `Python 3.11.x`.

**Facultatif : Git.** Si vous installez Git (<https://git-scm.com/download/win>, options par défaut),
les mises à jour du bot se feront en un clic. Sans Git, l'installateur télécharge le code en ZIP.

---

## 3. MetaTrader 5 et un compte démo

### 3.1 Ouvrir un compte démo

Le bot a été réglé sur les noms de marchés du courtier **Vantage**, compte **démo « RAW ECN »**
(l'or s'y appelle `XAUUSD+`, le Nasdaq `NAS100`, etc.). C'est le plus simple :

1. Créez un compte démo **MT5 RAW ECN** gratuit sur le site de Vantage (rubrique « Compte démo »).
2. Vous recevez par e-mail un **numéro de compte**, un **mot de passe** et un **serveur**
   (du type `VantageMarkets-Demo`). Gardez-les pour vous.

Vous pouvez prendre **un autre courtier**, à condition que ce soit un compte **démo MT5**. Mais les noms
des marchés changent d'un courtier à l'autre : voyez l'encadré « Autre courtier » à l'étape 5.

### 3.2 Installer MetaTrader 5

1. Téléchargez MetaTrader 5 depuis le site de votre courtier (ou <https://www.metatrader5.com>).
2. Installez-le, ouvrez-le, puis **Fichier → Se connecter à un compte de trading** : tapez votre numéro
   de compte démo, votre mot de passe et votre serveur.
3. En haut, cliquez sur le bouton **« Algo Trading »** pour qu'il devienne **vert**. Sans ça, le bot ne
   peut passer aucun ordre.
4. Dans **Outils → Options → Expert Advisors**, cochez « Autoriser le trading algorithmique ».
5. Dans la fenêtre « Observation du marché » (Ctrl+M), clic droit → **Afficher tout**, pour que
   tous les marchés soient visibles.

> Le bot ne lit **jamais** votre mot de passe : il se branche simplement sur MetaTrader 5 déjà ouvert
> et connecté.

---

## 4. Créer votre bot Telegram (facultatif, conseillé)

### 4.1 Le jeton du bot

1. Dans Telegram, cherchez **@BotFather** (avec le badge bleu) et ouvrez la discussion.
2. Envoyez `/newbot`, choisissez un nom (ex. « Mon bot trading ») puis un identifiant qui finit par
   `bot` (ex. `mon_trading_demo_bot`).
3. BotFather vous donne un **jeton**, qui ressemble à :
   `123456789:AAxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` (ceci est un **exemple factice**).
   C'est la clé de votre bot : **ne la montrez à personne**.

### 4.2 Votre identifiant de chat

1. Ouvrez la discussion avec **votre** bot et envoyez-lui `/start` (sinon il ne pourra pas vous écrire).
2. Dans votre navigateur, ouvrez cette adresse en remplaçant `VOTRE_JETON` par votre jeton :
   `https://api.telegram.org/botVOTRE_JETON/getUpdates`
3. Cherchez `"chat":{"id":` suivi d'un nombre, par exemple `"chat":{"id":987654321` (exemple factice).
   Ce nombre est votre **identifiant de chat**. Pour un groupe, il commence par un signe moins.

Gardez le jeton et l'identifiant sous la main pour l'étape suivante.

---

## 5. Lancer l'installateur

1. Copiez `installer.bat` où vous voulez (le Bureau par exemple), puis **double-cliquez** dessus.
   Si Windows affiche « Windows a protégé votre ordinateur », cliquez sur « Informations
   complémentaires » puis « Exécuter quand même » (vous pouvez ouvrir le fichier avec le Bloc-notes
   avant pour voir ce qu'il fait : il n'y a rien de caché).
2. Il demande le **dossier d'installation** : appuyez sur Entrée pour garder `C:\TradingBot`.
3. Il fait ensuite tout seul :
   - il vérifie Python 3.11 ;
   - il télécharge le code public du bot dans `C:\TradingBot\bot` ;
   - il crée un environnement Python (`C:\TradingBot\venv`) et installe les modules, dont `MetaTrader5`
     (quelques minutes) ;
   - il crée `C:\TradingBot\config.json` (les réglages du pont, **sans aucun identifiant**) ;
   - il crée trois lanceurs : `lancer.bat` (le pont), `interface.bat` (l'interface) et
     `mettre-a-jour.bat` ;
   - il pose deux raccourcis sur le Bureau : **« Bot de trading (pont MT5) »** et **« Interface du bot »**.
4. À la fin, il propose de **configurer Telegram** : tapez `O`, puis collez votre jeton et votre
   identifiant de chat. Ils sont rangés dans les **variables Windows de votre compte**
   (`TELEGRAM_BOT_TOKEN`, `TELEGRAM_CHAT_ID`), jamais dans un fichier.

Le dossier ressemble alors à ceci :

```
C:\TradingBot\
├── bot\                (le code public du bot)
├── venv\               (Python et ses modules)
├── journal\            (journaux des trades du démo)
├── agent\              (vos règles pour l'IA : mes-regles.md, et l'historique de ses avis)
├── config.json         (réglages du pont)
├── lancer.bat          (démarre le pont)
├── interface.bat       (ouvre l'interface)
└── mettre-a-jour.bat   (met le bot à jour)
```

### Les réglages de `config.json`

Vous pouvez l'ouvrir avec le Bloc-notes. Réglages créés par l'installateur :

| Réglage | Valeur | Ce que ça veut dire |
|---|---|---|
| `mode` | `"demo"` | Passe des ordres sur le démo. Mettez `"observe"` pour seulement noter ce que le bot aurait fait, sans aucun ordre. |
| `symbol` | `"XAUUSD+"` | Nom de l'or chez votre courtier. |
| `entry` | `"R1"` | Petit scalping de test sur l'or (repli sur la moyenne). |
| `copy_bot` | `true` | Copie sur le démo les signaux des stratégies du bot. |
| `local_strategies` | `true` | Calcule les stratégies sur votre PC avec les prix MT5 (plus rapide). |
| `local_bot` | `true` | Calcule aussi le bot classique sur votre PC. |
| `controle` | `true` | Petit contrôle du soir sur Telegram (signaux annoncés contre trades pris). |
| `hunt`, `hugo`, `ask` | `false` | Fonctions qui demandent l'agent IA privé de l'auteur : coupées. |
| `agent` | coupé | Idem. |
| `avis` | branché sur `agent_ia/avis.py` | L'IA « avis et commentaire » (partie 12). Elle ne fait rien tant que Claude Code n'est pas installé. `decide: false` : elle ne bloque jamais un trade. |

Taille des trades : le bot risque environ **2 % du solde** par trade copié (avec un minimum imposé par
le courtier). C'est volontairement **gros pour un démo**, afin de voir vite les résultats. En argent
réel, ce serait beaucoup trop.

> **Autre courtier que Vantage ?** Regardez dans « Observation du marché » comment s'appellent l'or, le
> Nasdaq, le S&P 500, le Bitcoin, l'Ethereum, le pétrole et l'euro/dollar. Puis :
> 1. dans `config.json`, mettez le nom de l'or dans `symbol` (ex. `"XAUUSD"`) ;
> 2. ouvrez `C:\TradingBot\bot\trading_bot\mt5_copy.py` avec le Bloc-notes, cherchez la ligne qui
>    commence par `SYMBOLS = {` et remplacez chaque nom par celui de votre courtier, par exemple :
>    `SYMBOLS = {"gold": "XAUUSD", "nasdaq": "USTEC", "sp500": "US500", "bitcoin": "BTCUSD", "ethereum": "ETHUSD", "oil": "USOIL", "euro": "EURUSD"}`
>    (noms d'exemple : prenez les vôtres). Attention, une mise à jour avec Git pourra refuser de
>    s'appliquer tant que ce fichier est modifié (voir partie 9).

---

## 6. Démarrer et vérifier

1. Ouvrez **MetaTrader 5**, vérifiez que vous êtes connecté au **démo** et que **Algo Trading** est vert.
2. Double-cliquez sur **« Bot de trading (pont MT5) »** sur le Bureau. Une fenêtre noire s'ouvre :
   **ne la fermez pas**, c'est le bot qui tourne. Une seule fenêtre à la fois.
3. Vérifiez les premières lignes. Vous devez voir quelque chose comme :

   ```
   pont lancé : mode demo, XAUUSD+, entrée R1, compte démo : True
   ```

   - `compte démo : True` → parfait.
   - `MetaTrader 5 injoignable` → MT5 n'est pas ouvert ou pas connecté.
   - `symbole XAUUSD+ introuvable chez ce courtier` → changez `symbol` (encadré « Autre courtier »).
4. **Test Telegram** (si vous l'avez configuré) : ouvrez une invite de commandes et tapez :

   ```
   cd /d C:\TradingBot\bot
   ..\venv\Scripts\python.exe run.py test-notify
   ```

   Vous devez recevoir un message de test de votre bot. Sinon : avez-vous envoyé `/start` à votre bot ?
   Le jeton et l'identifiant sont-ils bons ? (Pour les corriger, relancez `installer.bat` : il garde ce
   qui est déjà installé et redemande Telegram.)
5. Les trades apparaissent dans MetaTrader 5 (onglet « Trading » en bas) quand une stratégie donne un
   signal. Il peut se passer des heures sans trade : c'est normal, le bot attend ses conditions.
   Tout est noté dans `C:\TradingBot\pont.log` et dans le dossier `journal`.

---

## 7. L'interface

Double-cliquez sur **« Interface du bot »**. Votre navigateur s'ouvre sur <http://127.0.0.1:8787>
(adresse locale, visible seulement depuis votre PC). Laissez la fenêtre noire de l'interface ouverte
pendant que vous l'utilisez.

L'interface affiche le tableau de bord public du bot (signaux, simulation, labo…) et l'onglet
**Démo MT5** avec votre propre compte démo.

---

## 8. (Option) Faire tourner le bot sur GitHub avec vos propres secrets

Utile si vous voulez des signaux Telegram **même PC éteint**. Sinon, passez directement à la partie 9.

1. Créez un compte sur <https://github.com> si vous n'en avez pas.
2. Ouvrez <https://github.com/Yxnisse7/Trading-Bot> et cliquez sur **Fork** → « Create fork ».
   Vous avez maintenant votre copie : `https://github.com/VOTRE-PSEUDO/Trading-Bot`.
3. Dans **votre** copie : **Settings → Secrets and variables → Actions → New repository secret**, et
   créez ces deux secrets (avec **vos** valeurs) :

   | Nom du secret | Valeur |
   |---|---|
   | `TELEGRAM_BOT_TOKEN` | le jeton de votre bot (ex. factice `123456789:AAxxxx…`) |
   | `TELEGRAM_CHAT_ID` | votre identifiant de chat (ex. factice `987654321`) |

   Ne créez **pas** `AGENT_DISPATCH_TOKEN` : il sert à l'agent privé de l'auteur.
   Les secrets restent invisibles, même si votre copie est publique.
4. Onglet **Actions** → « I understand my workflows, go ahead and enable them ». Sur un fork, les
   tâches planifiées sont coupées au départ : cliquez sur **« Trading bot — tick (suivi + scan) »** puis
   **Enable workflow**, et faites de même pour « Trading bot — résumé quotidien » si vous voulez le résumé du soir.
5. Testez : Actions → « Trading bot — tick » → **Run workflow**, commande `test-notify`. Vous devez
   recevoir le message de test.
6. (Facultatif) **Settings → Pages** → branche `main`, dossier `/docs` : votre propre site du bot.

**Attention aux messages en double.** PC allumé, le pont annonce les signaux lui-même ; votre copie
GitHub les annoncera aussi, car elle ne sait pas que votre PC est allumé. Deux solutions :

- **Simple :** utilisez soit le PC, soit GitHub. Par exemple, laissez Telegram configuré seulement sur
  GitHub (n'entrez pas Telegram dans l'installateur), ou seulement sur le PC (sans les secrets GitHub).
- **Complet (un peu technique) :** le PC peut prévenir votre copie GitHub qu'il est allumé.
  1. Ouvrez `C:\TradingBot\bot\trading_bot\pc_relay.py` avec le Bloc-notes, et remplacez la ligne
     `REPO = "Yxnisse7/Trading-Bot"` par `REPO = "VOTRE-PSEUDO/Trading-Bot"`.
  2. Sur GitHub : photo de profil → **Settings → Developer settings → Personal access tokens →
     Fine-grained tokens → Generate new token**. Accès : **Only select repositories** → votre copie
     seulement. Permissions : **Variables : Read and write**. Copiez le jeton (factice :
     `github_pat_XXXXXXXX`).
  3. Dans une invite de commandes : `setx PONT_GITHUB_TOKEN "votre_jeton"`, puis relancez le pont.

  Ce jeton ne donne accès qu'aux variables de **votre** copie. Ne l'écrivez dans aucun fichier.

---

## 9. Au quotidien

- **Démarrage automatique (facultatif)** : touche Windows + R, tapez `shell:startup`, Entrée, puis
  copiez-y le raccourci « Bot de trading (pont MT5) ». Mettez aussi MetaTrader 5 en démarrage
  automatique, avec « Algo Trading » laissé activé.
- **Empêcher la mise en veille** : Paramètres → Système → Alimentation → « Mettre en veille » :
  **Jamais** (sur secteur). PC en veille = bot arrêté.
- **Mettre à jour** : fermez la fenêtre du pont, double-cliquez `C:\TradingBot\mettre-a-jour.bat`,
  puis relancez le pont. Sans Git : supprimez le dossier `C:\TradingBot\bot` et relancez
  `installer.bat` (vos réglages et journaux sont gardés). Si vous avez modifié un fichier du code
  (noms de marchés, `REPO`), notez vos changements : une mise à jour peut les écraser ou refuser de
  s'appliquer ; refaites-les après.
- **Arrêter** : fermez simplement la fenêtre noire du pont.

---

## 10. Dépannage rapide

| Problème | Solution |
|---|---|
| `py` n'est pas reconnu | Réinstallez Python 3.11 en cochant « py launcher » et « Add to PATH ». |
| `MetaTrader 5 injoignable` | Ouvrez MT5 et connectez-vous au démo avant de lancer le pont. |
| `symbole … introuvable` | Le nom du marché diffère chez votre courtier (encadré « Autre courtier »). |
| Aucun ordre ne passe | Bouton « Algo Trading » vert ? Compte bien démo ? Marché ouvert ? |
| « stop plus court que le minimum du courtier » | Normal de temps en temps : le courtier refuse ce trade, le bot attend le suivant. |
| Pas de message Telegram | `/start` envoyé à votre bot ? Faites le test de l'étape 6.4. Après un `setx`, fermez et relancez le pont. |
| Deux fenêtres noires de pont | Fermez-les toutes, puis relancez une seule fois le raccourci. |
| Accents bizarres dans la fenêtre | Sans gravité (affichage de Windows). |

---

## 11. Rappels de sécurité

- Vos jetons et mots de passe sont à **vous seul**. Le bot les lit dans les variables Windows ou dans
  les secrets GitHub, jamais dans un fichier.
- Si un jeton Telegram fuit : BotFather → `/revoke` pour en créer un nouveau. Si un jeton GitHub fuit :
  supprimez-le dans Developer settings.
- Restez sur le **démo**. Le code refuse un compte réel, et c'est voulu : un bot qui gagne sur le démo
  pendant quelques semaines ne garantit toujours rien en réel.

---

## 12. (Option) L'IA qui commente chaque trade

Après chaque entrée annoncée sur Telegram, le pont peut demander son **avis** à Claude. La réponse
arrive **sous le message d'entrée**, par exemple :

```
🤖 Avis de l'IA (commentaire, aucun ordre)
Avis : favorable
Confiance : 3
Pourquoi : tendance 1 h haussière, prix au-dessus de la moyenne, pas de résistance proche.
Conseil : garder tel quel, surveiller le plus haut de la veille.
```

C'est **un commentaire, pas un filtre** : l'IA ne passe aucun ordre, ne change ni le stop ni l'objectif,
et le trade part même si elle n'est pas d'accord. (L'auteur a testé son propre agent à l'aveugle sur
200 trades passés : son avis ne prédisait pas le résultat. Ne lui faites pas confiance les yeux fermés.)

Il faut un **abonnement Claude** (Pro ou Max) et Telegram configuré (étapes 4 et 5).

1. **Installer Claude Code** : suivez la page officielle <https://code.claude.com/docs/en/setup>
   (sous Windows, une commande à coller dans PowerShell ; Git pour Windows est conseillé).
2. **Créer votre jeton** : dans une invite de commandes, tapez `claude setup-token`, connectez-vous
   avec votre compte Claude dans la page qui s'ouvre, puis copiez le jeton affiché
   (exemple factice : `sk-ant-oat01-XXXXXXXX`). Il est à **vous seul**.
3. **Le ranger dans Windows** (jamais dans un fichier) :
   ```
   setx CLAUDE_CODE_OAUTH_TOKEN "votre_jeton"
   ```
4. **Fermez la fenêtre du pont et relancez-le.** C'est tout : l'installateur a déjà branché l'IA dans
   `config.json`.

Si vous aviez installé le bot **avant** cette partie du guide, ajoutez ceci dans `config.json`
(à la place de l'ancienne ligne `"avis"`), en gardant une virgule entre chaque réglage :

```json
"avis": {"command": "C:\\TradingBot\\venv\\Scripts\\python.exe C:\\TradingBot\\bot\\agent_ia\\avis.py",
         "dir": "C:\\TradingBot\\agent", "timeout": 130, "decide": false, "decide_copy": false}
```

et créez le dossier `C:\TradingBot\agent`. Les avis sont gardés dans
`C:\TradingBot\agent\historique.jsonl`. Si rien n'arrive : regardez le fichier `.log` du trade dans
`C:\TradingBot\journal\avis`.

Chaque avis utilise un peu de votre quota Claude (quelques trades par jour : c'est léger).

---

## 13. Rendre l'IA plus « à vous » (simplement)

On n'« entraîne » pas vraiment Claude comme un robot qui apprend tout seul. Mais on peut lui **donner
votre méthode**, et il s'en sert à chaque avis. Tout se passe dans un seul fichier :
`C:\TradingBot\agent\mes-regles.md` (ouvrez-le avec le Bloc-notes, un exemple est déjà dedans).

1. **Écrivez vos règles avec vos mots** : ce que vous aimez, ce que vous évitez, vos horaires, vos
   marchés. Des phrases simples suffisent : « Je n'achète pas sous le plus haut du jour. »
2. **Ajoutez vos leçons** chaque semaine : « 3 ventes perdues sur l'or alors que la tendance jour
   montait. » L'IA les relit à chaque trade.
3. **Faites le bilan** de temps en temps : donnez à votre Claude le fichier `historique.jsonl` (ses avis)
   et vos résultats MT5, et demandez-lui : « Quand tu disais favorable, est-ce que ça gagnait plus
   souvent ? Quelles règles faut-il ajouter ou retirer dans mes-regles.md ? » Puis mettez le fichier à
   jour.
4. **Restez honnête avec les chiffres** : jugez l'IA sur au moins 50 trades avant de croire qu'elle
   aide. Sur peu de trades, la chance fait tout.

Ce fichier reste sur votre PC. N'y mettez pas le contenu d'une formation payante que vous n'avez pas le
droit de partager, et ne le publiez pas sur GitHub.

