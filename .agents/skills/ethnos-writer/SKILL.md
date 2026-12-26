---
name: ethnos-writer
description: 《族群》（ethnos-saga）长篇科幻写作核心工作流。当用户讨论世界观设定、新增或修改实体、全局改名、规划每周章纲、执行科幻撞梗审查、撰写或修改中英双语章节正文、进行去 AI 腔文风体检或运行全库构建校验时激活。投喂科技资讯/每日震撼/每周认知边界请配合 ethnos-frontier-insight；多平台发布与飞书同步请配合 ethnos-omnipublish。
---

# ethnos-writer · 《族群》核心写作与设定工程技能

> **工作区基准**：所有路径均相对于当前打开的项目根目录（即包含 `AGENTS.md` 与 `90-System/names.yml` 的目录）。操作前确保已遵守根目录 `AGENTS.md`。

---

## 一、世界观设定维护与全局无损改名（`01-Canon/` & `90-System/names.yml`）

### 1.1 新增正史实体 SOP
1. **确定分类与最大递增 ID**（ID 一经分配永不变更、永不复用）：
   - `01-Canon/existences/EXS-XX.md`（九类存在，`EXS-01` ~ `EXS-09` 已锁定）
   - `01-Canon/worlds/WLD-XXX.md`（世界底座）
   - `01-Canon/characters/CHR-XXXX.md`（人物）
   - `01-Canon/factions/FAC-XXXX.md`（势力/政体/组织）
   - `01-Canon/places/LOC-XXXX.md`（地点）
   - `01-Canon/tech/TEC-XXXX.md`（硬核科技与物理铁律，必须绑定现实论文/新闻来源与**反常识代价**）
   - `01-Canon/events/EVT-XXXX.md`（历史与导火索事件）
   - `01-Canon/glossary/GLO-XXXX.md`（专有术语）
2. **从模板创建档案**：复制 `90-System/templates/<type>.md` 到对应目录，文件名必须严格等于 `<ID>.md`。
   - 必填 YAML 头：`id`、`type`、`stars`（`5` 必读基石 ≤25% / `4` 核心设定 / `3` 远期伏笔）、`summary`（30 秒一句话亮点）、`status`（`draft` 或 `canon`）、`relations`（有向关系数组 `[{to: ID, type: "关系名", note: ""}]`）。
   - 文件末尾保留 `<!-- AUTO:BACKLINKS START -->` 与 `<!-- AUTO:BACKLINKS END -->` 供 `build.py` 自动回写反链。
3. **唯一名称注册**：在 `90-System/names.yml` 对应分类下登记 `zh`（中文显示名）、`en`（英文显示名）与 `former: []`。
4. **设定修订留痕**：若修改已有正史核心规则或解决吃书冲突，裁定后追加一行至 `90-System/retcon-log.md`。

### 1.2 全局一键改名（严禁手工查找替换）
无论是角色定名、九类存在换正式名，还是商标受理后切换正式书名（`WORK_NAME`），一律走 `scripts/rename.py`：
```powershell
# 第 1 步：Dry-run 预览受影响的文件与替换次数（必做）
uv run --python 3.12 --with pyyaml python scripts/rename.py <ID|WORK_NAME> --zh "新中文名" --en "New English Name"

# 第 2 步：作者确认后加 --apply 执行（若旧名为日常高频普通词，追加 --no-plain 仅替换 [[ID|旧名]] 双链）
uv run --python 3.12 --with pyyaml python scripts/rename.py <ID|WORK_NAME> --zh "新中文名" --en "New English Name" --apply
```
> `rename.py --apply` 会自动把旧名归入 `former` 别名列表、写入 `90-System/rename-log.md` 并触发 `build.py`。

---

## 二、每周连载创作闭环（周更 1 章 · 4,000–6,000 中文字）

