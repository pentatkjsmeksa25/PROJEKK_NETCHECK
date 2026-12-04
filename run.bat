@echo off
title NETCHECK PRO
echo Menjalankan NETCHECK PRO...
python main.py
if errorlevel 1 py main.py
echo.
echo Program selesai. Tekan tombol apa saja untuk menutup jendela ini.
pause >nul
