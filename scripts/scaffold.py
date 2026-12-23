# -*- coding: utf-8 -*-
"""一次性：生成目录骨架、模板与 9 类存在占位实体。可重复运行（不覆盖已存在文件）。"""
import pathlib, textwrap
ROOT = pathlib.Path(__file__).resolve().parents[1]

def w(rel, content):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        p.write_text(textwrap.dedent(content).lstrip("\n"), encoding="utf-8")

EXS = {
 "EXS-01": ("普通人类", "Baseline Humans", "未接入任何增强、以生物脑为唯一意识载体的人类。"),
 "EXS-02": ("觉醒 AI 意识的人类", "AI-Awakened Humans", "生物人类，但其意识中出现/被唤醒了类 AI 的认知结构（机制待定）。"),
 "EXS-03": ("人机共生类人", "Human-Machine Hybrids", "人类外观，与机械、脑机接口或合成组织深度结合的存在。"),
 "EXS-04": ("虚拟网络原生存在", "Net-Native Beings", "从未拥有过人类肉身与人类意识形态、诞生于虚拟/AI 网络世界的新存在。"),
 "EXS-05": ("自我觉醒的 AI 与智能体", "Self-Aware AIs & Agents", "由 AI 模型与智能体持续演化后产生自我意识的存在。"),
 "EXS-06": ("总 AI 集合体（存在与否待定）", "The Collective AI (unconfirmed)", "传闻中所有 AI 汇聚成的总体意识；是否存在、以何种形态存在，是全书悬念之一。"),
 "EXS-07": ("信仰意识投影体", "Faith Projections", "各国家、各信仰与思想流派在虚拟世界中的投射，经长期汇聚已凝聚出意识。"),
 "EXS-08": ("宇宙未知存在", "Cosmic Unknowns", "外星与宇宙深处被探索、被发现的存在与现象（全新设定，非现实已知外星）。"),
 "EXS-09": ("预留", "Reserved", "为世界观共建预留的第 9 类。"),
}
for i, (k, (zh, en, one)) in enumerate(EXS.items(), 1):
    w(f"01-Canon/existences/{k}.md", f"""
    ---
    id: {k}
    type: existence
    name_zh: 待定名·{zh}
    name_en: TBD-{en}
    aliases: []
    status: draft
    tags: [存在类别]
    relations: []
    reality_projection: ""
    ---
    # 待定名·{zh}

    > **一句话**：{one}

    ## 核心设定
    - 起源：
    - 意识载体与物理基础：
    - 能力边界与代价：
    - 社会形态与内部分化：

    ## 与现实的投影（灵感来源）
    - （附真实论文/新闻链接）

    ## 与其他存在的关系
    （在 frontmatter `relations` 中登记，构建脚本自动生成关系图）

    ## 待定问题
    - [ ] 正式命名（登记到 `90-System/names.yml`）

    <!-- AUTO:BACKLINKS START -->
    <!-- AUTO:BACKLINKS END -->
    """)

w("01-Canon/worlds/WLD-001.md", """
---
id: WLD-001
type: world
name_zh: 待定名·主世界（故事中“地球”的对应物）
name_en: TBD-Homeworld
aliases: []
status: draft
tags: [世界]
relations: []
reality_projection: 现实地球（以投影方式映射，不直接使用“地球”之名）
---
# 待定名·主世界

> **一句话**：故事的主舞台。它不叫地球，但现实世界的科技、国家、信仰都会以“投影”的方式在这里出现。

## 待共建
- 世界命名与命名逻辑
- 天体环境（恒星、卫星、昼夜、季节）
- 地理与政治格局（现实国家如何投影）
- 现实映射规则：哪些保留、哪些变形、哪些全新

<!-- AUTO:BACKLINKS START -->
<!-- AUTO:BACKLINKS END -->
""")

