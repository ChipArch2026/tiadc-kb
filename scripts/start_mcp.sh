#!/usr/bin/env bash
# MCP stdio 服务（一般由 MCP 客户端拉起，不需要手动运行）
cd "$(dirname "$0")/.." && exec python3 app/card_mcp.py
