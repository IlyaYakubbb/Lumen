@echo off
setlocal
python "%~dp0..\automation.py" build --config Release %*
set "result=%errorlevel%"
pause
exit /b %result%
