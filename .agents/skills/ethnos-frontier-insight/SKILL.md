---
name: ethnos-frontier-insight
description: 《族群》（ethnos-saga）前沿科技灵感卡采集、「每日震撼 (Daily Wonder)」与「每周认知边界 (Weekly Frontier)」专栏生产技能。当用户投喂链接/论文/视频/截图要求转成灵感卡、触发每日灵感巡航雷达、撰写每日震撼文章或撰写每周认知边界深度文时激活。
---

# ethnos-frontier-insight · 前沿灵感卡与双洞察专栏技能

> **核心定位**：驱动《族群》的「前沿科学输入 → L1 `08-Raw/` 原始证据存证 → L2 星级提炼与故事钩子融合 → L3 首页 Top 10 自动回写」闭环。完全自包含，即便新电脑未安装第三方抓取插件，也可直接用内置 `uv run` 命令完成权威核验与提取。

---

## 一、通用铁律：真实性核验与三层治理门禁（所有通道必守）

1. **严禁编造任何链接、DOI、arXiv 编号、作者或实验数据**：每一条写入 `sources` 或 `source_url` 的链接，必须先通过工具或下方 Python HTTP 探针**实测返回 HTTP 200~3xx 且校验 `<title>` / 正文摘要一致**。若目标站点开启反爬/付费墙无法直连核验，改用官方预印本（`arxiv.org` / `biorxiv.org`）、DOI 元数据接口（`https://api.crossref.org/works/<DOI>`）或机构公报；仍无法核验的必须标 `source_verified: false` 并如实告知用户。
2. **先落盘 L1 原始快照（`08-Raw/`），再写 L2 提炼文档**：
   - 论文元数据快照：`08-Raw/papers/YYYY-MM-DD-<slug>.json`
   - 网页/专栏核验快照：`08-Raw/web-snapshots/YYYY-MM/YYYY-MM-DD-<slug>.json`
   - L2 提炼文档的 YAML Frontmatter 必须包含 `stars`（整数 `3`、`4` 或 `5`，其中 `5` 星仅限 S 级基石突破）、`summary`（≤90 字一句话高信息密度亮点，供首页 Top 10 自动抓取）、`source_raw`（指向上述真实存在的 `08-Raw/...` 相对路径）和 `status`（`inbox` 或 `published`）。

### 自包含跨平台网页 / 论文 / 视频核验命令（零第三方插件依赖）
```powershell
# 1. 网页或 arXiv 页面实测 HTTP 状态码、标题与纯文本摘要提取（PowerShell 原生安全写法）
@'
import urllib.request, re, sys
url = "https://替换为待核验真实URL"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 EthnosVerify/1.0"})
with urllib.request.urlopen(req, timeout=12) as r:
    html = r.read(160000).decode("utf-8", errors="ignore")
    t = re.search(r"<title[^>]*>(.*?)</title>", html, re.I | re.S)
    txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style).*?</\1>", " ", html, flags=re.S|re.I)))
    print("STATUS:", r.status, "| TITLE:", re.sub(r"\s+", " ", t.group(1)).strip() if t else "")
    print("EXCERPT:", txt[:1800])
'@ | uv run --python 3.12 python -

# 2. Crossref DOI 权威元数据核验（针对 Nature/Science 等开启反爬拦截的正刊 DOI）
uv run --python 3.12 python -c "import urllib.request, json; d=json.loads(urllib.request.urlopen('https://api.crossref.org/works/10.1038/s41586-024-07107-7', timeout=10).read())['message']; print(d.get('title'), d.get('published'))"

# 3. YouTube / B 站视频字幕无显卡轻量提取（若新机未装视频转写插件时直接用 yt-dlp）
uv run --python 3.12 --with yt-dlp yt-dlp --write-auto-subs --write-subs --sub-langs "zh.*,en.*" --skip-download -o "_private/raw/%(id)s" "<视频URL>"
```

---

## 二、通道 A：前沿科技灵感卡（随时投喂 & 每日 08:30 巡航雷达）

### 执行步骤
1. **严格去重**：先扫描 `00-Inbox/*.md` 已有卡片的 `source_url` 与 `title`，绝不重复入库同一论文或事件。
2. **12 大重点雷达领域**：AI 与智能体、人形/具身机器人、航空航天与深空探测、脑机接口与神经科学、密码学与量子计算、AI ×（数学 / 物理 / 化学 / 材料 / 气象与地球科学 / 生命科学）。
3. **落盘生成（两种方式任选）**：
   - **方式 1（快捷脚本 + 精细补全）**：先调用 `scripts/ingest.py` 自动生成 `08-Raw/web-snapshots/YYYY-MM/...json` 与初始卡片，再编辑补全深度原理拆解与防撞梗分析：
     ```powershell
     uv run --python 3.12 --with pyyaml python scripts/ingest.py --title "主题简称" --url "https://..." --domains "脑机接口,AI" --stars 4 --summary "一句话核心突破与设定映射" --hooks "钩子1|钩子2|钩子3" --affects "EXS-02,EXS-03,CHR-0002"
     ```
   - **方式 2（按模板直写）**：先写 `08-Raw/web-snapshots/YYYY-MM/YYYY-MM-DD-<slug>.json`，再按 `90-System/templates/inspiration-card.md` 写入 `00-Inbox/YYYY-MM-DD-<slug>.md`。
4. **卡片质量硬标准**：
   - 包含 `> 💡 **30 秒核心结论卡片**`（星级、一句话亮点、`[[实体ID]]` 双链）；
   - **原理讲解**：用清晰的物理/工程因果链讲透“旧瓶颈是什么 → 新突破做对了哪一步 → 真实边界与代价在哪”；
   - **故事钩子 ×3**：每个钩子明确绑定《族群》具体实体（`EXS-01..09`、`CHR-0001..0005`、`TEC-0001..0002`、`WLD-001..002`）；
   - **原创性提醒**：显式点名规避 `90-System/trope-blacklist.md` 中的哪几条编号（如 `A3`、`A7`、`C`）。
