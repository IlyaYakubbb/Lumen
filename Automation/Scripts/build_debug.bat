@echo off
setlocal
python "%~dp0..\automation.py" build --config Debug %*
set "result=%errorlevel%"
pause
exit /b %result%
