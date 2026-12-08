@echo off
setlocal EnableExtensions
chcp 65001 >nul
title Installation du bot de trading (compte DEMO seulement)

echo ============================================================
echo   Installation du bot de trading - compte DEMO seulement
echo   Aucun identifiant n'est fourni : vous mettrez les votres.
echo ============================================================
echo.

rem ---- 1. Dossier d'installation ---------------------------------------
set "DEST=C:\TradingBot"
set /p "DEST=Dossier d'installation (Entree = C:\TradingBot) : "
if not exist "%DEST%" mkdir "%DEST%"
if not exist "%DEST%" (
  echo [ERREUR] Impossible de creer le dossier "%DEST%".
  goto fin
)
echo Dossier : %DEST%
echo (Evitez les espaces dans le chemin : C:\TradingBot est le plus sur.)
echo.

rem ---- 2. Python 3.11 --------------------------------------------------
py -3.11 --version >nul 2>&1
if errorlevel 1 (
  echo [ERREUR] Python 3.11 est introuvable.
  echo Installez-le depuis https://www.python.org/downloads/windows/
  echo en cochant "Add python.exe to PATH" et "py launcher", puis relancez ce fichier.
  goto fin
)
for /f "delims=" %%v in ('py -3.11 --version') do echo %%v trouve.
echo.

rem ---- 3. Code du bot (depot public) -----------------------------------
if exist "%DEST%\bot\run.py" (
  echo Le code est deja la : "%DEST%\bot". On le garde.
  goto venv
)
git --version >nul 2>&1
if not errorlevel 1 (
  echo Telechargement du code avec git...
  git clone https://github.com/Yxnisse7/Trading-Bot.git "%DEST%\bot"
  if exist "%DEST%\bot\run.py" goto venv
  echo git a echoue, essai avec le fichier ZIP...
)
echo Telechargement du code (fichier ZIP, environ 40 Mo)...
powershell -NoProfile -ExecutionPolicy Bypass -Command "$ErrorActionPreference='Stop'; $z=Join-Path $env:TEMP 'tradingbot.zip'; Invoke-WebRequest 'https://github.com/Yxnisse7/Trading-Bot/archive/refs/heads/main.zip' -OutFile $z; Expand-Archive $z -DestinationPath '%DEST%' -Force; Rename-Item (Join-Path '%DEST%' 'Trading-Bot-main') 'bot'; Remove-Item $z"
if not exist "%DEST%\bot\run.py" (
  echo [ERREUR] Le telechargement du code a echoue. Verifiez internet et relancez.
  goto fin
)

:venv
echo.
rem ---- 4. Environnement Python et dependances --------------------------
if not exist "%DEST%\venv\Scripts\python.exe" (
  echo Creation de l'environnement Python...
  py -3.11 -m venv "%DEST%\venv"
)
if not exist "%DEST%\venv\Scripts\python.exe" (
  echo [ERREUR] Impossible de creer l'environnement Python.
  goto fin
)
echo Installation des modules (quelques minutes)...
"%DEST%\venv\Scripts\python.exe" -m pip install --upgrade pip
"%DEST%\venv\Scripts\python.exe" -m pip install -r "%DEST%\bot\requirements.txt" MetaTrader5
if errorlevel 1 (
  echo [ERREUR] L'installation des modules a echoue. Relancez ce fichier.
  goto fin
)
if not exist "%DEST%\journal" mkdir "%DEST%\journal"
if not exist "%DEST%\agent" mkdir "%DEST%\agent"
if not exist "%DEST%\agent\mes-regles.md" copy "%DEST%\bot\agent_ia\mes-regles.exemple.md" "%DEST%\agent\mes-regles.md" >nul
set "JDEST=%DEST:\=\\%"

rem ---- 5. Reglages du pont (sans aucun identifiant) --------------------
if exist "%DEST%\config.json" (
  echo config.json existe deja : on le garde.
  goto lanceurs
)
echo Creation de config.json...
> "%DEST%\config.json" echo {
>>"%DEST%\config.json" echo   "mode": "demo",
>>"%DEST%\config.json" echo   "symbol": "XAUUSD+",
>>"%DEST%\config.json" echo   "entry": "R1",
>>"%DEST%\config.json" echo   "copy_bot": true,
>>"%DEST%\config.json" echo   "local_strategies": true,
>>"%DEST%\config.json" echo   "local_bot": true,
>>"%DEST%\config.json" echo   "controle": true,
>>"%DEST%\config.json" echo   "hunt": false,
>>"%DEST%\config.json" echo   "hugo": false,
>>"%DEST%\config.json" echo   "ask": false,
>>"%DEST%\config.json" echo   "agent": {"enabled": false},
>>"%DEST%\config.json" echo   "avis": {"command": "%JDEST%\\venv\\Scripts\\python.exe %JDEST%\\bot\\agent_ia\\avis.py",
>>"%DEST%\config.json" echo            "dir": "%JDEST%\\agent", "timeout": 130, "decide": false, "decide_copy": false}
>>"%DEST%\config.json" echo }

