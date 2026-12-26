---
type: governance
title: "《族群》跨电脑零衰减迁移与开箱落地指南"
date: "2026-12-26"
stars: 5
summary: "把本文件夹拷入任意新电脑并用 Antigravity 打开，5 分钟恢复 5 大专项技能、固定落盘规范、飞书/GitHub 同步与 3 大定时任务。"
source_raw: "08-Raw/README.md"
status: canon
---
# 💻 《族群》（ethnos-saga）跨电脑零衰减迁移与开箱落地指南

> **设计目标**：本文件夹已封装为**100% 自包含专项工程**。无论是从手提电脑迁移到台式机，还是未来换任何新设备，只要把本文件夹整体拷过去并在 Antigravity 中打开，新窗口会自动加载根目录 `AGENTS.md` 与 `.agents/skills/` 下的 **5 大专项 `SKILL.md`**，输出质量、文风护栏与文件存入位置与原电脑完全一致。

---

## 一、1 分钟看懂本文件夹里装了什么（核心资产与能力全景）

### 1.1 自动生效的 1 份主规则 + 5 大内置专项技能（随夹自包含）

Antigravity 打开本文件夹后，无需手工安装全局技能，即可按优先级 #1 自动识别以下模块：

| 模块路径 | 类型 | 负责什么能力 | 稳定写入哪个目录 |
|---|---|---|---|
| [`AGENTS.md`](../AGENTS.md) | 常驻主规则 | 锁定单一真源、简体中文高密度文风、禁 AI 腔、实测 URL 红线、`uv run` 铁律与全库落盘路由表 | 全局生效 |
| `.agents/skills/ethnos-writer/SKILL.md` | 核心写作技能 | 世界观设定新增/修订、`rename.py` 一键改名、每周章纲 Grill 共创、`trope-blacklist.md` 撞梗排查、中英双语 4000–6000 字连载正文与去 AI 腔体检 | `01-Canon/` · `03-Outline/` · `02-Manuscript/zh&en/` |
| `.agents/skills/ethnos-frontier-insight/SKILL.md` | 前沿洞察技能 | 外部链接/论文/视频核验转**灵感卡**、每日 07:30 **「每日震撼」**、每周日 08:00 **「每周认知边界」**深度文及 `08-Raw/` 原始证据存证 | `08-Raw/` · `00-Inbox/` · `04-Insight/` |
| `.agents/skills/ethnos-omnipublish/SKILL.md` | 四端分发技能 | 周六一键生成 15+ 平台发布包（起点/番茄/晋江/公众号 inline HTML/小红书 6 联卡/60s 视频脚本/Royal Road 等）+ 飞书新知识库降级与星级多维表格同步 | `06-Publish/` · 飞书知识库 · GitHub |
| `.agents/skills/ethnos-toolbox-radar/SKILL.md` | 开源宝库技能 | 265 个实测活跃写作共创开源库（27 方向）零显卡选型与 GraphQL 实时星标 Excel 刷新 | `91-Toolbox/` |
| `.agents/skills/ethnos-portable-bootstrap/SKILL.md` | 跨机接管技能 | 新电脑首次打开一键环境体检、构建门禁验证、路径自适应挂载 3 大后台定时任务 | `scripts/bootstrap_check.py` |

### 1.2 第一次查看本工程，建议按这 4 步快速浏览
1. **看全局门面与架构**：打开根目录 [`README.md`](../README.md)（或直接在 Obsidian 中把本文件夹作为仓库打开，点开 `00-写作总控台.canvas` 可视化白板）。
2. **看小说核心骨架**：依次读 [`03-Outline/master-arc.md`](../03-Outline/master-arc.md)（五卷史诗总纲）→ [`03-Outline/vol-01.md`](../03-Outline/vol-01.md)（第一卷 40 章多线 POV 卷纲）→ [`01-Canon/_dashboard.md`](../01-Canon/_dashboard.md)（19 实体与 84 条关系自动总览）。
3. **看前沿洞察与灵感收件箱**：打开 [`04-Insight/daily-wonder/`](../04-Insight/daily-wonder/)（每日震撼）、[`04-Insight/frontier-weekly/`](../04-Insight/frontier-weekly/)（每周认知边界）与 [`00-Inbox/`](../00-Inbox/)（前沿科技灵感卡）。
4. **看日常操作与商业战略**：打开 [`90-System/OPERATIONS-GUIDE.md`](OPERATIONS-GUIDE.md)（周一至周六闭环操作速查、商标保护与平台签约两阶段策略）与 [`91-Toolbox/README.md`](../91-Toolbox/README.md)（265 库开源工具宝典）。

