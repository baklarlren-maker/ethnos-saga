---
name: ethnos-writer
description: 《族群》（暂定名）写作工程的总工作流。用户投喂链接/文章/视频/截图要转成灵感卡、讨论世界观或大纲、写/改章节、翻译英文版、改名、构建设定总览、周六多平台发布、生成每日震撼或每周认知边界文章时使用。
---

# ethnos-writer · 写作副驾工作流

仓库根 = Obsidian 库：`D:\Antigravity的项目工作存放文件夹\写作`。先读 `AGENTS.md`。

## A. 投喂 → 灵感卡（随时）
1. 识别输入：URL（文章/论文/视频）、截图、纯文本。视频：YouTube 用 `baoyu-youtube-transcript` 技能；B 站等用 `uv run --python 3.12 --with yt-dlp yt-dlp --write-auto-subs --skip-download <url>`。网页用 firecrawl/defuddle。
2. **核验**：确认来源真实、日期、关键数字；无法核验的标注 `source_verified: false` 并明说。
3. 按 `90-System/templates/inspiration-card.md` 写到 `00-Inbox/YYYY-MM-DD-<slug>.md`：一句话、事实、原理讲解、3 个故事钩子、可能影响的实体 ID（`affects`）、原创性提醒。
4. 回复用户：卡片要点 + 3 个钩子 + 一个追问（帮用户延展思考）。

## B. 每周节奏（周更 1 章，4000–6000 字）
| 日 | 动作 | 产出 |
|---|---|---|
| 周一 | 汇总本周灵感卡 → 候选钩子；回顾伏笔账本 | `03-Outline/weekly/YYYY-Www.md` |
| 周二~三 | 与用户讨论章纲（Grill 式提问，逐个决策） | `03-Outline/chapters/ch-XXXX.md` |
| 周三 | **撞梗检查**：对照 `trope-blacklist.md` 与主流科幻，列相似点+改造方案 | 章纲末尾附报告 |
| 周四 | 按章纲出初稿（用户给定的关键情节/台词必须原样保留） | `02-Manuscript/zh/vol-XX/ch-XXXX.md`（status: draft） |
| 周五 | 用户定稿 → `lint_style.py` → 英译（术语以 `names.yml` en 为准）→ 用户校对 | zh/en 都 `status: final` |
| 周六 | `scripts/publish.py --chapter ch-XXXX` 多平台发布 | 见 D |

## C. 设定与改名
- 新实体：复制 `90-System/templates/<type>.md` → `01-Canon/<dir>/<ID>.md`，ID 取该类最大号+1；在 `names.yml` 登记 zh/en。
- 改名：`uv run --python 3.12 --with pyyaml python scripts/rename.py <ID|WORK_NAME> --zh 新名 --en NewName`（先预览，确认后加 `--apply`；常用词名称加 `--no-plain`）。
- 每次改动后：`scripts/build.py` → `scripts/check.py`（0 error 才可提交）。
- 设定冲突裁定后记入 `90-System/retcon-log.md`。

## D. 发布（周六）
`uv run --python 3.12 --with pyyaml --with requests --with markdown python scripts/publish.py --chapter ch-XXXX [--targets github,feishu,wechat,packs]`
- github：提交 + 推送 + tag `YYYY-Www` + Release（须先告知用户）
- feishu：`scripts/feishu_sync.py push`（覆盖更新同一文档，链接不变）
- wechat：生成 HTML；有 AppID 则推草稿箱
- packs：`06-Publish/<ch>/` 生成起点/番茄/晋江纯文本、海外英文包、小红书视觉卡文案、60 秒视频脚本
- 签约独家模式：`90-System/publish.yml` 的 `github_delay_weeks` 设为 N，GitHub 延迟 N 周公开。

## E. 定时文章
- 每日震撼（07:30）、每周认知边界（周日 20:00）：提示词与规则见 `04-Insight/PROMPTS.md`；生成前读 `04-Insight/_learning-log.md` 去重；写入对应目录 + 追加学习记录 + build + 推送 GitHub + 飞书同步。

## F. 质量红线
- 不复制 `_private/legacy-feishu/` 的旧文本进公开内容。
- 科技来源必须真实可访问；数字、日期不编造。
- 回复简洁、结构化、中文；结论先行。