readmes = {
 "00-Inbox/README.md": "# 00 · 灵感收件箱\n\n投喂的链接、文章、视频、截图自动整理为**灵感卡**放在这里（模板：`90-System/templates/inspiration-card.md`）。每周一汇总为候选情节钩子，采用后移入 `03-Outline/` 或相关设定。\n",
 "01-Canon/characters/README.md": "# 人物\n\n文件名 = 人物 ID（`CHR-0001.md`），显示名登记在 `90-System/names.yml`。模板：`90-System/templates/character.md`。\n",
 "01-Canon/factions/README.md": "# 势力 / 组织\n\n文件名 = `FAC-XXXX.md`。模板：`90-System/templates/faction.md`。\n",
 "01-Canon/places/README.md": "# 地点\n\n文件名 = `LOC-XXXX.md`。模板：`90-System/templates/place.md`。\n",
 "01-Canon/tech/README.md": "# 科技与原理\n\n文件名 = `TEC-XXXX.md`。每条科技须附现实投影来源（论文/新闻链接）。模板：`90-System/templates/tech.md`。\n",
 "01-Canon/events/README.md": "# 历史与事件\n\n文件名 = `EVT-XXXX.md`，含 `date`（故事内纪年）字段，构建脚本自动生成时间线。\n",
 "01-Canon/glossary/README.md": "# 术语表\n\n文件名 = `GLO-XXXX.md`。\n",
 "02-Manuscript/zh/README.md": "# 正文 · 中文\n\n按卷存放：`vol-01/ch-0001.md`。目录由 `scripts/build.py` 自动生成到 `_toc.md`。\n",
 "02-Manuscript/en/README.md": "# Manuscript · English\n\nSame structure as `zh/`: `vol-01/ch-0001.md`. Released together with the Chinese chapter.\n",
 "03-Outline/README.md": "# 大纲\n\n- `master-arc.md` 全书主线弧\n- `vol-01.md` 第一卷卷纲\n- `chapters/ch-XXXX.md` 章纲\n- `foreshadow-ledger.md` 伏笔账本\n- `timeline.md` 时间线（由事件自动生成部分）\n",
 "03-Outline/foreshadow-ledger.md": "# 伏笔账本\n\n| ID | 埋设章节 | 伏笔内容 | 计划回收章节 | 状态 |\n|---|---|---|---|---|\n",
 "04-Insight/README.md": "# 04 · 前沿洞察栏目\n\n- `daily-wonder/`：**每日震撼**——你可能不知道、但值得知道的事。\n- `frontier-weekly/`：**每周认知边界**——深度拓展文，含真实参考来源、三个检验问题、一句话分享理由与摘要。\n- `_learning-log.md`：已写主题与来源记录，用于去重与难度递进。\n",
 "04-Insight/daily-wonder/README.md": "# 每日震撼 · Daily Wonder\n\n文件名：`YYYY-MM-DD-slug.md`。\n",
 "04-Insight/frontier-weekly/README.md": "# 每周认知边界 · Weekly Frontier\n\n文件名：`YYYY-Www-slug.md`。\n",
 "04-Insight/_learning-log.md": "# 学习记录（去重 & 难度递进）\n\n| 日期 | 栏目 | 主题 | 领域 | 难度(1-5) | 关键来源 | 文件 |\n|---|---|---|---|---|---|---|\n",
 "05-Community/README.md": "# 05 · 社区共创\n\n- `proposals/` 设定提案（待裁定）\n- `apocrypha/` 精选外传（同一世界、非主线）\n",
 "05-Community/proposals/README.md": "# 设定提案\n\n模板：`90-System/templates/proposal.md`。\n",
 "05-Community/apocrypha/README.md": "# 外传 · Apocrypha\n\n模板：`90-System/templates/apocrypha.md`。外传与正史冲突时，以正史为准。\n",
 "07-Assets/README.md": "# 07 · 素材\n\n- `ch-XXXX/`：每章配图描述、封面、60 秒视频脚本、视觉卡\n- `community/`：社区作品精选\n",
 "90-System/rename-log.md": "# 改名记录\n\n| 时间 | ID | 旧名 | 新名 | 影响文件数 |\n|---|---|---|---|---|\n",
 "90-System/retcon-log.md": "# 设定修订记录（Retcon Log）\n\n| 时间 | 涉及实体/章节 | 修改内容 | 原因 |\n|---|---|---|---|\n",
}
for k, v in readmes.items():
    w(k, v)

