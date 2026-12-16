@echo off
python "%~dp0..\automation.py" build --config Release --clean %*
exit /b %errorlevel%
