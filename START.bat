@echo off
cd /d "%~dp0"
set DB_HOST=localhost
set DB_USER=root
set DB_PASSWORD=CHANGE_ME
set DB_NAME=voice_of_village
echo Installing required Python packages...
py -m pip install -r requirements.txt
if errorlevel 1 (
  echo Package installation failed. Check Python and internet connection.
  pause
  exit /b 1
)
echo Starting VOICE OF VILLAGE...
start "" http://127.0.0.1:5000
py app.py
pause
