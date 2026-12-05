@echo off
setlocal
set "NoDefaultCurrentDirectoryInExePath=1"
set "PYTHON=%~dp0..\.venv\Scripts\python.exe"
if exist "%PYTHON%" (
    "%PYTHON%" -B "%~dp0launch.py" %*
) else (
    python -B "%~dp0launch.py" %*
)
exit /b %errorlevel%
