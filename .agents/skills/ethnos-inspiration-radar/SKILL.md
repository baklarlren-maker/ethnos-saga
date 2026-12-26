---
name: ethnos-inspiration-radar
description: >-
  《族群》（暂定名）写作工程专属「前沿科技灵感卡雷达 (Daily Inspiration Radar)」全自动工作流技能。
  当用户或定时自动化触发每日灵感雷达、要求检索过去 24-48 小时 12 大前沿科技领域最新真实突破、
  去重核验链接并生成带 9 类存在故事钩子与防撞梗提醒的灵感卡、周一汇总候选钩子、构建校验并同步 GitHub 与飞书知识库时使用。
---

# ethnos-inspiration-radar · 前沿科技灵感卡雷达 SOP

> **专属项目根目录**：本仓库根目录（Obsidian 同源主库 = Git 仓库 `baklarlren-maker/ethnos-saga`）。
> **执行前必读**：根目录 `AGENTS.md`、`90-System/names.yml`、`90-System/trope-blacklist.md`、`90-System/CONTENT-GOVERNANCE-SOP.md`。

---

## 一、核心目标与质量红线

1. **真实性铁律**：严禁编造任何论文、作者、数据、发布日期或 URL。每一条入库突破必须实测 HTTP 200 可访问，并留存 L1 原始证据快照至 `08-Raw/web-snapshots/YYYY-MM/`。
2. **严格去重**：每次抓取前必须先读取 `00-Inbox/` 下全部 `.md` 文件的 `source_url` 与标题，并核对 `04-Insight/_learning-log.md`，杜绝重复入库或撞题。
3. **星级配额控制**（遵循 `90-System/CONTENT-GOVERNANCE-SOP.md`）：
   - `stars: 5`（⭐⭐⭐⭐⭐）：仅给可直接撼动世界观物理铁律、核心存在机制或全书主线的 S 级突破（控制总占比 ≤ 25%）；
   - `stars: 4`（⭐⭐⭐⭐）：可直接改造成单章强高潮钩子的高质量前沿突破（日常默认主力档位）；
   - `stars: 3`（⭐⭐⭐）：延伸背景或远期伏笔参考。
4. **Windows Python 规范**：本工程所有脚本一律通过 `uv run --python 3.12 --with <依赖> python ...` 执行，禁止裸调 `python`。
5. **隐私防泄漏**：任何写入仓库的公开 Markdown 文件严禁出现本机绝对用户路径（如 `C:\Users\...`）、API Key、飞书 AppID 或 `_private/` 内容，确保通过 `scripts/check.py` 全部 6 项门禁。

---

## 二、覆盖的 12 大前沿科技领域与优先信源

每次巡航覆盖过去 **24–48 小时** 内真实发布的突破（按领域轮换补齐盲区，避免连续多日堆在同一学科）：

| # | 领域 | 推荐稳定信源（优先 HTTP 200 直达） |
|---|---|---|
| 1 | AI 与智能体 | `https://rss.arxiv.org/rss/cs.AI`、`https://rss.arxiv.org/rss/cs.CL` |
| 2 | 人形 / 具身机器人 | `https://rss.arxiv.org/rss/cs.RO` |
| 3 | 航空航天与深空 | `https://rss.arxiv.org/rss/astro-ph.EP`、`https://rss.arxiv.org/rss/astro-ph`、`https://www.nasa.gov/news-release/feed/` |
| 4 | 脑机接口与神经科学 | `https://rss.arxiv.org/rss/q-bio.NC`、`https://news.mit.edu/rss/research` |
| 5 | 密码学与量子计算 | `https://rss.arxiv.org/rss/quant-ph`、`https://rss.arxiv.org/rss/cs.CR` |
| 6 | AI × 数学 | `https://rss.arxiv.org/rss/math.OC`、`https://rss.arxiv.org/rss/math.CO` |
| 7 | AI × 物理 | `https://rss.arxiv.org/rss/physics.bio-ph`、`https://rss.arxiv.org/rss/quant-ph` |
| 8 | AI × 化学 | `https://rss.arxiv.org/rss/physics.chem-ph` |
| 9 | AI × 材料 | `https://rss.arxiv.org/rss/cond-mat.mtrl-sci` |
| 10 | AI × 气象与地球科学 | `https://rss.arxiv.org/rss/physics.ao-ph`、`https://rss.arxiv.org/rss/physics.geo-ph` |
| 11 | AI × 生命科学 | `https://rss.arxiv.org/rss/q-bio.QM`、`https://www.nature.com/nature.rss` |
| 12 | 综合顶刊与权威科技媒体 | `https://www.sciencedaily.com/rss/all.xml`、`https://www.science.org`、`search_web` 交叉检索 |

> **抓取经验**：部分媒体（如 `phys.org`）可能对无头客户端返回 `403`，`nature.com` 偶发 `503`；若直连受阻，优先回溯其原始 `arXiv` / `DOI` 论文页并用 Python `urllib.request`（与 `scripts/ingest.py` 同款探针）实测 HTTP 200 后再选用。

---

## 三、标准 8 步执行流水线

