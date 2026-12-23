# 08-Raw · 原生态只读证据归档层（Append-Only）

> **治理原则**：本目录遵循 **只增不改（Append-Only）** 铁律，存放可公开溯源的原始信号快照、论文元数据与 API 采集记录。**不在仓库首页平铺**，仅供提炼必读层通过 YAML 字段 `source_raw` 反向溯源与自动化门禁核验。

## 目录分工

| 子目录 | 存放内容 | 命名规范 |
|---|---|---|
| `08-Raw/papers/` | 权威期刊论文（*Nature* / *Science* / *arXiv* 等）元数据、DOI、官方 URL 与核心指标摘要 JSON | `YYYY-MM-DD-<slug>-<id>.json` |
| `08-Raw/web-snapshots/YYYY-MM/` | `scripts/ingest.py` 抓取公开资讯/链接时自动落盘的原始标题与可达性快照 | `YYYY-MM-DD-<slug>.json` |
| `08-Raw/github-api/` | `91-Toolbox` 开源宝库 GraphQL API 采集元信息、时间窗与校验汇总 | `YYYY-MM-DD-<topic>-provenance.json` |
| `_private/raw/`（本地忽略） | 版权受限长全文、私人草稿、旧版飞书历史导出与原始媒体素材（`.gitignore` 物理隔离，永不提交公开库） | 按来源与日期自由归档 |

## 事实零篡改红线

1. 任何进入 `08-Raw/` 的快照均保留原始 `source_url` 与 `fetched_at` 时间戳。
2. 提炼层（`04-Insight/`、`00-Inbox/`、`01-Canon/`、`91-Toolbox/`）引用数据或论文结论时，必须经由 `source_raw` 指回对应快照或权威来源，严禁编造或改写原始数值。
