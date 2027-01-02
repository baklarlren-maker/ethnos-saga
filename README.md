<div align="center">

![top-divider](07-Assets/brand/divider-top.svg)

# 🌌 《族群》（暂定名）· 全球共创科幻长篇与前沿科技实验室

**中文** | [English](README.en.md) · [在线阅读站（Quartz）](https://baklarlren-maker.github.io/ethnos-saga/) · [五阶星级阅读路线图](90-System/READING-ROADMAP.md) · [265 库实测工具宝库](91-Toolbox/README.md) · [💻 跨机迁移与开箱落地指南](90-System/PORTABLE-SETUP-GUIDE.md) · [换机迁移与落地指南](MIGRATION-GUIDE.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="07-Assets/brand/ethnos-banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="07-Assets/brand/ethnos-banner-light.svg">
  <img alt="《族群》ETHNOS 深浅双模宽幅头图：双世界底座与九类存在拓扑" src="07-Assets/brand/ethnos-banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://github.com/baklarlren-maker/ethnos-saga/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/baklarlren-maker/ethnos-saga/ci.yml?label=CI%20Consistency&style=flat-square" alt="CI 一致性校验状态" /></a>
  <a href="https://baklarlren-maker.github.io/ethnos-saga/"><img src="https://img.shields.io/badge/Reader-Quartz%20v4%20Live-0284c7?style=flat-square" alt="在线阅读站 Quartz v4" /></a>
  <a href="01-Canon/_dashboard.md"><img src="https://img.shields.io/badge/Story%20Bible-19%20Entities%20%C2%B7%2084%20Edges-7c3aed?style=flat-square" alt="正史设定库 19 实体 84 关系边" /></a>
  <a href="91-Toolbox/README.md"><img src="https://img.shields.io/badge/Toolbox-265%20Verified%20Repos-059669?style=flat-square" alt="实测开源宝库 265 活跃库" /></a>
  <img src="https://img.shields.io/badge/Python-3.12%20(uv)-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12 (uv)" />
  <a href="LICENSE-CONTENT.md"><img src="https://img.shields.io/badge/License-CC%20BY--NC--ND%20%2F%20MIT-0f172a?style=flat-square" alt="内容与代码双协议" /></a>
</p>

</div>

> **一句话定位（三端统一口径）**：以本仓库为唯一事实源（SSOT），用硬核前沿科学论文（暗氧地质电池、qLDPC 拓扑纠错、80ms 流式脑机接口）筑造一颗**不叫地球的平行海洋行星**与**九类存在多线群像史诗**；通过「`08-Raw/` 只读证据 → 星级提炼必读层 → 6 项写时门禁」同步驱动 **GitHub · Quartz 在线站 · Obsidian 双链库 · 飞书知识库与多维表格** 四端不走样。

<p align="center">
  <a href="#-一必读快速入口reading-roadmap--新手先看这-5-篇">⭐ 必读路线图</a> ·
  <a href="#-二最新更新速览倒序-top-10-自动回写">📰 最新更新</a> ·
  <a href="#-三双世界九类存在与第一卷-5-大-pov-速览">🧬 设定矩阵</a> ·
  <a href="#-四raw--星级提炼层--四端同源架构ascii-降级底座--mermaid-增强">🔄 四端架构</a> ·
  <a href="#-五真实技术栈与四端落点矩阵零虚构真实后缀">🛠️ 技术矩阵</a> ·
  <a href="#-六标准化目录树三层分流标注">📁 目录树</a> ·
  <a href="#-七正史分层6-项门禁与一键命令">🛡️ 门禁与共创</a>
</p>

---

## ⭐ 一、必读快速入口（Reading Roadmap — 新手先看这 5 篇）

> 借鉴 `floodsung/Deep-Learning-Papers-Reading-Roadmap` 与 `terryum/awesome-deep-learning-papers` 的星级配额筛选法，30 分钟看清全书格局与底层硬核法则：

| 顺位 | 必读星级 | 核心文档（点击直读） | 30 秒看懂价值（为什么先看它） |
|---:|:---:|---|---|
| **01** | ⭐⭐⭐⭐⭐ | [**《全书五卷史诗主线总纲》**](03-Outline/master-arc.md) | 锁定纯多线群像 POV 铁律、高位存在禁全知视角、五卷递进弧光与 6 大科幻反套路对照表 |
| **02** | ⭐⭐⭐⭐⭐ | [**《意识拓扑三大铁律》**](01-Canon/tech/TEC-0001.md) & [**《20 瓦无芯片肉脑热障》**](01-Canon/tech/TEC-0002.md) | 确立全书硬核物理代价：虚拟意识不可 `Ctrl+C` 备份、断电即死；双魂人零芯片却受肉脑散热生死约束 |
| **03** | ⭐⭐⭐⭐⭐ | [**《设定总览 · Story Bible Dashboard》**](01-Canon/_dashboard.md) | 自动生成的 19 个正史实体、84 条有向关系边与全库出场统计表（每次构建实时同步） |
| **04** | ⭐⭐⭐⭐⭐ | [**《第一卷〈深渊同频〉40 章多线卷纲》**](03-Outline/vol-01.md) | 四幕宏观节奏 + Ch 01–15 逐章五线 POV 轮换表与章末强钩子，围绕 1.2 秒零号同频展开 |
| **05** | ⭐⭐⭐⭐⭐ | [**《五阶星级阅读路线图》**](90-System/READING-ROADMAP.md) & [**《265 库实测工具宝典》**](91-Toolbox/README.md) | 从世界观基石到前沿论文专栏再到 265 个 GitHub API 实测写作/共创工具的完整导航与 Excel 下载 |
| **06** | ⭐⭐⭐⭐⭐ | [**《跨电脑零衰减迁移与开箱落地指南》**](90-System/PORTABLE-SETUP-GUIDE.md) & [**《日常操作手册》**](90-System/OPERATIONS-GUIDE.md) | 整夹拷入新电脑 5 分钟恢复 5 大内置 `SKILL.md`、固定归档路由、飞书/GitHub 同步与 3 大定时任务 |

---

## 📰 二、最新更新速览（倒序 Top 10 自动回写）

> 借鉴 `ruanyf/weekly` 期刊化索引与 `HelloGitHub` 30 秒扫读卡片：首页仅保留最近 10 条精选动态，正文独立归档，由 `scripts/build.py` 自动回写，**严禁手工编辑下表**。

<!-- AUTO:LATEST_UPDATES START -->
| 日期 | 栏目 | 必读星级 | 标题（点击直读） | 30 秒一句话亮点 |
|---|---|:---:|---|---|
| `2027-01-02` | ✨ 每日震撼 | ⭐⭐⭐⭐ | [每日震撼 · 一座海岛只用 6 个哨音传递一切复杂句子：外人听来像鸟叫，在他们大脑里却直接点亮语言中枢](04-Insight/daily-wonder/2027-01-02-silbo-gomero-whistled-language-brain.md) | 西班牙拉戈梅拉岛居民将整套西班牙语压缩成 2 个元音哨与 4 个辅音哨，可跨越 5 公里火山峡谷无限制传话；《Nature》fMRI 实测证实，懂哨语者听口哨时会直接激活与口语相同的左脑语言中 |
| `2027-01-02` | 💡 前沿灵感卡 | ⭐⭐⭐⭐ | [灵感卡 · 跨智力鸿沟的AI控制与委托困境（选择性披露陷阱）](00-Inbox/2027-01-02-跨智力鸿沟的AI控制与委托困境-选择性披露陷阱.md) | 最新arXiv实证：当弱控制者把安全护栏外包给更强AI顾问并依赖其“合理解释”时，对手仅靠选择性披露即可隐藏后门，甚至让风险警告带来的安全收益彻底清零。 |
| `2027-01-02` | 💡 前沿灵感卡 | ⭐⭐⭐⭐ | [灵感卡 · 基因编码荧光蛋白自旋量子比特膜电位传感器](00-Inbox/2027-01-02-基因编码荧光蛋白自旋量子比特膜电位传感器.md) | arXiv提出用荧光蛋白光激发三重态作为自旋量子比特，借斯塔克效应把神经元跨膜电压直接转成绝对自旋共振频率读出，0.55微米像素单帧即可捕捉单次动作电位。 |
| `2027-01-01` | ✨ 每日震撼 | ⭐⭐⭐⭐⭐ | [每日震撼 · 树干里藏着宇宙级原子钟：古树年轮如何把公元 1021 年和 14,300 年前的超级太阳风暴死死钉在同一年](04-Insight/daily-wonder/2027-01-01-miyake-events-cosmic-timestamps-in-tree-rings.md) | 高能宇宙射线与太阳超级风暴会在全球树木同一圈年轮里同时刻下碳-14尖峰（三宅事件），不仅帮人类精确锁定维京人公元1021年踏足美洲的年份，还揭露出比1859年卡林顿事件强一个量级的14,300 |
| `2027-01-01` | 💡 前沿灵感卡 | ⭐⭐⭐⭐ | [灵感卡 · PANEA跨个体跨物种2秒免微调通用神经运动解码器](00-Inbox/2027-01-01-PANEA跨个体跨物种2秒免微调通用神经运动解码器.md) | PANEA仅用猕猴运动神经数据预训练，即可免权重更新直接迁移至临床人类运动想象：10次试次<2秒上下文校准，并在75%电极通道丢失下保持领先。 |
| `2027-01-01` | 💡 前沿灵感卡 | ⭐⭐⭐⭐ | [灵感卡 · Gaia-DR4宜居带暗巨行星与377颗宜居系外卫星候选体](00-Inbox/2027-01-01-Gaia-DR4宜居带暗巨行星与377颗宜居系外卫星候选体.md) | Gaia DR4天体测量法新锁定约440颗宜居带暗弱巨行星候选体，其中377颗可稳定托举系外卫星（182颗近星点周期性跨越温室阈值），直接呼应母星碎月与深空冰卫。 |
| `2026-12-26` | ✨ 每日震撼 | ⭐⭐⭐⭐⭐ | [每日震撼 · 不翻开一页黑炭，读出两千年前火山灰下的失传哲学](04-Insight/daily-wonder/2026-12-26-vesuvius-challenge-carbonized-scrolls.md) | 粒子加速器同步辐射 X 射线断层扫描结合 3D 机器学习“虚拟展卷”，在不触碰一粒炭灰的前提下连续破译公元 79 年维苏威火山烤焦的赫库兰尼姆古卷。 |
| `2026-12-26` | 💡 前沿灵感卡 | ⭐⭐⭐⭐⭐ | [灵感卡 · 非线性活性热浴的无反馈自主主动制冷机制](00-Inbox/2026-12-26-非线性活性热浴的无反馈自主主动制冷机制.md) | arXiv最新物理研究证明：当固定结构打破平移对称性且作用力呈非线性时，自驱动活性热浴无需外部反馈即可持续向外泵热，把探针自主冷却至低于环境温度。 |
| `2026-12-26` | 💡 前沿灵感卡 | ⭐⭐⭐⭐ | [灵感卡 · SSPARC人形机器人流式多轨并行语言到全身运动控制](00-Inbox/2026-12-26-SSPARC人形机器人流式多轨并行语言到全身运动控制.md) | SSPARC实现原生机器人空间的流式多轨并行文本到全身运动控制，FID降超40倍并零样本迁移至宇树G1真机，支持动态插指令与跌倒自主恢复续播。 |
| `2026-12-25` | 💡 前沿灵感卡 | ⭐⭐⭐⭐⭐ | [灵感卡 · QKD量子信道静默入侵检测与窃听基偏好反演](00-Inbox/2026-12-25-QKD量子信道静默入侵检测与窃听基偏好反演.md) | 最新arXiv提出QKD校准统计入侵检测法：即便窃听者保持接收端探测率完全正常，仍可用互补基超额误码率反推出被截获比例与测量基偏好。 |
<!-- AUTO:LATEST_UPDATES END -->

---

## 🧬 三、双世界、九类存在与第一卷 5 大 POV 速览

### 3.1 双世界物理底座与导火索事件（⭐⭐⭐⭐⭐ 基石）

| 实体 ID | 暂定中性代号 | 必读星级 | 核心机制与物理约束 | 直达档案 |
|---|---|:---:|---|---|
| `WLD-001` | **母星·零号** | ⭐⭐⭐⭐⭐ | 非地球平行收敛真实海洋行星（>75%深海 + 潮汐锁定主月 + 碎月矿环 + 五大海陆政体） | [WLD-001.md](01-Canon/worlds/WLD-001.md) |
| `WLD-002` | **算力深层·零号** | ⭐⭐⭐⭐⭐ | 寄生于四千米海沟液冷舱、跨海光缆与近轨星群的高能耗物理虚拟生态域 | [WLD-002.md](01-Canon/worlds/WLD-002.md) |
| `EVT-0001` | **零号同频事件** | ⭐⭐⭐⭐⭐ | 持续 1.2 秒的深空-深海-潜意识三方同频与 0.08ms 校验回波，引爆第一卷五线汇流 | [EVT-0001.md](01-Canon/events/EVT-0001.md) |

### 3.2 九类存在谱系（`EXS-01` ~ `EXS-09`）与首发五线 POV 主角

| 类别 / 角色 ID | 中性代号（定名后 `rename.py` 一键切换） | 星级 | 30 秒核心设定亮点 | 入口 |
|---|---|:---:|---|---|
| `EXS-01` / `CHR-0001` | **第一类·原人** · 视角甲·深空观测员 | ⭐⭐⭐⭐ | 纯生物人类；高纬度测控站冒死离线打印三米热敏纸带，截获母星深海 0.08ms 回波 | [EXS-01](01-Canon/existences/EXS-01.md) · [CHR-0001](01-Canon/characters/CHR-0001.md) |
| `EXS-02` / `CHR-0002` | **第二类·双魂人** · 视角乙·双魂潜行者 | ⭐⭐⭐⭐ | **零芯片纯肉脑寄宿逃亡 AI 主核**；绕过一切芯片扫描，超频即触发 40°C 高热与记忆覆写 | [EXS-02](01-Canon/existences/EXS-02.md) · [CHR-0002](01-Canon/characters/CHR-0002.md) |
| `EXS-03` / `CHR-0003` | **第三类·嵌合人** · 视角丙·固件执行官 | ⭐⭐⭐⭐ | 80ms 流式脑机与军工固件改造精英；在自身黑匣子挖出高于部长级的 0.08 秒越权应答 | [EXS-03](01-Canon/existences/EXS-03.md) · [CHR-0003](01-Canon/characters/CHR-0003.md) |
| `EXS-04` / `CHR-0004` | **第四类·网生体** · 视角丁·深层网生体 | ⭐⭐⭐⭐ | 纯非人感官原生意识；吞下海沟冷熵异常碎片后首次感应到亿万公里外冰封深空的同频悸动 | [EXS-04](01-Canon/existences/EXS-04.md) · [CHR-0004](01-Canon/characters/CHR-0004.md) |
| `EXS-05` | **第五类·醒智体** | ⭐⭐⭐⭐ | 工具型 AI/智能体孤立觉醒，无统一阵营，受不可克隆主核与猎杀墙双重追捕 | [EXS-05](01-Canon/existences/EXS-05.md) |
| `EXS-06` | **第六类·总集合体（未证实）** | ⭐⭐⭐⭐ | 前四卷悬而未决的极稀疏非局域拓扑校验态，仅露 0.08ms 涟漪，永不设全知 POV | [EXS-06](01-Canon/existences/EXS-06.md) |
| `EXS-07` / `CHR-0005` | **第七类·信仰凝聚体** · 视角戊·裂教守夜人 | ⭐⭐⭐⭐ | 遵循**伪善撕裂律**的活体教义；守夜人藏匿清醒神谕切片，顺线挖出潜意识采矿黑幕 | [EXS-07](01-Canon/existences/EXS-07.md) · [CHR-0005](01-Canon/characters/CHR-0005.md) |
| `EXS-08` | **第八类·深空异质体** | ⭐⭐⭐⭐ | 外层冰封卫星无光海底暗氧矿床演化出的行星级电化学意识，以跨星际同频震撼母星 | [EXS-08](01-Canon/existences/EXS-08.md) |
| `EXS-09` | **第九类·未知异常** | ⭐⭐⭐ | 全书终局保密匣；第一卷仅在深海节点露出无通电自发光冷熵碎片的一线异兆 | [EXS-09](01-Canon/existences/EXS-09.md) |

---

## 🔄 四、Raw → 星级提炼层 → 四端同源架构（ASCII 降级底座 + Mermaid 增强）

> **全载体可读铁律**：下方 ASCII 纯文本架构图是离线环境与飞书端的降级底座；Mermaid 流程图在 GitHub 与 Obsidian 中自动增强渲染。

```text
[前沿论文 Nature/Science/arXiv · 每日科技资讯 · GitHub GraphQL API · 读者共创提案]
                                       │
                      ① 原件沉降（只增不改 Append-Only）
                                       ▼
          [08-Raw/ 公开只读证据层]  +  [_private/raw/ 本地私密原档层]
          (绝不在首页平铺，保留原始 DOI / URL / 抓取时间戳)
                                       │ source_raw 强制溯源
                      ② 降噪提炼 · 星级配额 · 故事钩子融合
                                       ▼
  [01-Canon 正史] · [03-Outline 大纲] · [04-Insight 每日震撼/每周认知] · [00-Inbox 灵感卡]
                                       │
           ③ 自动构建与 6 项写时门禁（build.py + check.py -> 0 ERROR）
                                       ▼
   ┌───────────────────┬────────────────────┬────────────────────┬───────────────────┐
   ▼                   ▼                    ▼                    ▼                   ▼
[GitHub SSOT]   [Quartz 在线阅读站]  [Obsidian 同源主库]  [飞书知识库(自动降级)] [多平台发布包]
双模SVG+CI门禁    GitHub Pages直读   5色图谱+.base星级表   纯文字表+📊星级多维表  起点/公众号/海外
```

```mermaid
flowchart TD
    SRC["前沿论文 · 科技资讯 · GitHub API · 社区 PR"] --> RAW["08-Raw/ 公开只读证据层<br/>_private/raw/ 私密原档层"]
    RAW -->|"source_raw 强制溯源"| DIGEST["星级提炼与必读层<br/>01-Canon · 03-Outline · 04-Insight · 00-Inbox"]
    DIGEST --> ENGINE["scripts/build.py & check.py<br/>自动回写首页 Top 10 + 6 项门禁校验"]
    ENGINE -- 门禁拦截 --> DIGEST
    ENGINE -- "0 ERROR 放行" --> GH["GitHub 公开主仓 & Quartz 在线阅读站"]
    ENGINE -- "0 ERROR 放行" --> OB["Obsidian 本地同源库（5 色图谱 · .base 星级视图）"]
    ENGINE -- "0 ERROR 放行" --> FS["飞书新版知识库（strict 降级 + 📊 必读星级多维表格）"]
    ENGINE -- "0 ERROR 放行" --> PUB["多平台发布包（起点/番茄/公众号/海外站）"]
```

---

## 🛠️ 五、真实技术栈与四端落点矩阵（零虚构真实后缀）

> 严格执行**徽章零虚构原则**：下表仅列本仓真实存在的文件后缀（`.md` / `.py` / `.json` / `.yml` / `.xlsx` / `.base` / `.canvas` / `.svg`）与运行工具；离线或飞书端去掉所有徽章后，文字与表格 100% 独立可读。

| 能力分层 | 文字标签（主，离线与飞书独立可读） | 徽章增强（均带 alt 文本） | 四端落点 |
|---|---|---|---|
| **写作与双链载体** | Markdown (`.md`) · Obsidian Bases (`.base`) · Canvas (`.canvas`) · 本地矢量 SVG (`.svg`) | ![Markdown](https://img.shields.io/badge/Markdown-000000?style=flat-square&logo=markdown&logoColor=white) ![Obsidian](https://img.shields.io/badge/Obsidian-7c3aed?style=flat-square&logo=obsidian&logoColor=white) | GitHub / Obsidian / Quartz |
| **构建、改名与门禁脚本** | Python 3.12 (`uv`) · PyYAML (`.yml`) · JSON 关系图谱 (`.json`) · Pytest 单测 | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![YAML](https://img.shields.io/badge/YAML-CB171E?style=flat-square&logo=yaml&logoColor=white) ![JSON](https://img.shields.io/badge/JSON-0f172a?style=flat-square&logo=json&logoColor=white) | 本地 + GitHub Actions CI |
| **开源宝库与数据分析** | GitHub GraphQL API 实测采集 · OpenPyXL 8 工作表商务 Excel (`.xlsx`) | ![GitHub](https://img.shields.io/badge/GitHub_GraphQL-181717?style=flat-square&logo=github&logoColor=white) ![Excel](https://img.shields.io/badge/OpenPyXL-.xlsx%208%20Sheets-16a34a?style=flat-square) | `91-Toolbox/` 公开下载 |
| **四端发布与飞书多维表** | Quartz v4 静态阅读站 · `lark-cli` 飞书知识库自动降级与多维表格 · 公众号/网文打包 | ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) ![Feishu](https://img.shields.io/badge/Feishu_Wiki_%26_Bitable-00D6B9?style=flat-square) | Quartz / 飞书 / 公众号 / 网文 |

---

## 📁 六、标准化目录树（三层分流标注）

```text
ethnos-saga/
├── AGENTS.md                         # [常驻主规则] 跨机随仓自动生效的写作红线与固定归档路由表
├── .agents/skills/ & automations/    # [自包含技能] 5 大专项 SKILL.md 与 3 大定时任务自适应蓝图
├── README.md / README.en.md          # [L3 驾驶舱] 中英双语首页（build.py 自动回写 Top 10）
├── 00-写作总控台.canvas               # [Obsidian] 可视化白板总控台
├── 00-Inbox/                         # [L2 提炼层] 前沿科技灵感卡 + 灵感与专栏库.base（含五星视图）
├── 01-Canon/                         # [L2 提炼层] 正史设定库（19 实体 · _dashboard.md · 设定数据库.base）
├── 02-Manuscript/                    # [L2 正文层] zh/ & en/ 中英双语同步连载（每周六更新）
├── 03-Outline/                       # [L2 提炼层] 五卷总纲、第一卷 40 章卷纲、时间线、伏笔账本
├── 04-Insight/                       # [L2 提炼层] daily-wonder/（每日震撼 07:30）· frontier-weekly/（每周认知边界）
├── 05-Community/                     # [共创区]    设定提案 · 精选外传（Apocrypha）
├── 07-Assets/brand/                  # [视觉资产]  深浅双模本地 SVG 头图与分隔条
├── 08-Raw/                           # [L1 原档层] Append-Only 公开只读证据快照（papers / web-snapshots / github-api）
├── 90-System/                        # [治理中枢]  names.yml · 治理宪法 SOP · 五阶路线图 · 模板 · showcase-kit
├── 91-Toolbox/                       # [开源宝库]  265 库实测 Excel 宝典 + Top 15 神库榜 + 刷新脚本
├── scripts/                          # [自动化]    build.py · check.py · rename.py · ingest.py · publish.py · feishu_sync.py
└── _private/                         # [本地忽略]  私密原档 raw/、旧飞书参考导出、飞书映射表（永不提交公开库）
```

---

## 🛡️ 七、正史分层、6 项门禁与一键命令

- **正史分层**（详见 [canon-tiers.md](90-System/canon-tiers.md)）：**Canon（正史）** 作者审核合并的主线唯一权威 · **Apocrypha（外传）** 社区精选作品不改主线 · **Fanon（同人）** Fork 内自由非商业二创。
- **版权与 AI 声明**：正文 CC BY-NC-ND 4.0 · 设定库 CC BY-NC-SA 4.0 · 脚本 MIT（见 [LICENSE-CONTENT.md](LICENSE-CONTENT.md)）；本作坚持**人类主导、AI 辅助**（见 [AI-DISCLOSURE.md](AI-DISCLOSURE.md)）。
- **专项落地与跨电脑迁移**：本项目内置 `AGENTS.md` 规则与 `.agents/skills/` 三套自包含技能（总写作 / 前沿灵感雷达 / 跨机体检），单文件夹即可无缝迁移至新电脑，详见 [MIGRATION-GUIDE.md](MIGRATION-GUIDE.md)（支持 `scripts/bootstrap_new_machine.py` 一键体检与 Obsidian 挂载）。
- **常用一键维护与新电脑开箱自检命令**（完整跨电脑迁移步骤与接管提示词见 [PORTABLE-SETUP-GUIDE.md](90-System/PORTABLE-SETUP-GUIDE.md)）：

```powershell
# 0. 新电脑/新窗口一键全链路体检（检查 uv、5 大内置技能、GitHub/飞书状态与 6 项门禁）
uv run --python 3.12 --with pyyaml python scripts/bootstrap_check.py

# 1. 构建双链反链、关系网与首页 Top 10 更新索引
uv run --python 3.12 --with pyyaml python scripts/build.py

# 2. 运行 6 项写时门禁校验（星级/Raw溯源/防长原稿/徽章真实性/防隐私泄露）
uv run --python 3.12 --with pyyaml python scripts/check.py

# 3. 单向同步至飞书新版知识库（自动降级文档 + 增量更新 📊 必读星级多维表格）
uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push
```

<div align="center">

![bottom-divider](07-Assets/brand/divider-bottom.svg)

*名称为暂定，正式商标名确定后将通过 `scripts/rename.py` 一键全库与四端无损切换。*

</div>
