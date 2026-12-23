# AGENTS.md · 《族群》写作工程规则（本仓库内始终生效）

1. **单一真源**：本目录（Obsidian 库 = Git 仓库 `baklarlren-maker/ethnos-saga`）是唯一主库。飞书、公众号、小说平台只做发布目标，**不在发布端直接改内容**。
2. **名称只登记一处**：所有显示名在 `90-System/names.yml`；改名一律用 `scripts/rename.py`，禁止手工全局替换。实体 ID（`EXS-01`、`CHR-0001`…）永不改变、永不复用。
3. **改完必构建**：修改 `01-Canon/`、`02-Manuscript/`、`names.yml` 后运行 `uv run --python 3.12 --with pyyaml python scripts/build.py` 和 `scripts/check.py`。
4. **私密隔离**：`_private/`（旧飞书导出、草稿、凭据）永不提交、永不发布；旧《族群》内容**只作参考，不得复制进公开正文**。
5. **原创红线**：写大纲和正文前对照 `90-System/trope-blacklist.md`；避免旧版的模板化退化（重复数字意象、“=”链式句）。
6. **真实性**：科技灵感、参考来源必须是真实可访问的链接；查不到就明说，不编造。
7. **执行 Python**：一律 `uv run --python 3.12 --with <依赖> python ...`，不裸调 `python`。
8. **GitHub 写操作**（push、release、issue 评论、合并 PR）须先告知作者；推送正文前确认章节状态为 `final`。
9. 详细工作流见技能 `.agents/skills/ethnos-writer/SKILL.md`。
