---
name: ethnos-bootstrap
description: 《族群》（ethnos-saga）跨电脑迁移、新机器环境自检、Obsidian 库自动挂载、飞书与 GitHub 连通性核验及新窗口无缝接管技能。当用户在新电脑（如台式机）首次打开本专项文件夹、说“接管项目”“换机初始化”“检查环境”或对齐工作状态时激活。
---

# ethnos-bootstrap · 跨电脑（手提 → 台式机）无缝接管与自检技能

> **目标**：让任意新电脑上的新 Antigravity 窗口，在打开本专项文件夹后的 3 分钟内自动完成环境体检、Obsidian 库挂载、权限核验与创作进度加载，达到与原开发窗口 100% 一致的产出水平。

---

## 标准接管 5 步流

### 第 1 步：静默加载项目上下文（绝不问重复问题）
按顺序读取以下 6 个文件，立即掌握全库状态与规则：
1. `AGENTS.md`（总规则与红线）
2. `MIGRATION-GUIDE.md`（跨机结构说明）
3. `01-Canon/_dashboard.md`（正史实体与关系网实时统计）
4. `03-Outline/master-arc.md` & `03-Outline/vol-01.md`（五卷总纲与当前卷纲）
5. `02-Manuscript/zh/_toc.md`（已写章节清单）

### 第 2 步：运行一键环境自检与 Obsidian 自动挂载
在当前工作区根目录执行：
```powershell
uv run --python 3.12 --with pyyaml python scripts/bootstrap_new_machine.py --setup-obsidian
```
脚本会自动核验并完成：
- `AGENTS.md`、`.agents/skills/`、`90-System/names.yml` 核心文件完整性；
- `git`、`uv`、`gh` 登录态、`lark-cli` 安装与登录态；
- `_private/feishu_map.json`（飞书新版知识库 44+ 篇文档与多维表格绑定映射）是否随文件夹拷齐；
- `.obsidian/plugins/` 4 个核心社区插件（`obsidian-git`、`templater-obsidian`、`obsidian-linter`、`obsidian-excalidraw-plugin`）是否就位，缺失时自动从 GitHub Releases 下载补齐；
- 安全备份并向本机 `%APPDATA%/Obsidian/obsidian.json` 注册当前文件夹为独立 Vault（绝不覆盖用户其他已有库）；
- 执行 `scripts/build.py` 与 `scripts/check.py` 验证 `0 error(s), 0 warning(s)`。

### 第 3 步：按需引导缺失登录（只提示缺的项）
- 若 `gh` 未登录：引导用户在终端执行 `gh auth login`（选 GitHub.com → HTTPS → 浏览器扫码）。
- 若 `lark-cli` 未安装或未登录：
  - 未安装：`npm.cmd install -g @larksuite/cli`
  - 未登录：引导用户执行 `lark-cli config init` 与 `lark-cli auth login --recommend`（凭据存于新电脑系统钥匙串，不入库）。
- 若 `_private/feishu_map.json` 缺失（例如用户只用了 `git clone` 而未拷整个文件夹）：**提醒用户先不要运行 `feishu_sync.py init`**，直接从旧电脑把 `_private/` 整个文件夹复制到当前目录即可无缝复用原有飞书知识库与多维表格，避免重复建库。

### 第 4 步：定时任务「单机原则」确认
检查 `04-Insight/PROMPTS.md` 中的 3 个后台定时任务：
1. `ethnos-daily-wonder`（每日 `07:30 Asia/Shanghai`）
2. `ethnos-weekly-frontier`（每周日 `08:00 Asia/Shanghai`）
3. `ethnos-frontier-radar`（每日 `08:30 Asia/Shanghai` + 周一自动汇总）

**必须向用户确认**：是否把本台新电脑（如台式机）作为主力定时运行机？
- 若是：使用内置 `automation` 技能按 `04-Insight/PROMPTS.md` 精确配置上述 3 个定时任务，并**提醒用户关闭旧手提电脑上的同名定时任务**，防止双机重复推送。
- 若否：保持旧机运行，本机仅作日常交互写作与手动同步。

### 第 5 步：交付简明接管报告
用**简洁表格**向用户汇报：
1. 环境体检结果（Git / GitHub / Obsidian / 飞书知识库与多维表格 / 校验门禁）；
2. 当前创作进度（例如：19 正史实体 × 84 关系边、第一卷 40 章卷纲已定稿、当前章节数）；
3. 询问下一步直接进入 **命名与商标定名专场**、**正文章节写作**，还是 **投喂前沿资讯转灵感卡**。
