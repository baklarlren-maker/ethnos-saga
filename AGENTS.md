# AGENTS.md · 《族群》（ethnos-saga）写作工程总规则（本文件夹内始终生效）

> 无论在手提电脑还是台式机打开本文件夹，Antigravity 会自动加载本文件与 `.agents/skills/` 下的项目专属技能，确保任意新窗口输出口径、文件落点与四端同步标准完全一致。

1. **动态唯一真源（SSOT）**：包含本文件与 `90-System/names.yml` 的**当前工作区根目录**（Obsidian 库 = Git 仓库 `baklarlren-maker/ethnos-saga`）是唯一真源；**不写死盘符路径**，随文件夹拷到任意电脑同样生效。飞书、公众号、小说平台只做发布目标，**严禁在发布端直接改内容**。
2. **表达与交付标准**：默认使用**简洁、结构化、高信息密度的简体中文**回复（专业术语与命令保留英文）；结论先行、零空话与 AI 腔；涉及长代码、长表格或完整方案时，禁止用“其余略 / TODO / 占位符”省略；本地文件引用统一使用可点击的 `file:///` Markdown 链接。
3. **三层内容分流治理**：严格遵守 `90-System/CONTENT-GOVERNANCE-SOP.md`——`08-Raw/`（公开只读证据快照，Append-Only）+ `_private/raw/`（私密原档）→ 提炼必读层（`01-Canon/`、`03-Outline/`、`04-Insight/`、`00-Inbox/`、`91-Toolbox/`，均带 `stars: 3~5`、`summary`、`source_raw`/信源）→ 首页 `README.md` / `README.en.md` 驾驶舱（Top 10 由 `scripts/build.py` 自动回写，严禁手改）。
4. **名称只登记一处**：所有显示名统一登记在 `90-System/names.yml`；改名一律使用 `scripts/rename.py`（先预览再 `--apply`），禁止手工全局替换。实体 ID（`WLD-001`、`EXS-01`、`CHR-0001`…）永不改变、永不复用。
5. **改完必构建与 6 项门禁**：修改 `01-Canon/`、`02-Manuscript/`、`03-Outline/`、`04-Insight/`、`00-Inbox/` 或 `names.yml` 后，必须运行：
   - `uv run --python 3.12 --with pyyaml python scripts/build.py`
   - `uv run --python 3.12 --with pyyaml python scripts/check.py`（须达到 `0 error(s)` 才可提交）
   - 同步飞书时运行 `uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push`（自动完成飞书严格降级并同步写入《📊 必读星级与每日更新总表》多维表格）。
6. **私密隔离与多项目隔离**：`_private/`（旧飞书参考导出、飞书映射表、凭据、私密原档）永不提交公开库、永不发布；旧《族群》内容只作灵感参考，严禁复制进公开正文；严禁将其他不相关工作区或私有项目的内容、术语混入本仓库。
7. **原创红线**：写大纲与正文前对照 `90-System/trope-blacklist.md`；高位存在（`EXS-06`、`EXS-08`、`EXS-09`）永不设全知 POV；严守 `TEC-0001`（意识拓扑三大铁律）与 `TEC-0002`（无芯片肉脑寄宿与 20 瓦热障）。
8. **数据真实性红线**：科技灵感、论文 DOI、GitHub 星标与外部数据必须实测可核验；查不到直接说明，绝不编造或估算。
9. **Windows 运行规范**：执行 Python 脚本一律使用 `uv run --python 3.12 --with <依赖> python ...`，严禁裸调 `python`；PowerShell 5.1 环境禁止 `&&`/`||`，改用 `;` 并检查 `$LASTEXITCODE`；本地优先零显卡/CPU/云 API 轻量方案。
10. **GitHub 写操作与技能路由**：执行 `git push`、Release、PR 合并等写操作前须先获作者确认（已授权的每日雷达/洞察定时任务按对应技能执行）；推送正文前确认中英文双版均为 `status: final`。日常创作与多端发布见 `.agents/skills/ethnos-writer/SKILL.md`，每日 08:30 前沿科技灵感卡雷达见 `.agents/skills/ethnos-inspiration-radar/SKILL.md`，跨电脑换机接管与环境自检见 `.agents/skills/ethnos-bootstrap/SKILL.md`。
