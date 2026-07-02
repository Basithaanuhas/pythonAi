@echo off
title Basitha AI - Installing Dependencies
echo ============================================
echo   Basitha AI - Installing Python Libraries
echo ============================================
echo.

echo [1/7] Installing customtkinter...
pip install customtkinter

echo.
echo [2/7] Installing requests...
pip install requests

echo.
echo [3/7] Installing google-genai (Gemini SDK)...
pip install google-genai

echo.
echo [4/7] Installing ollama...
pip install ollama

echo.
echo [5/7] Installing pyttsx3...
pip install pyttsx3

echo.
echo [6/7] Installing sympy...
pip install sympy

echo.
echo [7/7] Installing colorama...
pip install colorama

echo.
echo ============================================
echo   All dependencies installed successfully!
echo ============================================
echo.
pause
