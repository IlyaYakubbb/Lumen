@echo off
python "%~dp0..\automation.py" build --config Debug --clean %*
exit /b %errorlevel%
