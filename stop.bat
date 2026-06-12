@echo off
title Aurora Stopper
echo Stopping Aurora...
taskkill /f /im python.exe >nul 2>&1
taskkill /f /im node.exe >nul 2>&1
taskkill /f /im nginx.exe >nul 2>&1
echo Aurora stopped.
pause
