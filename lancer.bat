@echo off
cd /d "%~dp0"
echo === Lancement du projet CRUD Django ===
where py >nul 2>nul && (set PY=py) || (set PY=python)
%PY% --version
if errorlevel 1 (
  echo Python n'est pas installe. Installe-le depuis https://www.python.org/downloads/
  pause
  exit /b
)
if not exist venv (
  echo Creation de l'environnement virtuel...
  %PY% -m venv venv
)
call venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
echo.
echo === Serveur lance : ouvre http://127.0.0.1:8000/ ===
python manage.py runserver
pause
