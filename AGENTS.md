# AGENTS.md · 《族群》（ethnos-saga）全自包含写作工程规则（跨机随仓生效）

> 本文件位于工作区根目录（`<WORKSPACE_ROOT>`），在任何电脑的 Antigravity 打开本文件夹时均以最高优先级自动加载，无需依赖旧电脑的全局个人配置即可保证一致的输出水准与归档路径。

## 1. 单一真源（SSOT）与路径无关原则
- **唯一主库**：当前工作区根目录（同时为本地 Obsidian 库与 Git 仓库 `baklarlren-maker/ethnos-saga`）是唯一事实源。所有脚本通过 `scripts/common.py` 动态解析相对根目录，**严禁在文档或脚本中写死特定电脑盘符或个人用户目录**。
- **单向发布**：GitHub Pages（Quartz 阅读站）、飞书新版知识库与多维表格、微信公众号、起点/番茄/晋江、Royal Road 等仅作单向发布目标，**严禁在发布端直接改稿**。
- **多项目严格隔离**：本工作区仅服务《族群》写作与前沿科技洞察工程，**严禁混入任何其他历史项目的术语、路径或数据**；未经允许不在工作区外额外备份文件。

## 2. 确定性输出与固定落盘路由表（稳定存入铁律）
所有产出必须严格存入以下对应相对目录，并遵守对应模板与 YAML Frontmatter 门禁：

| 任务类型 | 唯一固定落盘路径（相对于工作区根） | 必用模板 / 脚本 | 必填门禁字段 |
|---|---|---|---|
| **原始证据快照（L1）** | `08-Raw/papers/YYYY-MM-DD-<slug>.json` 或 `08-Raw/web-snapshots/YYYY-MM/YYYY-MM-DD-<slug>.json` | `scripts/ingest.py` 或手工 JSON | `captured_at`, `source_url`, `source_verified` |
| **前沿科技灵感卡** | `00-Inbox/YYYY-MM-DD-<slug>.md` | `90-System/templates/inspiration-card.md` | `stars` (3–5), `summary`, `source_url`, `source_raw`, `affects`, `status` |
| **正史设定实体** | `01-Canon/<category>/<ID>.md`（如 `CHR-0001.md`） | `90-System/templates/<type>.md` + `90-System/names.yml` | `id`（与文件名一致）, `type`, `stars`, `status`, `relations` |
| **主线/卷纲/章纲/周汇总** | `03-Outline/master-arc.md`、`vol-XX.md`、`chapters/ch-XXXX.md`、`weekly/YYYY-Www.md` | `scripts/ingest.py --weekly-digest` | `title`, `date`/`week`, `stars`, `summary` |
| **中文连载正文** | `02-Manuscript/zh/vol-XX/ch-XXXX.md`（4000–6000 字） | `90-System/templates/chapter.md` | `id`, `title`, `volume`, `status` (`draft`/`final`/`published`), `pov`, `entities` |
| **英文同步正文** | `02-Manuscript/en/vol-XX/ch-XXXX.md`（意译，专名对齐 `names.yml`） | 同上英文结构 | 中文为 `final`/`published` 时英文版必须齐备 |
| **每日震撼专栏** | `04-Insight/daily-wonder/YYYY-MM-DD-<slug>.md` + 追加 `04-Insight/_learning-log.md` | `90-System/templates/daily-wonder.md` | `title`, `date`, `stars` (3–5), `summary`, `sources`, `source_raw`, `status` |
| **每周认知边界专栏** | `04-Insight/frontier-weekly/YYYY-Www-<slug>.md` + 追加 `04-Insight/_learning-log.md` | `90-System/templates/frontier-weekly.md` | `title`, `date`, `week`, `difficulty` (1–5), `stars` (3–5), `summary`, `sources`, `source_raw`, `status` |
| **多平台分发产物** | `06-Publish/<ch-XXXX>/`（`.gitignore` 忽略，本地生成） | `scripts/publish.py` | 自动输出 `MANIFEST.json` 与 15+ 平台文件 |
| **私密配置与映射** | `_private/` 与 `.env`（**永不提交 Git、永不公开发布**） | `_private/feishu_map.json` | 旧版《族群》导出仅作参考，**严禁复制进公开正文** |

