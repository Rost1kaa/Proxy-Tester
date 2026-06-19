@echo off
:: Enable UTF-8 support just in case
chcp 65001 >nul

title Proxy Tester - Setup
color 0B

echo [*] Starting the installation of required modules...
echo.

echo [1/2] Upgrading pip (package manager)...
python -m pip install --upgrade pip

echo.
echo [2/2] Installing modules: aiohttp, aiohttp-socks, colorama...
pip install aiohttp aiohttp-socks colorama

echo.
echo [+] Installation completed successfully! You can now run main.py.
pause