---

## 二、从手提电脑迁移到新台式机：3 步标准操作流程

### 第 1 步：整夹拷贝到台式机的工作目录（推荐整夹复制！）
- 将手提电脑上的整个 `写作` 文件夹完整复制（U 盘 / 局域网共享 / 移动硬盘）到台式机的 Antigravity 工作存放目录中（例如 `D:\Antigravity的项目工作存放文件夹\写作`，放其他盘符路径也完全支持，脚本会自动识别新路径）。
- **为什么强烈建议“整夹拷贝”而不只是 `git clone`？**
  - 因为 `_private/` 目录（含飞书新版知识库 41+ 篇文档映射表 `_private/feishu_map.json` 与旧版参考资料）和 `.env` 为保护隐私已被 `.gitignore` 排除在公开 GitHub 之外。**整夹拷贝能把 `_private/feishu_map.json` 一并带过去**，在台式机无需重新建库就能原地无缝更新同一座飞书知识库与多维表格！

### 第 2 步：确认台式机具备基础轻量工具（一次性）
1. **必装（核心构建与门禁只需这 2 个）**：
   - `Git`（Windows 版 Git）
   - `uv`（内置管理 Python 3.12 与所有脚本依赖，无需手工装 Python）：若台式机未安装，在 PowerShell 运行：
     ```powershell
     powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
     ```
2. **按需登录（仅推送 GitHub / 同步飞书时用到）**：
   - **GitHub CLI (`gh`)**：运行 `gh auth login` 登录 `baklarlren-maker`（用于 Git 推送及刷新 265 库实时星标）。
   - **飞书 CLI (`lark-cli`)**：若需在台式机同步飞书知识库，运行 `npm i -g @larksuite/cli` 后执行 `lark-cli auth login --recommend` 扫码登录。
   - **Obsidian（可选，本地可视化阅读与双链图谱）**：安装 Obsidian 后选择 **“打开本地仓库（Open folder as vault）”** → 指向台式机上的本文件夹即可直接启用预置好的 5 色关系图谱与 `.base` 星级数据库视图。

### 第 3 步：在台式机打开 Antigravity 并发送「新机接管提示词」
1. 打开台式机上的 **Antigravity**，点击 **Open Folder / 打开文件夹**，直接选择你刚放好的 `写作` 文件夹，新建一个专属聊天窗口。
2. 将下方第三节的 **《台式机首次接管初始化提示词》** 完整复制发给它即可。

> ⚠️ **双机协同防冲突小贴士**：
> 1. **日常双机切换**：在台式机开写前先 `git pull`，写完收工后 `git push`；回手提电脑同理，始终保持单一真源同步。
> 2. **定时任务只开一台主力机**：3 个后台定时任务（每日 07:30 每日震撼、08:30 灵感雷达、周日 08:00 每周认知边界）建议**只在常开的主力机（如台式机）上点击 Enable 开启**，同时把另一台电脑 Automations 面板里的同名任务关掉，避免两台电脑同一时刻重复触发推送。

---

## 三、复制给台式机 Antigravity 的「首次接管初始化提示词」

> 把括号里的路径确认/改成你台式机实际存放本文件夹的路径后，整段复制发给台式机新开的 Antigravity 窗口：

