@echo off
cd /d "%~dp0"
echo Starting RRB NTPC Practice Lab at http://localhost:8000
echo Keep this window open while you practise.
start "" http://localhost:8000
py -m http.server 8000
pause
