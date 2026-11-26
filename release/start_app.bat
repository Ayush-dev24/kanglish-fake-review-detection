@echo off
setlocal
set "PY=python"
if exist "%~dp0.venv\Scripts\python.exe" set "PY=%~dp0.venv\Scripts\python.exe"
"%PY%" "%~dp0launch.py" %*
exit /b %errorlevel%
