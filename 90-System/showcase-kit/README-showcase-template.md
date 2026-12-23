<!-- 通用公开专题库首页样板模板（ethnos-saga 样板间沉淀，可供其他工作组像素级对齐） -->
<div align="center">

![top-divider](assets/divider-top.svg)

# 🌌 <工作组 / 公开专题库名称>

**<一句话副标题 · 核心领域 · 三端同源（GitHub / Obsidian / 飞书）>**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="<专题库名称> 深浅双模横幅" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <img src="https://img.shields.io/badge/Status-Active-16a34a?style=flat-square" alt="状态：持续更新" />
  <img src="https://img.shields.io/badge/SSOT-Markdown-0f172a?style=flat-square" alt="单一真源：Markdown" />
  <img src="https://img.shields.io/badge/Python-3.12%20(uv)-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12 (uv)" />
</p>

</div>

> **一句话定位**：<明确说明本库解决什么问题、Raw/提炼如何分层、三端如何同步。>

---

## ⭐ 一、必读快速入口（Reading Roadmap — 先看这 3~5 篇）

| 顺位 | 必读星级 | 核心文档（点击直读） | 30 秒看懂价值 |
|---:|:---:|---|---|
| **01** | ⭐⭐⭐⭐⭐ | [**《核心路线图》**](wiki/roadmap.md) | 解决“收藏吃灰”，30 分钟掌握全貌 |

---

## 📰 二、最新更新速览（倒序 Top 10 自动回写）

<!-- AUTO:LATEST_UPDATES START -->
| 日期 | 栏目 | 必读星级 | 标题（点击直读） | 30 秒一句话亮点 |
|---|---|---|---|---|
| `YYYY-MM-DD` | 每日简报 | ⭐⭐⭐⭐⭐ | [示例条目](daily/YYYY-MM-DD.md) | 自动脚本回写，禁止手改 |
<!-- AUTO:LATEST_UPDATES END -->

---

## 🔄 三、Raw → 提炼层 → 三端同源架构（ASCII 降级底座 + Mermaid 增强）

```text
[外部信源] -> [raw/ 只读归档] -> [wiki/ & daily/ 星级提炼] -> [Lint 门禁] -> GitHub / Obsidian / 飞书(降级+多维表)
```

```mermaid
flowchart LR
  R["raw/ 只读证据层"] --> W["wiki/ & daily/ 星级提炼层"]
  W --> L{"Lint 6项门禁"}
  L --> G["GitHub SSOT"]
  L --> O["Obsidian 双链"]
  L --> F["飞书降级文档 + 多维表格"]
```

---

## 🛠️ 四、真实技术栈与三端落点矩阵（零虚构真实后缀）

| 能力域 | 文字标签（主，离线与飞书可读） | 徽章增强（带 alt） | 三端落点 |
|---|---|---|---|
| **核心文档** | Markdown · YAML · JSON | ![Markdown](https://img.shields.io/badge/Markdown-000000?style=flat-square&logo=markdown&logoColor=white) | GitHub / Obsidian / 飞书 |
| **自动化脚本** | Python 3.12 (`uv`) | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) | 本地 + GitHub Actions |

---

<div align="center">

![bottom-divider](assets/divider-bottom.svg)

*单一真源 · 原件可溯 · 三端同源不走样*

</div>
