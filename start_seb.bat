@echo off
cd /d "%~dp0"
python arena_server.py
if %errorlevel% neq 0 (
    python -m http.server 8000
)