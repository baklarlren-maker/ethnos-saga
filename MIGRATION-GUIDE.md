---
type: guide
title: "《族群》专项文件夹落地导览与跨电脑（手提 → 台式机）无缝迁移指南"
date: "2026-12-26"
stars: 5
summary: "一文看懂本专项文件夹完整能力、内置三技能自动生效机制、手提电脑迁往台式机 3 步实操，以及发给台式机 Antigravity 的一键接管提示词。"
status: canon
---
# 🚀 专项文件夹落地导览与跨电脑（手提 → 台式机）无缝迁移指南

> **设计目标**：把这个 `写作` 文件夹完整拷到任何一台新电脑，在新电脑的 Antigravity 里打开它，新窗口就能自动继承本机积累的**全部世界观正史、大纲、规则、工作流技能、脚本与四端同步能力**，稳定产出完全一致的高水准内容。

---

## 一、这个专项文件夹里已经装好了什么？

你不需要记住任何零散配置——所有项目资产、规则和 AI 能力都已经**打包封装在当前文件夹内部**：

| 模块 / 文件 | 作用说明 | 新电脑是否自动生效 |
|---|---|:---:|
| `AGENTS.md` | 本专项项目总宪法（中英口径、单一真源、三层分流、6 项门禁、Windows `uv` 规范、防串项目隔离） | ✅ 打开文件夹即自动加载 |
| `.agents/skills/ethnos-writer/SKILL.md` | **写作与多端发布总控技能**（投喂灵感卡、每周连载节奏、撞梗核查、全局改名、四端同步） | ✅ Antigravity 自动发现 |
| `.agents/skills/ethnos-inspiration-radar/SKILL.md` | **前沿科技灵感卡雷达技能**（每日 08:30 巡航 12 大前沿域 24–48h 突破、HTTP 核验、9 类存在钩子、周一汇总、四端同步） | ✅ Antigravity 自动发现 |
| `.agents/skills/ethnos-bootstrap/SKILL.md` | **新电脑一键接管与环境自检技能**（台式机首次打开时自动引导校验与挂载） | ✅ Antigravity 自动发现 |
| `scripts/bootstrap_new_machine.py` | 一键体检脚本（检查 Git / `gh` / `lark-cli` / 飞书映射 / 自动补齐 Obsidian 4 插件并注册库） | ✅ 终端一行命令即跑 |
| `01-Canon/` · `03-Outline/` · `02-Manuscript/` | 19 个正史实体 × 84 关系边、五卷总纲、第一卷 40 章多线 POV 卷纲、中英双语正文区 | ✅ 完整随包带走 |
| `08-Raw/` · `04-Insight/` · `00-Inbox/` · `91-Toolbox/` | 只读证据快照层、每日震撼/每周认知边界（含 `PROMPTS.md` 定时配置）、灵感卡、265 库实测 Excel | ✅ 完整随包带走 |
| `90-System/` | 名称唯一注册表 `names.yml`、内容治理 SOP、五阶星级阅读路线图、反套路黑名单与全套模板 | ✅ 完整随包带走 |
| `_private/`（本地私密区，不推 GitHub） | 飞书 44 篇文档与多维表格绑定映射 `feishu_map.json`、旧版飞书只读参考 `legacy-feishu/` | ⚠️ 整包拷贝文件夹即带走 |

---

## 二、手提电脑 → 台式机：3 步最省事迁移法

### 第 1 步：把整个 `写作` 文件夹完整拷到台式机（最推荐）
- 用移动硬盘 / U 盘 / 局域网共享，把你手提电脑上的整个 `写作` 文件夹（包含里面的隐藏文件夹 `.git`、`.agents`、`.obsidian` 以及私密目录 `_private`）原封不动复制到台式机的工作目录下（例如同样放在 `D:\Antigravity的项目工作存放文件夹\写作`）。
- **为什么强烈建议整包拷贝而不是只用 `git clone`？**
  - 整包拷贝会顺带把 `_private/feishu_map.json`（飞书新版知识库与《📊 必读星级与每日更新总表》多维表格的精准绑定关系）和 `.obsidian/plugins/` 4 个插件一起带过去，台式机**不用重建飞书库**、直接覆盖更新原有链接！
  - 如果你确实是先用 `git clone https://github.com/baklarlren-maker/ethnos-saga.git 写作` 拉下来的，只需要再单独把手提电脑的 `_private/` 文件夹复制进台式机的 `写作/` 里即可。

