@echo off
python "%~dp0..\automation.py" build --config All --clean %*
exit /b %errorlevel%