### 步骤 1：收件箱严格去重与日期判定
1. 列出 `00-Inbox/*.md` 并提取已有卡片的 `source_url`、`source_title` 与主题领域；同时读取 `04-Insight/_learning-log.md`。
2. 确认当日日期（`YYYY-MM-DD`）与星期几（决定步骤 4 是否触发周一汇总）。

### 步骤 2：实时检索与全文摘要核验
1. 并发抓取上述 RSS 列表 + `search_web` 检索过去 24–48 小时真实突破。
2. 对初筛的 3–5 个候选，实测打开原页提取**准确标题、作者列表、提交/发布日期、完整摘要与核心量化指标**，确认 HTTP 200 且与已有灵感卡不重复。

### 步骤 3：精选 1–2 张入库并按模板精修
1. 每天精选 **1–2 条**最具科幻设定张力与跨领域互补性的突破，调用 `scripts/ingest.py` 自动完成链接可达性核验（`source_verified: true`）与 `08-Raw/web-snapshots/YYYY-MM/` 原档落盘：
   ```powershell
   uv run --python 3.12 --with pyyaml python scripts/ingest.py `
     --title "<中文精炼标题>" `
     --url "<实测HTTP200链接>" `
     --domains "<领域1,领域2>" `
     --stars 4 `
     --summary "<30秒一句话亮点>" `
     --principle "<通俗原理拆解>" `
     --hooks "<钩子1>|<钩子2>|<钩子3>" `
     --affects "<实体ID逗号分隔，如 EXS-03,TEC-0001>"
   ```
2. 编辑生成的 `00-Inbox/YYYY-MM-DD-<slug>.md`，确保完整包含：
   - 合法 YAML Frontmatter（`type: inspiration`、`title`、`date`、`stars`、`summary`、`domains`、`source_title`、`source_url`、`source_raw`、`source_verified: true`、`affects`、`status: inbox`）；
   - `> 💡 30 秒核心结论卡片`；
   - `## 一句话`；
   - `## 发生了什么（事实，附来源）`（含作者、提交/发表日期、HTTP 200 核验状态、原始快照路径与核心实测事实）；
   - `## 原理讲解（用自己的话）`（拒绝翻译腔与空话，讲清因果机制）；
   - `## 故事钩子 ×3`（**精准绑定《族群》9 类存在 `EXS-01..09`、双世界 `WLD-001/002`、铁律 `TEC-0001/0002` 或 5 位 POV `CHR-0001..0005`**，保留本作独有物理代价）；
   - `## 可能影响的设定`（使用有效 `[[实体ID]]` 双链）；
   - `## 原创性提醒（对照 90-System/trope-blacklist.md）`（逐项点名规避 `A1–A14 / B / C` 中的具体老梗与差异化改造方案）。

### 步骤 4：周一额外触发候选钩子汇总
- 若当天为**星期一**，运行：
  ```powershell
  uv run --python 3.12 --with pyyaml python scripts/ingest.py --weekly-digest
  ```
  自动生成/更新 `03-Outline/weekly/YYYY-Www.md`《本周灵感汇总与候选钩子》。非周一明确跳过并在汇报中说明。

### 步骤 5：构建全库与 6 项门禁零错误校验
```powershell
uv run --python 3.12 --with pyyaml python scripts/build.py
uv run --python 3.12 --with pyyaml python scripts/check.py
```
- 必须确认输出 **`0 error(s)`**（且尽量保持 `0 warning(s)`）；若有报错先修复再进入推送。

### 步骤 6：提交并推送至 GitHub（`baklarlren-maker/ethnos-saga`）
- 仅暂存公开仓库文件（`00-Inbox/`、`08-Raw/web-snapshots/`、`01-Canon/`、`03-Outline/`、`README.md`、`README.en.md` 等），严禁提交 `_private/`。
- 检查 `git status -s` 无误后提交并推送到 `origin main`（定时任务已获作者明示授权推送灵感卡与反链；若涉及手动改动正文仍须遵守 `AGENTS.md` 规则 8 先确认章节为 `final`）。

### 步骤 7：自动同步至飞书新版知识库与星级多维表格
- 若本地 `_private/feishu_map.json` 存在且已配置 `space_id`，运行：
  ```powershell
  uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push
  ```
- 若新机器尚未配置飞书授权或未拷入 `_private/feishu_map.json`，明确提示用户按根目录 `MIGRATION-GUIDE.md` 补齐（切勿重复执行 `feishu_sync.py init` 重建新库），绝不报错中断主流程。

### 步骤 8：简洁结构化汇报
- 汇报今日入库灵感卡（附可点击文件链接）、核心科学突破、3 个《族群》故事钩子，以及去重/周汇总判定/构建校验/GitHub 提交号/飞书同步结果。

---

## 四、定时自动化推荐参数（换机重建用）

- **任务名**：`ethnos-frontier-radar`
- **频率**：每天 `08:30`（本机时区 `Asia/Shanghai`），Cron：`30 8 * * *`
- **工作区**：`<项目根目录>\写作`
- **触发词**：直接要求执行本技能 `ethnos-inspiration-radar`（完整 8 步标准流程）。
