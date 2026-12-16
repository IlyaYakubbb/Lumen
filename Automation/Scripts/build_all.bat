@echo off
python "%~dp0..\automation.py" build --config All %*
exit /b %errorlevel%
