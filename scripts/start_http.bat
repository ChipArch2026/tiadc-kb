@echo off
rem 启动只读 HTTP JSON 接口（默认仅本机可访问）
set PYTHONUTF8=1
cd /d "%~dp0\.."
if "%TIADC_PORT%"=="" set TIADC_PORT=8765
python app\tiadc.py serve --host 127.0.0.1 --port %TIADC_PORT%
