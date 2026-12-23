---
type: toolbox
title: "GitHub 宝库 · 265 库写作共创全链路开源工具总览"
date: "2026-12-23"
stars: 5
summary: "经 GitHub GraphQL API 100% 实测筛选的 265 个近半年活跃开源工具（27 方向）与 Top 15 零显卡必用神库榜。"
source_raw: "08-Raw/github-api/2026-12-23-radar-265-provenance.json"
status: canon
---
# 🧰 GitHub 宝库 · 《族群》写作共创全链路开源工具总览

> **完整 8 工作表商务版 Excel 下载**：[`91-Toolbox/GitHub宝库_写作共创全链路.xlsx`](GitHub宝库_写作共创全链路.xlsx)
> **数据采集时间**：`2026-12-23 03:03:41 UTC`（100% GitHub GraphQL API 实测，原始溯源见 [`08-Raw/github-api/2026-12-23-radar-265-provenance.json`](../08-Raw/github-api/2026-12-23-radar-265-provenance.json)）
> **严格准入红线（仿 `terryum/awesome-deep-learning-papers` 配额制）**：4,908 个候选库实测筛选 → 仅保留近 6 个月有推送（`pushed >= 2026-06-23`）且未归档的 **265 个活跃王牌库（27 方向）**，另附 **308 组检索词矩阵** 与 **60 个实测淘汰避坑名库**。

## 一键刷新最新星标数据

```powershell
uv run --python 3.12 --with openpyxl python 91-Toolbox/refresh_github_radar.py
```

---

## ⭐ Top 15 镇馆必用神库卡片榜（⭐⭐⭐⭐⭐ S 级精选，30 秒扫读）

> 借鉴 `HelloGitHub` 卡片式筛选，从 265 库中严选 15 个对本机 **Windows + 32G 内存 + Intel Arc 2G 核显** 最友好、即装即用的全链路核心武器：

