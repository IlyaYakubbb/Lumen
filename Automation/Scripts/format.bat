@echo off
setlocal
python "%~dp0..\automation.py" clang_format %*
set "result=%errorlevel%"
pause
exit /b %result%
