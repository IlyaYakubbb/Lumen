@echo off
python "%~dp0..\automation.py" clean %*
exit /b %errorlevel%
