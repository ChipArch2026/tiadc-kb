#!/usr/bin/env bash
# 启动只读 HTTP JSON 接口（默认仅本机可访问；内网共享时改 --host 0.0.0.0 并自行配置防火墙）
cd "$(dirname "$0")/.." && exec python3 app/tiadc.py serve --host "${TIADC_HOST:-127.0.0.1}" --port "${TIADC_PORT:-8765}"
