# tiadc-kb：给内网 AI 用的 TI-ADC 离线知识库

「芯构工具箱」第三款开源工具。一套整理好的时间交织 ADC（TI-ADC）知识库，**不联网、不需要 GPU 和向量模型**，拷进内网就能给本地部署的大模型用；接到联网 AI（Claude Code、Codex、Cursor 等）上，也能先读路由和综合卡，少走几轮盲搜。

| 层级 | 内容 | 数量 |
|---|---|---|
| L0 路由 | 该读哪张卡、能用哪些过滤参数（约 2 千字） | 1 |
| L1 综合卡 | `TH01–TH06`：失配公式与 SNDR 预算、时偏校准决策树、采样前端演进、残差放大器横评、时间域路线、Testbench 防坑护栏 | 6 |
| L2 精编卡 | 论文卡 137（按架构分 5 个目录）· 电路结构卡 78 · 博论与专著导读卡 16 | 231 |
| L2 数据 | 整机性能记录（带通道口径和功耗口径）· 题录 · 引用关系 | 127 · 143 · 81 |
| L3 全文 | 可选，自行挂载（公开版不附论文全文和原图） | 目录 196 份 |

## 三分钟上手

只需要 Python 3.9 及以上，不装任何第三方包：

```bash
python app/tiadc.py status                     # 看索引是否就绪
python app/tiadc.py router                     # L0 路由
python app/tiadc.py card TH01                  # 读一张综合卡
python app/tiadc.py search "时偏 自相关" --arch ti_sar --limit 5
python app/tiadc.py perf --min-sndr 50 --process 28 --metric total_gsps
```

Obsidian 用户直接打开 `vault/` 文件夹，从 `00-从这里开始` 进入，三个 `.base` 看板可按架构、会议、课题组、校准模式切换分组（需 Obsidian 1.9 及以上）。

## 接到哪里

| 场景 | 用法 | 说明 |
|---|---|---|
| 内网 RAG 平台（Dify、RAGFlow、MaxKB、FastGPT、AnythingLLM、Open WebUI 等） | 导入 `export/markdown/` 或 `export/rag_chunks.jsonl`，把 `export/llms.txt` 和 `export/system_prompt_offline.md` 放进系统提示 | 每个文件和分块都带架构、会议、课题组等元数据 |
| 支持 OpenAPI 自定义工具的平台 | `python app/tiadc.py serve --port 8765`，导入 `http://<主机>:8765/openapi.json` | 只读 JSON 接口，标准库实现 |
| 支持 MCP 的客户端（本地或联网） | `pip install -r app/requirements-mcp.txt` 后配置 `python app/card_mcp.py` | 15 个只读工具；内网可用离线 wheel 安装 |
| 命令行 / 脚本 | `python app/tiadc.py ...` | 加 `--json` 输出原始 JSON |

详细步骤见 [docs/01-离线内网部署.md](docs/01-离线内网部署.md)、[docs/02-联网AI客户端接入.md](docs/02-联网AI客户端接入.md)、[docs/03-挂载自有全文与原图.md](docs/03-挂载自有全文与原图.md)。

## 目录

```
vault/        Obsidian 知识库（人读）：01-导航 02-专题综合 03-论文卡 04-电路结构卡 05-博士论文与专著导读 06-数据表
app/          检索引擎（SQLite FTS5）、命令行与 HTTP（tiadc.py）、MCP（card_mcp.py）、预建索引 data/
export/       给 RAG 平台的导入包：markdown/、rag_chunks.jsonl、llms.txt、system_prompt_offline.md、tables/、openapi.json
metadata/     题录表 papers.csv
review/       40 题冻结检索评测集
docs/         部署文档
scripts/      启动脚本与离线依赖下载脚本
```

## 更新与自查

```bash
python app/tiadc.py rebuild          # 改了 vault 里的卡片后重建索引（会校验性能记录与卡片原文是否一致）
python app/tiadc.py export           # 重新生成 export/
python app/eval_benchmark.py         # 40 题检索评测，当前 Recall@6 = 35/40
```

## 证据边界与版权

- 卡片是对公开发表论文的中文评述和事实摘录，**不含论文全文、不含论文原图**；每张卡保留图号、页码与测试条件，便于回原文核对。
- 整机性能表里的数值都绑定了卡片原文片段与 SHA-256，卡片被改动后对应记录会被标记为过期，不会被静默引用。
- 论文是设计证据，不等于已验证的设计方法；用到自己的电路前请用 Testbench 复核（见 `TH06`）。
- 代码采用 MIT 许可证（`LICENSE`）；卡片、导航页与数据表采用 CC BY 4.0（`LICENSE-CONTENT`）。论文题名、作者、指标等事实信息归原作者与出版方。

问题与需求欢迎提到 GitHub Issues。