```text
这是我从手提电脑完整迁移过来的《族群》（ethnos-saga）科幻写作与前沿科技洞察专项工程文件夹，在当前这台台式机上的位置是：
D:\Antigravity的项目工作存放文件夹\写作

请你作为本专项工程的常驻主控窗口，立即按以下要求完成跨机无缝接管：
1. 先完整读取本文件夹根目录下的 AGENTS.md，以及 .agents/skills/ 目录下的全部 5 个专项 SKILL.md（ethnos-writer、ethnos-frontier-insight、ethnos-omnipublish、ethnos-toolbox-radar、ethnos-portable-bootstrap），严格锁定本工程的文风红线、真实信源核验规则、Windows 下强制使用 `uv run --python 3.12` 的执行规范，以及每类产出的固定存入目录。
2. 按照 ethnos-portable-bootstrap 技能流程，在工作区依次运行：
   - `uv run --python 3.12 --with pyyaml python scripts/bootstrap_check.py`（全链路环境与外部工具体检）
   - `uv run --python 3.12 --with pyyaml python scripts/build.py`
   - `uv run --python 3.12 --with pyyaml python scripts/check.py`
   - `uv run --python 3.12 --with pyyaml --with pytest --with markdown python -m pytest scripts/tests -q`
3. 如果我还需要在本台式机挂载《族群》的 3 个定时自动化任务（每日震撼 07:30、前沿科技灵感雷达 08:30、每周认知边界 周日 08:00），请运行 `uv run --python 3.12 python scripts/install_automations.py --install --overwrite` 按当前台式机真实路径生成配置，并在回复中弹出 3 张定时任务开关卡片供我决定是否在本机启用。
4. 最后用一张简洁清晰的状态表向我汇报：当前工作区绑定路径、5 大技能就绪状态、全库门禁与单测结果、GitHub/飞书登录状态，以及我接下来可以直接对你下达的常用创作指令清单。未经我确认前不要执行 git push。
```

---

## 四、接管完成后，日常在专属窗口直接说这些话即可稳定产出并自动归档

| 你想做的事 | 直接在聊天框里怎么说 | 自动激活的仓内技能 & 稳定存入路径 |
|---|---|---|
| **投喂链接/论文/视频转灵感卡** | `把这个链接转成灵感卡：https://...` | `ethnos-frontier-insight` → `08-Raw/web-snapshots/` + `00-Inbox/YYYY-MM-DD-<slug>.md` |
| **汇总本周候选剧情钩子** | `汇总本周灵感卡候选钩子` | `ethnos-writer` → `03-Outline/weekly/YYYY-Www.md` |
| **讨论并敲定新章节大纲** | `按第一卷卷纲，和我共创第 1 章 ch-0001 章纲并做撞梗检查` | `ethnos-writer` → `03-Outline/chapters/ch-0001.md`（附撞梗报告） |
| **撰写章节初稿 / 英译定稿** | `按确认的 ch-0001 章纲写中文初稿` / `ch-0001 定稿并出英文版` | `ethnos-writer` → `02-Manuscript/zh/vol-01/ch-0001.md` & `en/vol-01/ch-0001.md` |
| **新增设定或全局改名** | `给 EXS-02 正式改名为……（先预览）` | `ethnos-writer` (`rename.py`) → `90-System/names.yml` + 全库联动更新 |
| **写今日「每日震撼」文章** | `写一篇今天的每日震撼` | `ethnos-frontier-insight` → `04-Insight/daily-wonder/YYYY-MM-DD-<slug>.md` |
| **写本周「每周认知边界」** | `写本周的每周认知边界深度文` | `ethnos-frontier-insight` → `04-Insight/frontier-weekly/YYYY-Www-<slug>.md` |
| **周六生成 15+ 平台发布包** | `生成 ch-0001 全平台发布包并同步飞书` | `ethnos-omnipublish` → `06-Publish/ch-0001/` + 飞书新知识库与多维表格 |
| **查写作开源工具 / 刷星标** | `刷新 265 库 GitHub 宝库 Excel 最新星标` | `ethnos-toolbox-radar` → `91-Toolbox/GitHub宝库_写作共创全链路.xlsx` |
