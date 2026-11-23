@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 server.py
  goto fin
)
where python >nul 2>nul
if %errorlevel%==0 (
  python server.py
  goto fin
)
echo No encontre Python 3 en este equipo.
echo Instalalo desde https://www.python.org/downloads/ (marca "Add python.exe to PATH") y abre este archivo otra vez.
:fin
pause
