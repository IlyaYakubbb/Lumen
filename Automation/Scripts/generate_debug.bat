@echo off
setlocal
python "%~dp0..\automation.py" generate --config Debug %*
set "result=%errorlevel%"
pause
exit /b %result%
