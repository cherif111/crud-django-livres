@echo off
cd /d "%~dp0"
echo === Creation d'un compte ADMIN ===
call venv\Scripts\activate
python manage.py createsuperuser
pause