T = "90-System/templates/"
w(T + "chapter.md", """
---
id: ch-{{NNNN}}
title: 
volume: 1
status: draft
pov: []
entities: []
words: 0
published: 
sources: []
---
# 第 {{N}} 章 · 

◆ 场景一

（正文）

---
<!-- 章末信息（构建时生成到各平台，不计入字数） -->
""")
w(T + "character.md", """
---
id: CHR-XXXX
type: character
name_zh: 
name_en: 
aliases: []
status: draft
existence: EXS-01
faction: 
tags: []
relations: []     # - {to: CHR-0002, type: 师徒/亲属/对立/同盟/恋人/造物, note: ""}
first_appearance: 
---
# 名字

> **一句话**：

## 外在
## 内核（欲望 / 恐惧 / 秘密）
## 能力与限制
## 人物弧光（起点 → 终点）
## 关键台词

<!-- AUTO:BACKLINKS START -->
<!-- AUTO:BACKLINKS END -->
""")
for kind, extra in [("faction", "## 目标\n## 结构\n## 资源\n## 与其他势力"), ("place", "## 位置\n## 环境\n## 历史\n## 现实投影"),
                    ("tech", "## 原理\n## 现实投影（真实来源链接）\n## 代价与限制\n## 社会影响"), ("event", "## 时间（故事纪年）\n## 经过\n## 影响")]:
    prefix = {"faction": "FAC", "place": "LOC", "tech": "TEC", "event": "EVT"}[kind]
    w(T + f"{kind}.md", f"""
    ---
    id: {prefix}-XXXX
    type: {kind}
    name_zh: 
    name_en: 
    aliases: []
    status: draft
    tags: []
    relations: []
    ---
    # 名称

    > **一句话**：

    {extra}

    <!-- AUTO:BACKLINKS START -->
    <!-- AUTO:BACKLINKS END -->
    """)
w(T + "inspiration-card.md", """
---
type: inspiration
date: {{DATE}}
domains: []        # AI/机器人/航天/脑机接口/密码学/AI×数学/物理/化学/材料/气象地学/生命科学/其他
source_title: 
source_url: 
source_verified: false
affects: []        # 可能影响的实体 ID
status: inbox      # inbox / adopted / archived
---
# 灵感卡 · 标题

## 一句话
## 发生了什么（事实，附来源）
## 原理讲解（用自己的话）
## 故事钩子 ×3
1. 
2. 
3. 
## 可能影响的设定
## 原创性提醒（是否接近已有作品桥段）
""")
w(T + "daily-wonder.md", """
---
type: daily-wonder
date: {{DATE}}
domains: []
sources: []
---
# 每日震撼 · 标题

（正文：写你想让我看、而我可能不知道的事）

## 参考来源
""")
w(T + "frontier-weekly.md", """
---
type: frontier-weekly
week: {{YYYY-Www}}
domains: []
difficulty: 3
sources: []
---
# 每周认知边界 · 标题

## 正文（案例 · 反问 · 跨学科联想）

## 参考来源（真实可核验）

## 三个检验问题
1. 
2. 
3. 

## 一句话分享理由

## 精炼摘要
""")
w(T + "proposal.md", """
---
type: proposal
proposer: "@github-id"
target: []      # 涉及实体 ID 或“新实体”
status: open    # open / adopted / rejected
---
# 设定提案 · 标题

## 提案内容
## 与现有正史的关系（不冲突的说明）
## 现实来源（可选）
## 对故事的价值
""")
w(T + "apocrypha.md", """
---
type: apocrypha
author: "@github-id"
entities: []
timeline: ""    # 发生在正史的什么时期
ai_assisted: false
---
# 外传 · 标题

（正文）
""")
for d in ["02-Manuscript/zh/vol-01", "02-Manuscript/en/vol-01", "03-Outline/chapters", "07-Assets/community"]:
    w(d + "/.gitkeep", "")
print("scaffold ok")