### 第 2 步：确认台式机基础底座（缺啥补啥，一次搞定）
台式机上准备好这几个通用工具即可：
1. **Git** + **GitHub CLI (`gh`)**（首次执行一次 `gh auth login` 浏览器授权）；
2. **`uv`**（Python 3.12 环境自动托管，不裸调 `python`）；
3. **Node.js + 飞书官方 CLI**：`npm.cmd install -g @larksuite/cli`，首次在新电脑登录一次 `lark-cli auth login --recommend`（登录凭据保存在新电脑系统钥匙串里）；
4. **Obsidian 桌面版**（装好后不需要手动配置插件，第 3 步的脚本会自动帮你注册库并补齐插件）。

### 第 3 步：打开台式机 Antigravity 新窗口，粘贴下方提示词
在台式机打开 Antigravity → 打开（Open Folder）这个 `写作` 文件夹 → 新开一个专项对话窗口，把下面第 4 节的提示词直接粘贴发给它即可！

---

## 三、⚠️ 换机必看防踩坑（早间 3 个定时任务「单机原则」）

本项目配有 3 个后台定时任务（完整提示词与 Cron 均已存入 `04-Insight/PROMPTS.md`）：
- `07:30` 每日震撼（`ethnos-daily-wonder`）
- 周日 `08:00` 每周认知边界（`ethnos-weekly-frontier`）
- `08:30` 前沿科技灵感雷达 + 周一汇总（`ethnos-frontier-radar`）

> **重要提醒**：后台定时任务绑定在单台电脑的 Antigravity 上。如果你打算以后主要让**台式机**常开运行定时发文，请让台式机 Antigravity 帮你开启这 3 个定时任务后，**顺手把手提电脑 Antigravity 里的同名 3 个定时任务关闭**，避免两台电脑每天早上同时重复发文。

---

## 四、📋 发给台式机 Antigravity 新窗口的「一键接管提示词」

把下面一整段直接复制发给台式机的新聊天窗口（如果你在台式机放的路径不同，只改第一行括号里的路径即可）：

```text
你好！这是我从手提电脑完整迁移过来的《族群》（ethnos-saga）全球共创科幻写作专项工程，本地专属文件夹位置在：【D:\Antigravity的项目工作存放文件夹\写作】（请先确认当前工作区已指向该目录）。

本文件夹内已经封装了全套项目总规则（AGENTS.md）、三套核心技能（.agents/skills/ethnos-writer/SKILL.md、.agents/skills/ethnos-inspiration-radar/SKILL.md 与 .agents/skills/ethnos-bootstrap/SKILL.md）、脚本与最新正史大纲。请你现在按以下步骤完成新电脑无缝接管，确保后续在这个窗口里的输出水准、目录归档、门禁校验与四端同步与我原手提电脑保持 100% 一致：

1. 先阅读根目录的 AGENTS.md、MIGRATION-GUIDE.md 以及 .agents/skills/ 下的三套 SKILL.md（ethnos-bootstrap、ethnos-writer、ethnos-inspiration-radar），严格锁定本专项文件夹边界，不混入任何其他项目内容。
2. 阅读 01-Canon/_dashboard.md、03-Outline/master-arc.md、03-Outline/vol-01.md 和 02-Manuscript/zh/_toc.md，对齐当前已经完成的全部世界观与大纲进度。
3. 运行一键体检与 Obsidian 挂载脚本：
   uv run --python 3.12 --with pyyaml python scripts/bootstrap_new_machine.py --setup-obsidian
4. 把体检结果用一张简明表格发给我：如果 GitHub CLI (gh) 或飞书 lark-cli 在这台台式机上还没登录，只告诉我缺失那一步的登录命令；千万不要重复执行 feishu_sync.py init 重建飞书库（我要继续沿用 _private/feishu_map.json 里的原飞书知识库和星级多维表格）。
5. 问我是否要把这台台式机设为 04-Insight/PROMPTS.md 中 3 个定时任务的主力运行机（提醒我同步关闭旧手提电脑的同名任务防重发）。
6. 全部就绪后，用简洁大白话汇报当前创作进度，等我指令直接继续推进（定正式书名/人名，或动笔写第 1 章）。
```
