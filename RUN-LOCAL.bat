@echo off
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 goto usepy
where python >nul 2>nul
if %errorlevel%==0 goto usepython
echo Python was not found. Install Python 3 from https://www.python.org/downloads/ and try again.
pause
exit /b 1
:usepy
start "ExamForge" http://127.0.0.1:8000
py -m http.server 8000 --bind 127.0.0.1
exit /b
:usepython
start "ExamForge" http://127.0.0.1:8000
python -m http.server 8000 --bind 127.0.0.1
