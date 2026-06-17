@echo off
chcp 65001 > nul
cd /d "%~dp0"
title SkyTower AI
echo 正在从当前文件夹启动 SkyTower AI 最新版本...
echo 项目目录：%CD%
echo.
python run_app.py
pause