5. **周一汇总触发**：若当天为周一（或用户要求周汇总），额外运行：
   ```powershell
   uv run --python 3.12 --with pyyaml python scripts/ingest.py --weekly-digest
   ```
   自动生成 `03-Outline/weekly/YYYY-Www.md`。
6. **构建校验与回复**：运行 `build.py` + `check.py`（0 error）；回复用户：**卡片核心要点 + 3 个故事钩子 + 1 个引导作者延展世界观的追问**。

---

## 三、通道 B：每日震撼（Daily Wonder · 每日 07:30 定时或手动触发）

### 作者原始提示词灵魂
> “每天给我写一篇文章，字数不限，题材不限，就是写你想让我看而我不知道的事情，或者你猜我可能不知道的事情。”

### 标准 SOP
1. **读取账本严格去重**：读取 `04-Insight/_learning-log.md`（检查最近 60 条记录）及 `04-Insight/PROMPTS.md`。
   - **跨界配比**：每周至少 2 篇硬核科技前沿，至少 1 篇来自历史考古、自然奇观、艺术建筑、语言学或冷门人文科学，保持强烈的反常识惊喜感。
2. **实测信源与 Raw 存证**：联网核验 1–3 个权威一手来源（HTTP 200），将核验记录写入 `08-Raw/papers/YYYY-MM-DD-<slug>.json` 或 `08-Raw/web-snapshots/YYYY-MM/YYYY-MM-DD-<slug>.json`。学界尚存争议的假说必须注明“尚有争议/待进一步证实”。
3. **撰写文章**：按 `90-System/templates/daily-wonder.md` 写入 `04-Insight/daily-wonder/YYYY-MM-DD-<slug>.md`：
   - 开头直接打破一个习以为常的常识直觉；
   - 讲清发现过程、核心机制与为什么它改写了人类的某种认知；
   - 文末附 `### 可能进入《族群》故事的一个点子`（自然衔接本库某类存在或世界底座）与 `## 参考来源`（完整可点击真实 URL）。
4. **登记账本与构建**：
   - 在 `04-Insight/_learning-log.md` 末尾追加一行（日期、`每日震撼`、主题、领域、难度 `1-5`、关键来源 URL、`[[YYYY-MM-DD-<slug>]]`）；
   - 运行 `uv run --python 3.12 --with pyyaml python scripts/build.py` 与 `scripts/check.py`（确保 `0 error(s)`）。
5. **同步与汇报**：
   - 若为定时自动化且获授权：仅将 `04-Insight/`、`08-Raw/`、`01-Canon/_dashboard.md`、`01-Canon/_relations.json`、`01-Canon/` 反链更新与 `README*.md` 提交推送 GitHub，并在 `_private/feishu_map.json` 存在 `space_id` 时运行 `uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push`；若为常规手动对话，推送 GitHub 前先告知作者确认。
   - 简洁回复：**今日标题 + 一句话震撼点 + 文章路径**。

---

## 四、通道 C：每周认知边界（Weekly Frontier · 每周日 08:00 定时或手动触发）

### 作者原始提示词灵魂
> “每周写一篇深度拓展我认知边界的文章，主动探索哪些我未掌握的，但经过适当引导和独立思考就能理解的知识，动态调整学习难度，通过案例、反问和跨学科联想，不断引导我深入思考，真正理解和内化知识，不断扩展我的认知边界。请为文章中的关键知识和观点附上真实/可核实的参考来源及链接。并参考以往学习记录，避免重复推荐已经分析过的内容。最后提出三个具体、可回答且开放性的问题，检验我是否真正理解了所学知识的核心原理，以及给出深度扩展对外分享的核心理由一句话概括，并精炼提炼出总结概要。”

### 标准 SOP
1. **评估历史与动态调难**：
   - 读取 `04-Insight/_learning-log.md` 避开所有已写主题；
   - 检查 `04-Insight/answers/` 下是否有作者对上一期检验问题的思考回复：掌握扎实则难度 `+1`，反馈吃力则 `-1`，无回复则维持在 `3–4` 级（范围 `1–5`）。
2. **选题与核验存证**：聚焦 12 大前沿科技领域的底层范式跃迁（如拓扑量子纠错、非平衡热力学、神经流形解码、形式化数学证明等），实测核验 2–4 个权威论文/官方技术解读链接，落盘 `08-Raw/papers/YYYY-MM-DD-<slug>.json`。
3. **撰写深度文**：按 `90-System/templates/frontier-weekly.md` 写入 `04-Insight/frontier-weekly/YYYY-Www-<slug>.md`，必须完整包含 7 大模块：
   - 一、反直觉开场与引导性反问；
   - 二、核心原理阶梯拆解（直觉类比 → 核心瓶颈 → 突破机制）；
   - 三、跨学科同构联想 + 与《族群》世界观的 1–2 个深度设定连接点；
   - 四、参考来源（全部经 HTTP/DOI 实测核验）；
   - 五、**三个具体、可回答且开放性的检验问题**（原理迁移题 / 工程权衡题 / 科幻建构题，提示作者可将思考记入 `04-Insight/answers/`）；
   - 六、**深度扩展对外分享核心理由（一句话概括）**；
   - 七、**精炼总结概要**（3 条以内高密度要点）。
4. **登记账本、构建与同步**：追加 `04-Insight/_learning-log.md` → 运行 `build.py` & `check.py`（0 error）→ 按规范同步飞书/GitHub → 回复：**本周主题 + 一句话分享理由 + 三个检验问题 + 文章路径**。
