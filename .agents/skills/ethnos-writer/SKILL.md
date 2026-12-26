---
name: ethnos-writer
description: >-
  《族群》（暂定名）写作工程的总工作流技能。当用户在写作主库中投喂链接/文章/视频/截图转灵感卡、
  讨论世界观设定或大纲、撰写/修改章节、中英双语翻译、全局安全改名、构建设定总览与门禁校验、
  周六多平台发布、生成每日震撼或每周认知边界文章、或进行换机迁移校验时使用。
---

# ethnos-writer · 《族群》写作工程总工作流

> **单一真源（SSOT）**：本仓库根目录即 Obsidian 本地库与 Git 仓库 `baklarlren-maker/ethnos-saga`。
> 执行任何动作前先遵守根目录 `AGENTS.md` 与 `90-System/CONTENT-GOVERNANCE-SOP.md`。
> 如需执行每日 08:30「前沿科技灵感卡雷达」全自动巡航，请同时加载同目录专属技能 `.agents/skills/ethnos-inspiration-radar/SKILL.md`。

---

## A. 随手投喂 → 灵感卡（随时）
1. **识别输入**：URL（论文/文章/视频）、截图、纯文本。
   - YouTube 视频优先抓取字幕；B 站等可用 `uv run --python 3.12 --with yt-dlp yt-dlp --write-auto-subs --skip-download <url>`；网页用实测抓取确认正文。
2. **真实性核验**：确认来源真实、日期与关键量化数字准确、链接 HTTP 200 可达；无法核验的标注 `source_verified: false` 并向作者明说，绝不编造。
3. **落盘与双层归档**：优先调用 `scripts/ingest.py`（自动写入 `08-Raw/web-snapshots/YYYY-MM/` 原档快照并生成 `00-Inbox/YYYY-MM-DD-<slug>.md`），随后按 `90-System/templates/inspiration-card.md` 补全：
   - `> 💡 30 秒核心结论卡片` + `## 一句话`
   - `## 发生了什么（事实，附来源）`
   - `## 原理讲解（用自己的话）`
   - `## 故事钩子 ×3`（精准映射 `EXS-01..09`、`TEC-0001/0002`、`WLD-001/002`、`CHR-0001..0005`）
   - `## 可能影响的设定`（有效 `[[实体ID]]` 双链）
   - `## 原创性提醒`（逐条对照 `90-System/trope-blacklist.md` 写明规避与差异化解法）
4. **交付回复**：卡片核心要点 + 3 个故事钩子 + 1 个帮助延展世界观的追问。

## B. 每周连载节奏（周更 1 章，4000–6000 字）
| 日 | 动作 | 产物 |
|---|---|---|
| 周一 | 运行 `scripts/ingest.py --weekly-digest` 汇总本周灵感卡 → 候选钩子；回顾 `03-Outline/foreshadow-ledger.md` | `03-Outline/weekly/YYYY-Www.md` |
| 周二~三 | 与作者 Grill 式逐项敲定章纲决策 | `03-Outline/chapters/ch-XXXX.md` |
| 周三 | **撞梗审查**：逐条对照 `90-System/trope-blacklist.md` 与主流科幻，输出相似点与差异化改造方案 | 章纲末尾附报告 |
| 周四 | 按确认章纲出初稿（作者给定的关键情节/台词原样保留） | `02-Manuscript/zh/vol-XX/ch-XXXX.md`（`status: draft`） |
| 周五 | 作者定稿 → `scripts/lint_style.py` 风格体检 → 英译（术语以 `90-System/names.yml` en 为准）→ 校对 | `zh/` 与 `en/` 均为 `status: final` |
| 周六 | `scripts/publish.py --chapter ch-XXXX` 生成多平台发布包并分发 | 见 D |

## C. 正史设定、全局改名与构建校验
- **新增实体**：复制 `90-System/templates/<type>.md` → `01-Canon/<dir>/<ID>.md`，ID 取该类最大号 +1（ID 永不改不复用）；立即在 `90-System/names.yml` 登记 `zh` / `en`。
- **全局改名（禁止手工全局替换）**：
  ```powershell
  # 先预览影响范围
  uv run --python 3.12 --with pyyaml python scripts/rename.py <ID|WORK_NAME> --zh 新名 --en NewName
  # 确认后正式应用（常用词加 --no-plain）
  uv run --python 3.12 --with pyyaml python scripts/rename.py <ID|WORK_NAME> --zh 新名 --en NewName --apply
  ```
- **改完必构建与 6 项门禁校验**：
  ```powershell
  uv run --python 3.12 --with pyyaml python scripts/build.py
  uv run --python 3.12 --with pyyaml python scripts/check.py
  ```
  必须达到 **`0 error(s)`** 才可提交推送。
- **设定修订记录**：裁定设定冲突后记入 `90-System/retcon-log.md`。

## D. 周六多平台发布与飞书同步
```powershell
uv run --python 3.12 --with pyyaml --with requests --with markdown python scripts/publish.py --chapter ch-XXXX --targets packs,wechat,feishu
```
- **GitHub**：提交 + 推送 + tag `YYYY-Www` + Release（正文写操作须先告知作者并确认 `status: final`）。
- **飞书新版知识库**：`uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push`（自动降级排版并同步 📊 必读星级多维表格，覆盖同一文档链接不变）；评论回流用 `scripts/feishu_sync.py comments --to-github`。
- **微信公众号 / 网文 / 海外 / 视觉卡**：产物统一输出到 `06-Publish/<ch>/`（不入公开库）。
- **签约独家延迟开关**：将 `90-System/publish.yml` 中 `github_delay_weeks` 设为 N 周即可自动延迟 GitHub 公开。

## E. 三条定时前沿栏目与自动化
1. **每日震撼（07:30，`ethnos-daily-wonder`）**：规则见 `04-Insight/PROMPTS.md`；读 `04-Insight/_learning-log.md` 去重 → 写入 `04-Insight/daily-wonder/` + `08-Raw/` 溯源 → 追加记录 → build/check → GitHub + 飞书同步。
2. **前沿科技灵感卡雷达（08:30，`ethnos-frontier-radar`）**：按 `.agents/skills/ethnos-inspiration-radar/SKILL.md` 执行 8 步标准流程。
3. **每周认知边界（周日 08:00，`ethnos-weekly-frontier`）**：规则见 `04-Insight/PROMPTS.md`；动态调整学习难度 → 写入 `04-Insight/frontier-weekly/` + `08-Raw/` 溯源 → 追加记录 → build/check → GitHub + 飞书同步。

## F. 质量与安全红线
- 绝不复制 `_private/legacy-feishu/` 旧文本进公开内容；`_private/` 与 `.env` 永不提交公开仓库。
- 科技来源必须真实可访问；数字、作者、日期不编造。
- 所有公开 Markdown 文件禁止包含本机私人绝对路径或凭据字符串。
- 所有 Python 命令统一使用 `uv run --python 3.12 --with <依赖> python ...`。
- 回复简洁、结构化、简体中文，结论先行；引用本地文件附可点击链接。
