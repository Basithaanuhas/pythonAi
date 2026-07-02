@echo off
title Basitha AI - GUI
cd /d "%~dp0"
python gui2.py
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ERROR: Failed to launch GUI. Make sure you have run config.bat first.
    pause
)