## 3. 语言风格、数据真实性与交付红线
- **表达风格**：默认使用**简洁、结构化、高信息密度的简体中文**，结论先行、步骤清晰；专业术语与命令保留英文原名。涉及长文、完整代码或方案时，**严禁使用“其余略 / TODO / 占位符”截断省略**。
- **真实性红线**：科技灵感、论文 DOI/arXiv、新闻链接、GitHub 星标/推送日期等外部数据**必须用工具实测 HTTP/API 抓取核验**，严禁编造或估算；受限无法核验时必须明确说明并标注 `source_verified: false`。
- **原创与去 AI 腔红线**：写章纲和正文前必查 `90-System/trope-blacklist.md` 与 `90-System/style-guide.md`；严禁“值得注意的是 / 总而言之 / 不是…而是…”套话及 `A = B = C` 链式等号句，同一精确数字意象全书上限 3 次（由 `scripts/lint_style.py` 监控）。
- **Windows + `uv` 执行铁律**：Windows 默认 `python.exe` 常为商店空壳，执行任何 Python 脚本一律使用 `uv run --python 3.12 --with <依赖> python ...`，**严禁裸调 `python`**；工具选型优先采用**零显卡 / CPU / 云 API** 轻量方案。
- **商务 Excel 交付标准**：维护 `91-Toolbox/*.xlsx` 或新增表格时，保持商务表头配色、微软雅黑、斑马纹、冻结首行、自动筛选、合理列宽、可点击外链与 DataBar 色块条，交付前脚本自检零空值与零公式错误。

## 4. 名称管理、强制构建门禁与 GitHub 写操作守则
- **名称只登记一处**：所有角色/存在/地点/书名显示名统一登记在 `90-System/names.yml`；改名一律执行 `uv run --python 3.12 --with pyyaml python scripts/rename.py <ID|WORK_NAME> --zh 新名 --en NewName [--apply]`，禁止手工全局替换。实体 ID（`EXS-01`、`CHR-0001` 等）永不改变、永不复用。
- **改完必跑构建与 6 项门禁**：任何对 `00-Inbox/`、`01-Canon/`、`02-Manuscript/`、`03-Outline/`、`04-Insight/`、`90-System/names.yml`、`README.md` 的修改后，必须顺序运行：
  1. `uv run --python 3.12 --with pyyaml python scripts/build.py`（自动回写反链、关系图、`_dashboard.md` 与首页 Top 10 更新表）
  2. `uv run --python 3.12 --with pyyaml python scripts/check.py`（必须达成 `0 error(s)` 方可交付或提交）
- **GitHub 写操作确认**：常规对话中执行 `git push`、创建 Release、评论/创建 Issue、合并 PR 前**须先告知作者确认**；推送连载正文前确认章节 `status: final`（已获用户授权的无人值守定时任务按任务指令仅推送指定栏目）。

## 5. 仓内自包含专项技能路由（`.agents/skills/`）
处理对应任务前，必须先读取本工作区 `.agents/skills/` 下对应的 `SKILL.md`：
1. **小说总控、设定改名、章纲共创与双语正文**：`.agents/skills/ethnos-writer/SKILL.md`
2. **前沿灵感卡采集、「每日震撼」与「每周认知边界」专栏**：`.agents/skills/ethnos-frontier-insight/SKILL.md`
3. **飞书知识库/多维表同步与周六 15+ 平台一键发布**：`.agents/skills/ethnos-omnipublish/SKILL.md`
4. **265 库开源工具宝库检索与实时星标 Excel 刷新**：`.agents/skills/ethnos-toolbox-radar/SKILL.md`
5. **换电脑/新开窗口一键环境体检与定时任务恢复**：`.agents/skills/ethnos-portable-bootstrap/SKILL.md`
