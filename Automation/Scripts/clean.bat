@echo off
setlocal
python "%~dp0..\automation.py" clean %*
set "result=%errorlevel%"
pause
exit /b %result%
