@echo off
python "%~dp0..\automation.py" build --config Debug %*
exit /b %errorlevel%
