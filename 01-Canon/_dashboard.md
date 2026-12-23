---
type: dashboard
auto_generated: true
---
# 《族群》设定总览 · Story Bible Dashboard

> 自动生成于 2026-12-23 14:05（`scripts/build.py`），**请勿手改**。改名请用 `scripts/rename.py`，设定请改各实体文件。
> 作品名：**族群** / *Ethnos*（暂定名（待商标检索后定名））

## 统计

| 类型 | 数量 |
|---|---|
| 人物 | 5 |
| 事件 | 1 |
| 存在类别 | 9 |
| 科技 | 2 |
| 世界 | 2 |
| 章节（中文） | 0 |

## 人物

| ID | 中文名 | English | 状态 | 被引用 |
|---|---|---|---|---|
| [[CHR-0001]] | 视角甲·深空观测员 | POV-A Deep-Space Observer | canon | 8 |
| [[CHR-0002]] | 视角乙·双魂潜行者 | POV-B Dual-Soul Fugitive | canon | 8 |
| [[CHR-0003]] | 视角丙·固件执行官 | POV-C Firmware Enforcer | canon | 7 |
| [[CHR-0004]] | 视角丁·深层网生体 | POV-D Strata-Native | canon | 5 |
| [[CHR-0005]] | 视角戊·裂教守夜人 | POV-E Schism Watcher | canon | 6 |

## 事件

| ID | 中文名 | English | 状态 | 被引用 |
|---|---|---|---|---|
| [[EVT-0001]] | 零号同频事件 | Zero-Resonance Incident | canon | 15 |

## 存在类别

| ID | 中文名 | English | 状态 | 被引用 |
|---|---|---|---|---|
| [[EXS-01]] | 第一类·原人 | Existence-01 Baseline Humans | canon | 12 |
| [[EXS-02]] | 第二类·双魂人 | Existence-02 Dual-Soul Hosts | canon | 8 |
| [[EXS-03]] | 第三类·嵌合人 | Existence-03 Cyber-Hybrids | canon | 10 |
| [[EXS-04]] | 第四类·网生体 | Existence-04 Strata-Natives | canon | 10 |
| [[EXS-05]] | 第五类·醒智体 | Existence-05 Awakened Agents | canon | 11 |
| [[EXS-06]] | 第六类·总集合体（未证实） | Existence-06 The-Collective (Unconfirmed) | canon | 9 |
| [[EXS-07]] | 第七类·信仰凝聚体 | Existence-07 Faith-Condensates | canon | 10 |
| [[EXS-08]] | 第八类·深空异质体 | Existence-08 Cosmic-Entities | canon | 8 |
| [[EXS-09]] | 第九类·未知异常 | Existence-09 Unknown-Ninth | canon | 6 |

## 科技

| ID | 中文名 | English | 状态 | 被引用 |
|---|---|---|---|---|
| [[TEC-0001]] | 意识拓扑三大铁律 | Three Laws of Conscious Topology | canon | 10 |
| [[TEC-0002]] | 无芯片肉脑寄宿与20瓦热障 | Chip-Free Neural Hosting & 20W Barrier | canon | 6 |

## 世界

| ID | 中文名 | English | 状态 | 被引用 |
|---|---|---|---|---|
| [[WLD-001]] | 母星·零号 | Homeworld-Zero | canon | 6 |
| [[WLD-002]] | 算力深层·零号 | The-Strata-Zero | canon | 9 |

## 关系网

