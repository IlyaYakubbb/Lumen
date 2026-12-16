@echo off
python "%~dp0..\automation.py" format_src %*
exit /b %errorlevel%
