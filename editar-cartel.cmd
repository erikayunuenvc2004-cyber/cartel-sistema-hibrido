@echo off
rem Abre el cartel en modo edicion. Los cambios se guardan en assets\ediciones.js.
cd /d "%~dp0"
python editar.py
pause
