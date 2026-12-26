# 前沿洞察栏目 · 提示词与定时调度配置（三大定时引擎）

> 换电脑重建定时任务时，请严格遵循以下 3 组 `CRON_TZ=Asia/Shanghai` 定时规则与提示词。**注意：多台电脑间仅在 1 台主力常开机上启用定时任务，避免早间重复发文。**

---

## 一、每日震撼（`ethnos-daily-wonder` · 每天 `07:30`）

- **Cron**：`CRON_TZ=Asia/Shanghai 30 7 * * *`
- **作者原始提示词**：
  > 每天给我写一篇文章，字数不限，题材不限，就是写你想让我看而我不知道的事情，或者你猜我可能不知道的事情。
- **执行规则**：
  1. 先读 `04-Insight/_learning-log.md` 最近 60 条去重；题材不限，但每周至少 2 篇与科技前沿相关、至少 1 篇来自历史/艺术/自然/人文等其他领域，保持惊喜感。
  2. 事实性内容附真实可核验来源；不确定的标注“尚有争议/待证实”；原始信源元数据归档至 `08-Raw/papers/` 或 `08-Raw/web-snapshots/YYYY-MM/`。
  3. 按 `90-System/templates/daily-update-template.md` 写入 `04-Insight/daily-wonder/YYYY-MM-DD-<slug>.md`（必填 `stars: 3~5`、`summary`、`source_raw`、`status: published`），末尾附“可能进入《族群》故事的一个点子”。
  4. 追加一行到 `04-Insight/_learning-log.md` → 运行 `scripts/build.py` 与 `scripts/check.py`（0 error）→ 推送 GitHub → 运行 `scripts/feishu_sync.py push`（自动同步文档与星级多维表格）→ 通知标题与摘要。

---

## 二、每周认知边界（`ethnos-weekly-frontier` · 每周日 `08:00`）

- **Cron**：`CRON_TZ=Asia/Shanghai 0 8 * * 0`
- **作者原始提示词**：
  > 每周写一篇深度拓展我认知边界的文章，主动探索哪些我未掌握的，但经过适当引导和独立思考就能理解的知识，动态调整学习难度，通过案例、反问和跨学科联想，不断引导我深入思考，真正理解和内化知识，不断扩展我的认知边界。请为文章中的关键知识和观点附上真实/可核实的参考来源及链接。并参考以往学习记录，避免重复推荐已经分析过的内容。最后提出三个具体、可回答且开放性的问题，检验我是否真正理解了所学知识的核心原理，以及给出深度扩展对外分享的核心理由一句话概括，并精炼提炼出总结概要。
- **执行规则**：
  1. 先读 `04-Insight/_learning-log.md` 去重；难度在上次基础上 ±1 动态调整（若 `04-Insight/answers/` 中有作者上一篇的思考回答，据此微调难度）。
  2. 选题优先：AI、机器人、航空航天、脑机接口、密码学、AI×数学/物理/化学/材料/气象地学/生命科学的**近期真实突破**，并给出它与《族群》世界观的 1–2 个连接点。
  3. 每个关键论断附真实可打开核验的论文 DOI/arXiv/官网链接，并将原件元数据快照存入 `08-Raw/papers/`。
  4. 输出到 `04-Insight/frontier-weekly/YYYY-Www-<slug>.md`（必填 `date`、`week`、`stars: 4~5`、`summary`、`source_raw`、`status: published`）。
  5. 追加学习记录 → `scripts/build.py` → `scripts/check.py` → 推送 GitHub → `scripts/feishu_sync.py push` → 对话通知。

---

## 三、前沿科技灵感雷达（`ethnos-frontier-radar` · 每天 `08:30` + 周一自动汇总）

- **Cron**：`CRON_TZ=Asia/Shanghai 30 8 * * *`
- **覆盖 12 大前沿科技领域**：AI 与大模型智能体、具身机器人、航空航天与深空探测、脑机接口与神经科学、密码学与量子计算、AI×数学、AI×物理学、AI×化学、材料科学、气象与地球科学、生命科学与合成生物学、算力硬件与能源基础设施。
- **执行规则**：
  1. 检索过去 24–48 小时上述 12 领域内 1–2 条经权威机构/顶刊验证的真实硬核突破（避开营销软文与已入库主题）。
  2. 调用 `uv run --python 3.12 --with pyyaml python scripts/ingest.py --title ... --url ... --domains ... --stars <4|5> --summary ... --principle ... --hooks "钩子1|钩子2|钩子3" --affects "EXS-XX,..."` 自动落盘 `08-Raw/web-snapshots/YYYY-MM/` 快照并在 `00-Inbox/` 生成带 3 个故事钩子与防撞梗提醒的灵感卡。
  3. 若当天为**周一**，额外执行 `uv run --python 3.12 --with pyyaml python scripts/ingest.py --weekly-digest`，汇总过去一周全部待处理灵感卡到 `03-Outline/weekly/YYYY-Www.md`。
  4. 运行 `scripts/build.py` → `scripts/check.py`（0 error）→ 推送 GitHub → `scripts/feishu_sync.py push` 同步飞书知识库与星级多维表格。
