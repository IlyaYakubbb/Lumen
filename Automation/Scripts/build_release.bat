@echo off
python "%~dp0..\automation.py" build --config Release %*
exit /b %errorlevel%
