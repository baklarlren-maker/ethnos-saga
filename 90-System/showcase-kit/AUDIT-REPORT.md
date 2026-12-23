# 《族群》（ethnos-saga）三端装修与治理验收自检报告

> 验收时间：`2026-12-23` · 仓库属性：**公开专题库（`baklarlren-maker/ethnos-saga`）**

## 六项核心规范逐条验收清单

| 序号 | 验收红线 | 核验状态 | 实测证据 |
|---:|---|:---:|---|
| **1** | **事实未改动、数据零篡改** | ✅ PASS | 已有 3 篇前沿论文 DOI/指标与 265 库实测 Excel 数据 100% 保留原值，并全部在 `08-Raw/` 补齐只读溯源快照 JSON |
| **2** | **离线与飞书 100% 可读** | ✅ PASS | `06-Publish/feishu/README.md` 与 `01-Canon___dashboard.md` 实测：**0 个 `shields.io` 外链、0 个 `<picture>`、0 个未渲染 Mermaid 代码块**；关系网自动转为 84 行原生 Markdown 速查表；架构图保留 ASCII 降级底座 |
| **3** | **徽章均有可读文字标签** | ✅ PASS | `README.md` / `README.en.md` 顶部 6 枚状态徽章均含完整 `alt` 属性；技术栈矩阵表先行展示纯文字标签，再附带 `alt` 徽章增强，并通过 `scripts/check.py` 强制门禁校验 |
| **4** | **语言与工具徽章零虚构** | ✅ PASS | 仅标注仓内真实存在的文件后缀与工具（`.md` / `.base` / `.canvas` / `.svg` / Python 3.12 `uv` / `.yml` / `.json` / `.xlsx` OpenPyXL / Quartz v4 / `lark-cli`），零虚构语言 |
| **5** | **专题仓未误引个人主页挂件** | ✅ PASS | `ethnos-saga` 零访客计数、零奖杯墙、零打字机滚动条、零对外社交联系方式行；`scripts/check.py` 已将此类挂件纳入自动报错拦截规则 |
| **6** | **三端口径一致 + 多维表格上线** | ✅ PASS | GitHub 首页 Top 10 由 `scripts/build.py` 自动回写；Obsidian `.base` 视图新增「⭐⭐⭐⭐⭐ 五星必读」筛选；飞书新版知识库 44 篇文档同步完成且 **《📊 必读星级与每日更新总表》多维表格** 已成功写入 30 条带星级记录 |

## 自动化测试与门禁实测摘要

- `scripts/build.py`：`entities=19, edges=84, readmes_updated=2`
- `scripts/check.py`：`0 error(s), 0 warning(s)`
- `pytest -q scripts/tests`：`10 passed`（含飞书降级渲染、首页自动索引与 6 项门禁拦截单测）
- `baklarlren-maker/baklarlren-maker` 个人总主页：已通过 `pre_commit_guard.ps1` 隐私门禁并上线，四大公开代表作（`-IP` / `Elon-Musk-AiLongMaSiKe-Intelligence-Vault` / `multidim-space-explorer` / `ethnos-saga`）完整对齐。
