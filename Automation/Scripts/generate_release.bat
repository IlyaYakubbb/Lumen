@echo off
setlocal
python "%~dp0..\automation.py" generate --config Release %*
set "result=%errorlevel%"
pause
exit /b %result%
