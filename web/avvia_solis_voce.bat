@echo off
rem Avvia il server vocale neurale locale Kokoro-82M per Solis Core v3.0 (porta 127.0.0.1:8765)
cd /d "%~dp0"
start "" "http://127.0.0.1:8765/index.html"
python solis_voice_server.py