| 阶段 | 核心动作 | 固定落盘位置 |
|---|---|---|
| **① 周一 · 灵感汇总** | 运行 `uv run --python 3.12 --with pyyaml python scripts/ingest.py --weekly-digest`，结合 `03-Outline/foreshadow-ledger.md`（伏笔账本）提炼本周候选冲突钩子 | `03-Outline/weekly/YYYY-Www.md` |
| **② 周二~三 · 章纲共创** | 对照 `03-Outline/master-arc.md` 与当前卷纲（如 `03-Outline/vol-01.md`），采用 **Grill 式逐点追问**与作者敲定本章 POV、3–5 个场景（目标→阻碍→转折）及章末强钩子 | `03-Outline/chapters/ch-XXXX.md` |
| **③ 周三 · 强制撞梗审查** | 逐条对照 `90-System/trope-blacklist.md`（A1–A14 高频科幻套路 + B 网文套路 + C 旧版退化母题），列出所有潜在相似点与**本作独有物理代价改造方案**，附于章纲末尾，作者确认后再动笔写正文 | `03-Outline/chapters/ch-XXXX.md` 末尾 `## 撞梗排查报告` |
| **④ 周四 · 中文初稿** | 按 `90-System/templates/chapter.md` 与 `90-System/style-guide.md` 撰写中文初稿；**作者给定的关键情节、核心意象与原话台词必须原样保留**；专名首次出场使用 `[[ID|显示名]]` 双链；群像切视角用独立行 `◆` | `02-Manuscript/zh/vol-XX/ch-XXXX.md`（`status: draft`） |
| **⑤ 周五 · 去 AI 腔精修与英译** | 运行 `lint_style.py` 消除模板腔 → 作者定稿后输出意译英文版（术语严格取自 `names.yml` 的 `en` 字段，绝不中式直译）→ 中英双稿均设为 `status: final` → 更新 `foreshadow-ledger.md` | `02-Manuscript/zh/vol-XX/ch-XXXX.md` & `02-Manuscript/en/vol-XX/ch-XXXX.md` |
| **⑥ 周六 · 四端发布** | 切换阅读 `.agents/skills/ethnos-omnipublish/SKILL.md` 执行 `scripts/publish.py` 与飞书/GitHub 发布 | `06-Publish/ch-XXXX/` |

---

## 三、文风护栏与内置「去 AI 腔」硬核质检清单

写完任何章节初稿或改稿后，在交付给作者前必须完成以下双重质检：

### 3.1 叙事与质感铁律（源自 `master-arc.md` & `style-guide.md`）
- **纯多线群像 POV，严禁上帝全知视角**：尤其 `EXS-06`（第六类·总集合体）与 `EXS-09`（第九类·未知异常）在前四卷严禁设立直接 POV，只能通过人类/网生体仪器的极微小物理余数（如 0.08ms 校验回波、冷熵碎片）侧面折射。
- **设定“用到才给”，禁百科说明书**：所有硬核设定必须化为人物当下的生存阻碍或生理/算力代价（如双魂人 `EXS-02` 超频逼近 40°C 热障时的冷汗、耳鸣与童年记忆丢失），绝不写大段科普旁白。
- **章末强钩子**：每章必须在悬念、反转或更高维的新异常处戛然而止，**严禁做总结升华式、金句点题式收尾**。

### 3.2 内置去 AI 腔自检（不依赖外部插件即可独立执行）
1. **清零禁用套话词**：全文检索并删改 `值得注意的是`、`总而言之`、`综上所述`、`不禁`、`仿佛在诉说`、`命运的齿轮`、`空气仿佛凝固`、`嘴角勾起`、`一丝不易察觉`、`眼中闪过一丝`、`心中五味杂陈`、`宛如`、`这一刻，`、`毫无疑问`。
2. **严控退化句式**：
   - `A = B = C` 链式等号句：每章 **≤ 2 处**（最好为 0）；
   - `不是……而是……` / `不是……，是……` 对比句：每章 **≤ 2 处**；
   - 连续句子相同四字开头：单章内同一句首出现 **< 4 次**；
   - 同一 3 位以上精确数字意象（除实体编号外）：全书跨章出现 **≤ 3 章**。
3. **运行自动化文风体检脚本**：
   ```powershell
   uv run --python 3.12 --with pyyaml python scripts/lint_style.py --strict 02-Manuscript/zh/vol-01/ch-XXXX.md
   ```

---

## 四、每次改动后的强制构建与 6 项门禁校验（必跑）

任何设定、大纲、正文或名称改动落盘后，必须在工作区根目录执行并确认 `0 error(s)`：

```powershell
# 1. 同步名称、更新双向反链、重算 _relations.json、刷新 _dashboard.md、_toc.md 与首页 Top 10
uv run --python 3.12 --with pyyaml python scripts/build.py

# 2. 执行 6 项内容治理门禁校验（必须输出 0 error(s)）
uv run --python 3.12 --with pyyaml python scripts/check.py

# 3. （修改了脚本或模板时加跑）全套沙盒单元测试
uv run --python 3.12 --with pyyaml --with pytest --with markdown python -m pytest scripts/tests -q
```
