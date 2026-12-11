#!/usr/bin/env bash
# 在能联网、且与内网机器操作系统和 Python 版本相同的电脑上运行，
# 把 MCP 依赖下载到 offline_wheels/，再整体拷进内网：
#   pip install --no-index --find-links offline_wheels -r app/requirements-mcp.txt
# 命令行与 HTTP 接口只用标准库，不需要这一步。
set -e
cd "$(dirname "$0")/.."
python3 -m pip download -r app/requirements-mcp.txt -d offline_wheels
echo "已下载到 $(pwd)/offline_wheels"
