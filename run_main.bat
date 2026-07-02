@echo off
title Basitha AI - Console
cd /d "%~dp0"
python main.py
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Failed to launch. Make sure you have run config.bat first.
    pause
)