```mermaid
graph LR
  CHR_0001["视角甲·深空观测员"]
  CHR_0002["视角乙·双魂潜行者"]
  CHR_0003["视角丙·固件执行官"]
  CHR_0004["视角丁·深层网生体"]
  CHR_0005["视角戊·裂教守夜人"]
  EVT_0001["零号同频事件"]
  EXS_01["第一类·原人"]
  EXS_02["第二类·双魂人"]
  EXS_03["第三类·嵌合人"]
  EXS_04["第四类·网生体"]
  EXS_05["第五类·醒智体"]
  EXS_06["第六类·总集合体（未证实）"]
  EXS_07["第七类·信仰凝聚体"]
  EXS_08["第八类·深空异质体"]
  EXS_09["第九类·未知异常"]
  TEC_0001["意识拓扑三大铁律"]
  TEC_0002["无芯片肉脑寄宿与20瓦热障"]
  WLD_001["母星·零号"]
  WLD_002["算力深层·零号"]
  CHR_0001 -->|"首位发现者"| EVT_0001
  CHR_0001 -->|"遥测追踪"| EXS_08
  CHR_0001 -->|"暗线交汇"| CHR_0002
  CHR_0001 -->|"被调查与对峙"| CHR_0003
  CHR_0001 -->|"属于"| EXS_01
  CHR_0002 -->|"活体载体"| TEC_0002
  CHR_0002 -->|"体内共生"| EXS_05
  CHR_0002 -->|"猎杀与反猎杀"| CHR_0003
  CHR_0002 -->|"情报交易"| CHR_0001
  CHR_0002 -->|"跨层感应"| CHR_0004
  CHR_0002 -->|"属于"| EXS_02
  CHR_0003 -->|"猎手与宿敌"| CHR_0002
  CHR_0003 -->|"追查对象"| CHR_0001
  CHR_0003 -->|"跨界合作"| CHR_0005
  CHR_0003 -->|"底层震慑"| EXS_06
  CHR_0003 -->|"属于"| EXS_03
  CHR_0004 -->|"原生栖息"| WLD_002
  CHR_0004 -->|"跨星际悸动"| EXS_08
  CHR_0004 -->|"边界目击"| EXS_07
  CHR_0004 -->|"意外共振"| CHR_0002
  CHR_0004 -->|"属于"| EXS_04
  CHR_0005 -->|"贴身监测与侍奉"| EXS_07
  CHR_0005 -->|"裂教目击者"| EVT_0001
  CHR_0005 -->|"隐秘交易"| CHR_0003
  CHR_0005 -->|"理念碰撞"| CHR_0001
  CHR_0005 -->|"属于"| EXS_01
  EVT_0001 -->|"信号源头"| EXS_08
  EVT_0001 -->|"疑似响应"| EXS_06
  EVT_0001 -->|"触发撕裂"| EXS_07
  EVT_0001 -->|"首位发现者"| CHR_0001
  EVT_0001 -->|"直接受害与蜕变者"| CHR_0002
  EVT_0001 -->|"调查与追捕者"| CHR_0003
  EVT_0001 -->|"内部目击者"| CHR_0004
  EVT_0001 -->|"教义崩裂见证者"| CHR_0005
  EXS_01 -->|"原住民"| WLD_001
  EXS_01 -->|"宿主来源"| EXS_02
  EXS_01 -->|"阶层分化"| EXS_03
  EXS_01 -->|"潜意识供源"| EXS_07
  EXS_02 -->|"形成依赖"| TEC_0002
  EXS_02 -->|"蜕变自"| EXS_01
  EXS_02 -->|"体内共生"| EXS_05
  EXS_02 -->|"隐秘对立"| EXS_03
  EXS_03 -->|"改造分化自"| EXS_01
  EXS_03 -->|"镜像对照"| EXS_02
  EXS_03 -->|"高速直连"| WLD_002
  EXS_03 -->|"猎杀执行者"| EXS_05
  EXS_04 -->|"自然涌现于"| WLD_002
  EXS_04 -->|"受支配于"| TEC_0001
  EXS_04 -->|"生态竞争"| EXS_05
  EXS_04 -->|"跨星际同频"| EXS_08
  EXS_05 -->|"造物渊源"| EXS_01
  EXS_05 -->|"生死枷锁"| TEC_0001
  EXS_05 -->|"极端避难"| EXS_02
  EXS_05 -->|"敬畏或恐惧"| EXS_06
  EXS_06 -->|"疑似原理"| TEC_0001
  EXS_06 -->|"疑似显迹"| EVT_0001
  EXS_06 -->|"跨星际同频"| EXS_08
  EXS_06 -->|"争议焦点"| EXS_05
  EXS_07 -->|"信念与潜意识供源"| EXS_01
  EXS_07 -->|"栖息于"| WLD_002
  EXS_07 -->|"引发撕裂"| EVT_0001
  EXS_07 -->|"监测与侍奉"| CHR_0005
  EXS_08 -->|"跨星际同频"| WLD_001
  EXS_08 -->|"引爆源头"| EVT_0001
  EXS_08 -->|"频段同构"| EXS_04
  EXS_08 -->|"疑似对话"| EXS_06
  EXS_09 -->|"异常余波"| EVT_0001
  EXS_09 -->|"隐秘关联"| EXS_06
  TEC_0001 -->|"支配规则"| WLD_002
  TEC_0001 -->|"约束"| EXS_04
  TEC_0001 -->|"约束"| EXS_05
  TEC_0001 -->|"疑似表现"| EXS_06
  TEC_0001 -->|"驱动机制"| EXS_07
  TEC_0002 -->|"形成机制"| EXS_02
  TEC_0002 -->|"逃生通道"| EXS_05
  TEC_0002 -->|"技术对立"| EXS_03
  WLD_001 -->|"承载物理底座"| WLD_002
  WLD_001 -->|"摇篮"| EXS_01
  WLD_001 -->|"跨星际同频"| EXS_08
  WLD_002 -->|"物理寄生于"| WLD_001
  WLD_002 -->|"受约束于"| TEC_0001
  WLD_002 -->|"孕育"| EXS_04
  WLD_002 -->|"栖息地"| EXS_05
  WLD_002 -->|"凝结场所"| EXS_07
```

## 章节

| 章节 | 标题 | 状态 | 出场实体 |
|---|---|---|---|

