@echo off
cd /d "%~dp0"
title SkyTower AI
echo Starting SkyTower AI from this folder...
echo Project directory: %CD%
echo.
python run_app.py
pause
