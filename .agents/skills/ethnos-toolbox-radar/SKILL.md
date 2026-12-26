---
name: ethnos-toolbox-radar
description: 《族群》（ethnos-saga）265 库写作共创全链路开源工具宝库（91-Toolbox/）检索、零显卡本地选型与实时星标商务 Excel 一键刷新技能。当用户询问某项写作/图谱/翻译/排版/发布/多模态环节用什么开源工具、要求刷新 GitHub 宝库 Excel 实时星标数据或扩展开源工具宝库时激活。
---

# ethnos-toolbox-radar · 265 库写作共创开源宝库技能

> **资产位置**：
> - 精选总览与 Top 15 零显卡神库榜：`91-Toolbox/README.md`
> - 8 工作表商务版 Excel 主表：`91-Toolbox/GitHub宝库_写作共创全链路.xlsx`
> - 实时 GraphQL 刷新脚本：`91-Toolbox/refresh_github_radar.py`
> - 采集与校验引擎源码：`91-Toolbox/radar/`（`directions.py`、`harvest.py`、`curate.py`、`build_excel.py`、`verify_excel.py`）
> - 原始 API 采集溯源凭证：`08-Raw/github-api/2026-12-23-radar-265-provenance.json`

---

## 一、工具检索与本机硬件适配选型规范

当用户询问“某个写作/防吃书/排版/视频/配音/发布痛点有什么好用的开源库”时：
1. **优先检索本仓实测库**：先读取 `91-Toolbox/README.md`（覆盖 D01–D27 共 27 个方向与 10 条自动化闭环链路），或用 `uv run --python 3.12 --with openpyxl python` 按关键词查询 `91-Toolbox/GitHub宝库_写作共创全链路.xlsx` 的 `02_宝库主表` 与 `07_落选与避坑清单`。
2. **严格遵守轻量化硬件红线**：
   - 优先推荐**零显卡本地直跑（CPU / Go / Rust / Python 纯逻辑 / ONNX）或云端 API / GitHub Actions** 方案（如 `yt-dlp`、`markitdown`、`LightRAG` + 云 API、`typst`、`pandoc`、`lark-cli`）；
   - 凡涉及 12GB+ 显存的重型本地生图/生视频大模型（如满血本地 ComfyUI 视频流、Wan2.2 本地权重），**必须主动提示走云端算力或 API（可灵 / Seedance / 云端 ComfyUI）**，严禁误导用户在核显/轻薄本上本地硬跑。
3. **严禁编造星标数**：引用仓库星标或最近推送日期时，明确标注采集时间戳（`08-Raw/github-api/...` 中的实测时间），或现场调 `gh api` 实测刷新。

---

## 二、一键刷新 265+60 库实时 GitHub 星标数据

前置条件：当前机器已完成 `gh auth status` 登录（`gh` CLI 用于调用 GitHub GraphQL API 批量拉取最新 `stargazerCount`、`forkCount`、`watchers`、`pushedAt`、`isArchived`）。

```powershell
# 1. 一键无损刷新 Excel（完整保留 8 张工作表商务配色、微软雅黑、斑马纹、DataBar 色块条、公式与超链接）
uv run --python 3.12 --with openpyxl python 91-Toolbox/refresh_github_radar.py

# 2. 刷新后必须执行 Excel 零空值与零公式错误自检
uv run --python 3.12 --with openpyxl python 91-Toolbox/radar/verify_excel.py
```

---

## 三、新增或重编商务 Excel 交付红线

若需向 `91-Toolbox/` 扩充新方向或重新运行 `91-Toolbox/radar/build_excel.py`：
1. **准入红线**：必须通过 GitHub API 实测核验，剔除已归档（`isArchived == true`）或超过 6 个月无推送的停更库（停更知名库移入 `07_落选与避坑清单` 说明避坑原因）。
2. **表格样式红线**：深蓝商务表头、全局微软雅黑（Microsoft YaHei）、奇偶斑马纹、首行冻结、全列自动筛选、自适应列宽行高、仓库 URL 可点击跳转、星标等关键指标列配 Excel DataBar 数据条与动态公式（如距今未更新天数 `=DATE(...)-N2`），并通过 `verify_excel.py` 校验 **0 空缺必填项、0 `#REF!/#VALUE!/#NAME?` 公式错误**。