| 顺位 | 星级 | 仓库名称（实测 Stars） | 闭环环节 | 30 秒核心亮点与本机适配 |
|---:|:---:|---|---|---|
| **01** | ⭐⭐⭐⭐⭐ | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) (`223,157★`) | ① 灵感采集 | 把复杂 JS 网页一键转成干净 LLM Markdown，零显卡 API 直出 |
| **02** | ⭐⭐⭐⭐⭐ | [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) (`217,601★`) | ① 灵感采集 | 全网视频/字幕/音频无损下载神器，本机 CPU 秒级运行 |
| **03** | ⭐⭐⭐⭐⭐ | [n8n-io/n8n](https://github.com/n8n-io/n8n) (`215,007★`) | ⑦ 自动化编排 | 可视化定时工作流引擎，串联 RSS、飞书与 GitHub 自动触发 |
| **04** | ⭐⭐⭐⭐⭐ | [anthropics/skills](https://github.com/anthropics/skills) (`210,976★`) | ⑦ Agent 技能 | 标准化 Agent Skills 规范与精选技能参考库 |
| **05** | ⭐⭐⭐⭐⭐ | [microsoft/markitdown](https://github.com/microsoft/markitdown) (`203,757★`) | ① 灵感采集 | PDF/Office/音频转干净 Markdown，零显卡本地轻量直跑 |
| **06** | ⭐⭐⭐⭐⭐ | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) (`164,057★`) | ② 设定与图谱 | 文本/代码库一键构建可查询知识图谱与社区聚类 |
| **07** | ⭐⭐⭐⭐⭐ | [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) (`91,623★`) | ② 设定与图谱 | 纯文本绘制角色关系网、时间线与架构图，GitHub/Obsidian 原生渲染 |
| **08** | ⭐⭐⭐⭐⭐ | [blader/humanizer](https://github.com/blader/humanizer) (`83,619★`) | ③ 写作润色 | 专门消除 AI 模板腔与套话，提升中文与英文长篇文学质感 |
| **09** | ⭐⭐⭐⭐⭐ | [typst/typst](https://github.com/typst/typst) (`58,040★`) | ⑥ 电子书出版 | 现代毫秒级排版引擎，把长篇 Markdown 一键排成出版级 PDF |
| **10** | ⭐⭐⭐⭐⭐ | [DIYgod/RSSHub](https://github.com/DIYgod/RSSHub) (`47,762★`) | ① 灵感采集 | 万物皆可 RSS，为 12 领域前沿科技雷达提供稳定信源订阅 |
| **11** | ⭐⭐⭐⭐⭐ | [jgm/pandoc](https://github.com/jgm/pandoc) (`47,348★`) | ⑥ 电子书出版 | Markdown 转 EPUB/DOCX/PDF 的行业事实标准，零显卡秒转 |
| **12** | ⭐⭐⭐⭐⭐ | [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) (`41,283★`) | ④ 防吃书记忆 | 轻量图谱增强 RAG，百万字长篇设定一致性检索利器 |
| **13** | ⭐⭐⭐⭐⭐ | [PDFMathTranslate/PDFMathTranslate](https://github.com/PDFMathTranslate/PDFMathTranslate) (`39,184★`) | ⑤ 多语种翻译 | 保留公式与版式的双语论文精翻工具，速读 Nature/arXiv 前沿论文 |
| **14** | ⭐⭐⭐⭐⭐ | [larksuite/cli](https://github.com/larksuite/cli) (`18,470★`) | ⑥ 飞书同步 | 飞书官方 Go 原生 CLI，驱动本库知识库与多维表格自动同步 |
| **15** | ⭐⭐⭐⭐⭐ | [sparanoid/chinese-copywriting-guidelines](https://github.com/sparanoid/chinese-copywriting-guidelines) (`15,897★`) | ④ 文风校对 | 中文文案排版指北，规范中英文混排空格、标点与数字格式 |

---

## 27 大方向精选代表库速查

| 方向 | 闭环阶段 | 入选数 | Top 代表库（实时 ★） |
|---|---|---|---|
| **D01 知识库与双链笔记** | ②设定与图谱 | 10 | [toeverything/AFFiNE](https://github.com/toeverything/AFFiNE) (83,217★) · [AppFlowy-IO/AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) (80,807★) · [usememos/memos](https://github.com/usememos/memos) (65,249★) |
| **D02 Obsidian 插件与生态** | ②设定与图谱 | 12 | [obsidianmd/obsidian-releases](https://github.com/obsidianmd/obsidian-releases) (24,389★) · [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) (17,287★) · [YishenTu/claudian](https://github.com/YishenTu/claudian) (16,362★) |
| **D03 小说与世界观写作工具** | ③AI辅助写作 | 10 | [zenstory-ai/oh-story](https://github.com/zenstory-ai/oh-story) (9,691★) · [Azgaar/Fantasy-Map-Generator](https://github.com/Azgaar/Fantasy-Map-Generator) (6,313★) · [inkle/ink](https://github.com/inkle/ink) (5,169★) |
| **D04 AI 长篇写作与写作智能体** | ③AI辅助写作 | 11 | [blader/humanizer](https://github.com/blader/humanizer) (83,619★) · [linshenkx/prompt-optimizer](https://github.com/linshenkx/prompt-optimizer) (43,995★) · [SillyTavern/SillyTavern](https://github.com/SillyTavern/SillyTavern) (37,057★) |
| **D05 角色关系网与知识图谱** | ②设定与图谱 | 10 | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) (164,057★) · [mermaid-js/mermaid](https://github.com/mermaid-js/mermaid) (91,623★) · [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) (41,283★) |
| **D06 RAG 与长期记忆（设定一致性）** | ④校对与一致性 | 10 | [open-webui/open-webui](https://github.com/open-webui/open-webui) (161,778★) · [langchain-ai/langchain](https://github.com/langchain-ai/langchain) (151,111★) · [infiniflow/ragflow](https://github.com/infiniflow/ragflow) (95,806★) |
| **D07 飞书 / Lark 生态** | ⑥多平台发布与多模态 | 9 | [langbot-app/LangBot](https://github.com/langbot-app/LangBot) (26,668★) · [larksuite/cli](https://github.com/larksuite/cli) (18,470★) · [NanmiCoder/cc-haha](https://github.com/NanmiCoder/cc-haha) (15,911★) |
| **D08 公众号排版与多平台分发** | ⑥多平台发布与多模态 | 10 | [binarywang/WxJava](https://github.com/binarywang/WxJava) (33,244★) · [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) (24,865★) · [xpzouying/xiaohongshu-mcp](https://github.com/xpzouying/xiaohongshu-mcp) (17,860★) |
| **D09 静态站点与数字花园发布** | ⑥多平台发布与多模态 | 10 | [gohugoio/hugo](https://github.com/gohugoio/hugo) (90,835★) · [meta/docusaurus](https://github.com/meta/docusaurus) (66,987★) · [withastro/astro](https://github.com/withastro/astro) (64,823★) |
| **D10 翻译与本地化（多语种发布）** | ⑤多语种翻译 | 10 | [PDFMathTranslate/PDFMathTranslate](https://github.com/PDFMathTranslate/PDFMathTranslate) (39,184★) · [immersive-translate/immersive-translate](https://github.com/immersive-translate/immersive-translate) (20,103★) · [LibreTranslate/LibreTranslate](https://github.com/LibreTranslate/LibreTranslate) (18,113★) |
| **D11 中文文风校对与写作质量** | ④校对与一致性 | 10 | [sparanoid/chinese-copywriting-guidelines](https://github.com/sparanoid/chinese-copywriting-guidelines) (15,897★) · [languagetool-org/languagetool](https://github.com/languagetool-org/languagetool) (15,389★) · [vale-cli/vale](https://github.com/vale-cli/vale) (6,566★) |
| **D12 社区共创与开源治理** | ⑦社区共创与CI治理 | 8 | [github/opensource.guide](https://github.com/github/opensource.guide) (15,891★) · [probot/probot](https://github.com/probot/probot) (9,655★) · [all-contributors/allcontributors.org](https://github.com/all-contributors/allcontributors.org) (8,136★) |
| **D13 CI 质量与内容自动化** | ⑦社区共创与CI治理 | 10 | [nektos/act](https://github.com/nektos/act) (72,991★) · [semantic-release/semantic-release](https://github.com/semantic-release/semantic-release) (24,243★) · [renovatebot/renovate](https://github.com/renovatebot/renovate) (23,620★) |
| **D14 RSS 与资讯雷达** | ①灵感采集 | 10 | [huginn/huginn](https://github.com/huginn/huginn) (50,867★) · [DIYgod/RSSHub](https://github.com/DIYgod/RSSHub) (47,762★) · [RSSNext/Folo](https://github.com/RSSNext/Folo) (39,543★) |
| **D15 网页与视频内容提取** | ①灵感采集 | 12 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) (223,157★) · [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) (217,601★) · [microsoft/markitdown](https://github.com/microsoft/markitdown) (203,757★) |
| **D16 前沿科技 Awesome·AI 与智能体** | ①灵感采集 | 10 | [f/prompts.chat](https://github.com/f/prompts.chat) (180,589★) · [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) (148,946★) · [rasbt/LLMs-from-scratch](https://github.com/rasbt/LLMs-from-scratch) (110,399★) |
| **D17 前沿科技 Awesome·机器人 航天 脑机 密码学** | ①灵感采集 | 12 | [commaai/openpilot](https://github.com/commaai/openpilot) (66,579★) · [Genesis-Embodied-AI/genesis-world](https://github.com/Genesis-Embodied-AI/genesis-world) (30,512★) · [huggingface/lerobot](https://github.com/huggingface/lerobot) (29,641★) |
| **D18 前沿科技 Awesome·AI for Science** | ①灵感采集 | 12 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) (61,405★) · [kaixindelele/ChatPaper](https://github.com/kaixindelele/ChatPaper) (20,073★) · [SakanaAI/AI-Scientist](https://github.com/SakanaAI/AI-Scientist) (15,172★) |
| **D19 插画封面与概念图生成** | ⑥多平台发布与多模态 | 9 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) (152,570★) · [storytold/artcraft](https://github.com/storytold/artcraft) (44,149★) · [Anil-matcha/Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI) (39,842★) |
| **D20 短视频与章节视频生成** | ⑥多平台发布与多模态 | 10 | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) (150,372★) · [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) (90,469★) · [remotion-dev/remotion](https://github.com/remotion-dev/remotion) (81,001★) |
| **D21 TTS 有声书与配音** | ⑥多平台发布与多模态 | 10 | [debpalash/VoiceStudio](https://github.com/debpalash/VoiceStudio) (134,227★) · [bilibili/GPT-SoVITS](https://github.com/bilibili/GPT-SoVITS) (65,342★) · [microsoft/VibeVoice](https://github.com/microsoft/VibeVoice) (57,895★) |
| **D22 漫画分镜与视觉叙事** | ⑥多平台发布与多模态 | 8 | [HBAI-Ltd/Toonflow-app](https://github.com/HBAI-Ltd/Toonflow-app) (25,046★) · [Kareadita/Kavita](https://github.com/Kareadita/Kavita) (12,366★) · [zyddnys/manga-image-translator](https://github.com/zyddnys/manga-image-translator) (10,810★) |
| **D23 MCP 与 Agent Skills** | ⑦社区共创与CI治理 | 12 | [anthropics/skills](https://github.com/anthropics/skills) (210,976★) · [anthropics/claude-code](https://github.com/anthropics/claude-code) (160,155★) · [openai/codex](https://github.com/openai/codex) (139,690★) |
| **D24 自动化编排与定时工作流** | ⑦社区共创与CI治理 | 10 | [n8n-io/n8n](https://github.com/n8n-io/n8n) (215,007★) · [langgenius/dify](https://github.com/langgenius/dify) (163,560★) · [langflow-ai/langflow](https://github.com/langflow-ai/langflow) (157,442★) |
| **D25 写作与创作 Awesome 总清单** | ①灵感采集 | 8 | [sindresorhus/awesome](https://github.com/sindresorhus/awesome) (556,974★) · [hehonghui/awesome-english-ebooks](https://github.com/hehonghui/awesome-english-ebooks) (40,649★) · [Leey21/awesome-ai-research-writing](https://github.com/Leey21/awesome-ai-research-writing) (36,886★) |
| **D26 电子书与多格式出版** | ⑥多平台发布与多模态 | 9 | [typst/typst](https://github.com/typst/typst) (58,040★) · [jgm/pandoc](https://github.com/jgm/pandoc) (47,348★) · [koreader/koreader](https://github.com/koreader/koreader) (31,976★) |
| **D27 商标品牌与命名** | ②设定与图谱 | 3 | [faker-ruby/faker](https://github.com/faker-ruby/faker) (11,949★) · [phpDocumentor/TypeResolver](https://github.com/phpDocumentor/TypeResolver) (9,142★) · [Nutlope/logocreator](https://github.com/Nutlope/logocreator) (9,041★) |

## 10 条推荐自动化闭环组合

| 链路 | 名称 | 核心组合 | 本机适配 |
|---|---|---|---|
| 链路 01 | **单一真源双链写作底座** | Obsidian + Vinzent03/obsidian-git + SilentVoid13/Templater + platers/obsidian-linter + scripts/build.py & rename.py | ✅ 本机零显卡全速直跑 |
| 链路 02 | **全球共创门户与公开知识图谱站** | GitHub + jackyzha0/quartz + .github/workflows/pages.yml + cla-assistant/cla-assistant + lycheeverse/lychee | ✅ 全云端 GitHub Actions 零本机消耗 |
| 链路 03 | **飞书新知识库自动发布与评论回流** | larksuite/cli + scripts/feishu_sync.py + 飞书多维表格 + GitHub Issues | ✅ 本机零显卡直跑 (Go 原生二进制) |
| 链路 04 | **微信公众号精美排版 + 网文多平台分发** | doocs/md + scripts/publish.py + wechat-article/wechat-article-exporter + wechatsync/Wechatsync | ✅ 本机零显卡直跑 (Python + 浏览器) |
| 链路 05 | **前沿科技灵感采集与视频论文转卡片** | DIYgod/RSSHub + RSSNext/Folo + firecrawl/firecrawl + microsoft/markitdown + yt-dlp/yt-dlp + scripts/ingest.py | ✅ 本机 CPU 轻量直跑（视频转写用 faster-whisper/whisper.cpp CPU 版） |
| 链路 06 | **百万字长篇设定一致性与防吃书记忆** | HKUDS/LightRAG + getzep/graphiti + mem0ai/mem0 + huacnlee/autocorrect + vale-cli/vale + scripts/check.py & lint_style.py | ✅ 本机直跑 (LLM 推理走云端 API，向量/图谱索引轻量存本地) |
| 链路 07 | **中英双语同步与多国语言电子书出版** | 90-System/names.yml + immersive-translate/immersive-translate + funstory-ai/BabelDOC + yihong0618/bilingual_book_maker + jgm/pandoc + typst/typst | ✅ 本机零显卡直跑 (翻译走云端 LLM API，Pandoc/Typst 本机秒级排版) |
| 链路 08 | **小红书视觉卡与角色/世界概念图生成** | Comfy-Org/ComfyUI (云端) + vercel/satori + scripts/publish.py (xiaohongshu_cards.html) + baoyu-xhs-images | ☁️ 生图模型走云端 API/算力；HTML/Satori 卡片本机零显卡直出 |
| 链路 09 | **60 秒章节预告短视频与多角色有声书** | harry0703/MoneyPrinterTurbo + remotion-dev/remotion + FunAudioLLM/CosyVoice / hexgrad/kokoro + DrewThomasson/ebook2audiobook | ⚡ Kokoro/轻量 TTS 可本机 CPU 跑；Wan2.2/可灵视频生成必须走云 API |
| 链路 10 | **每日震撼 & 每周认知边界记忆型定时引擎** | Antigravity Scheduled Automations (ethnos-daily-wonder & ethnos-weekly-frontier) + 04-Insight/_learning-log.md + GitHub + 飞书 | ✅ 本机零显卡后台定时运行（Antigravity 运行期间触发） |