:lanceurs
rem ---- 6. Lanceurs ---------------------------------------------------------
echo Creation des lanceurs...
> "%DEST%\lancer.bat" echo @echo off
>>"%DEST%\lancer.bat" echo title Pont MT5 - bot de trading (DEMO)
>>"%DEST%\lancer.bat" echo set PYTHONUTF8=1
>>"%DEST%\lancer.bat" echo cd /d "%%~dp0bot"
>>"%DEST%\lancer.bat" echo "%%~dp0venv\Scripts\python.exe" -m trading_bot.mt5_bridge "%%~dp0."
>>"%DEST%\lancer.bat" echo echo.
>>"%DEST%\lancer.bat" echo echo Le pont s'est arrete. Lisez les lignes ci-dessus ou le fichier pont.log.
>>"%DEST%\lancer.bat" echo pause

> "%DEST%\interface.bat" echo @echo off
>>"%DEST%\interface.bat" echo title Interface du bot
>>"%DEST%\interface.bat" echo set PYTHONUTF8=1
>>"%DEST%\interface.bat" echo cd /d "%%~dp0bot"
>>"%DEST%\interface.bat" echo start "" http://127.0.0.1:8787
>>"%DEST%\interface.bat" echo "%%~dp0venv\Scripts\python.exe" run.py ui
>>"%DEST%\interface.bat" echo pause

> "%DEST%\mettre-a-jour.bat" echo @echo off
>>"%DEST%\mettre-a-jour.bat" echo title Mise a jour du bot
>>"%DEST%\mettre-a-jour.bat" echo cd /d "%%~dp0bot"
>>"%DEST%\mettre-a-jour.bat" echo if exist .git (git pull) else (echo Pas de git : relancez installer.bat apres avoir supprime le dossier bot.)
>>"%DEST%\mettre-a-jour.bat" echo "%%~dp0venv\Scripts\python.exe" -m pip install -r requirements.txt MetaTrader5
>>"%DEST%\mettre-a-jour.bat" echo echo Termine. Fermez la fenetre du pont puis relancez-le.
>>"%DEST%\mettre-a-jour.bat" echo pause

rem ---- 7. Raccourcis sur le bureau ----------------------------------------
powershell -NoProfile -ExecutionPolicy Bypass -Command "$d=[Environment]::GetFolderPath('Desktop'); $s=New-Object -ComObject WScript.Shell; foreach($n in @(@('Bot de trading (pont MT5)','lancer.bat'),@('Interface du bot','interface.bat'))){ $l=$s.CreateShortcut((Join-Path $d ($n[0]+'.lnk'))); $l.TargetPath=(Join-Path '%DEST%' $n[1]); $l.WorkingDirectory='%DEST%'; $l.Save() }"

rem ---- 8. Telegram (facultatif) -------------------------------------------
echo.
echo ------------------------------------------------------------
echo Telegram (facultatif) : le jeton de VOTRE bot (BotFather) et
echo VOTRE identifiant de chat. Ils sont ranges dans les variables
echo Windows de votre compte, jamais dans un fichier.
echo ------------------------------------------------------------
set "REP=N"
set /p "REP=Configurer Telegram maintenant ? (O/N) : "
if /i not "%REP%"=="O" goto termine
set "TOK="
set "CHAT="
set /p "TOK=Jeton du bot (ex. 123456789:AAx...) : "
set /p "CHAT=Identifiant de chat (ex. 987654321) : "
if "%TOK%"=="" goto termine
if "%CHAT%"=="" goto termine
setx TELEGRAM_BOT_TOKEN "%TOK%" >nul
setx TELEGRAM_CHAT_ID "%CHAT%" >nul
echo Telegram enregistre (pris en compte au prochain lancement du pont).

:termine
echo.
echo ============================================================
echo   Installation terminee.
echo   1. Ouvrez MetaTrader 5, connectez votre compte DEMO,
echo      et activez le bouton "Algo Trading".
echo   2. Double-cliquez "Bot de trading (pont MT5)" sur le bureau.
echo   3. Suivez la partie "Verifier" du guide.
echo ============================================================

:fin
echo.
pause
endlocal
