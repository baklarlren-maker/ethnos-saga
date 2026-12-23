# -*- coding: utf-8 -*-
"""GitHub 宝库：方向 × 检索关键词矩阵（单一来源，harvest 与 Excel 共用）。
GitHub 仓库搜索对多词是 AND 匹配 name/description/topics，故每条 query 控制在 1–3 个词。
脚本统一追加：pushed:>=CUTOFF archived:false stars:>=100 sort:stars-desc
"""

CUTOFF = "2026-06-23"  # 近 6 个月有 push

DIRECTIONS = [
    {"id": "D01", "name": "知识库与双链笔记", "min_stars": 3000, "queries": [
        "knowledge base", "second brain", "pkm", "zettelkasten", "backlinks", "note-taking", "outliner",
        "local-first notes", "topic:pkm", "topic:knowledge-management", "topic:note-taking", "logseq", "笔记"]},
    {"id": "D02", "name": "Obsidian 插件与生态", "min_stars": 800, "queries": [
        "topic:obsidian-plugin", "obsidian plugin", "obsidian", "topic:obsidian", "obsidian ai",
        "obsidian publish", "obsidian sync", "obsidian mcp", "obsidian skills", "awesome obsidian", "obsidian vault"]},
    {"id": "D03", "name": "小说与世界观写作工具", "min_stars": 300, "queries": [
        "novel writing", "fiction writing", "worldbuilding", "story planning", "manuscript", "screenwriting",
        "topic:worldbuilding", "topic:creative-writing", "topic:writing-tool", "interactive fiction",
        "fantasy map", "writing app", "写作 软件", "小说 写作"]},
    {"id": "D04", "name": "AI 长篇写作与写作智能体", "min_stars": 500, "queries": [
        "ai novel", "novel generator", "story generation", "ai writing", "ai writer", "long writing llm",
        "storytelling llm", "roleplay llm", "character card", "AI 小说", "网文", "小说 生成", "topic:ai-writing",
        "creative writing llm", "fiction llm"]},
    {"id": "D05", "name": "角色关系网与知识图谱", "min_stars": 1000, "queries": [
        "knowledge graph", "graphrag", "graph rag", "topic:knowledge-graph", "graph visualization",
        "network visualization", "mind map", "mindmap", "family tree", "entity extraction", "graph database"]},
    {"id": "D06", "name": "RAG 与长期记忆（设定一致性）", "min_stars": 3000, "queries": [
        "rag", "topic:rag", "agent memory", "llm memory", "long-term memory", "vector database",
        "retrieval augmented", "chat documents", "memory layer"]},
    {"id": "D07", "name": "飞书 / Lark 生态", "min_stars": 100, "queries": [
        "feishu", "lark", "larksuite", "飞书", "feishu docs", "feishu bot", "feishu mcp", "飞书 文档",
        "飞书 机器人", "lark openapi"]},
    {"id": "D08", "name": "公众号排版与多平台分发", "min_stars": 200, "queries": [
        "公众号", "微信公众号", "wechat markdown", "wechat editor", "wechat official", "多平台 发布",
        "一键 发布", "cross post", "multi platform publish", "自媒体", "小红书", "知乎"]},
    {"id": "D09", "name": "静态站点与数字花园发布", "min_stars": 3000, "queries": [
        "static site generator", "digital garden", "documentation site", "mkdocs", "docusaurus", "vitepress",
        "mdbook", "starlight", "topic:static-site-generator", "topic:digital-garden", "blog framework"]},
    {"id": "D10", "name": "翻译与本地化（多语种发布）", "min_stars": 1000, "queries": [
        "translation", "localization", "llm translation", "ai translate", "book translation", "i18n",
        "machine translation", "subtitle translation", "topic:localization", "translate pdf", "翻译"]},
    {"id": "D11", "name": "中文文风校对与写作质量", "min_stars": 300, "queries": [
        "prose linter", "grammar checker", "textlint", "markdownlint", "spell checker", "typo checker",
        "chinese correction", "中文 纠错", "文案 排版", "copywriting guidelines", "sensitive word", "敏感词"]},
    {"id": "D12", "name": "社区共创与开源治理", "min_stars": 300, "queries": [
        "cla", "contributor license", "all-contributors", "contributors", "community health", "issue forms",
        "probot", "code of conduct", "open source governance", "github app community"]},
    {"id": "D13", "name": "CI 质量与内容自动化", "min_stars": 1000, "queries": [
        "link checker", "broken links", "github actions", "release notes", "changelog", "semantic release",
        "pre-commit", "github pages deploy", "awesome actions"]},
    {"id": "D14", "name": "RSS 与资讯雷达", "min_stars": 2000, "queries": [
        "rss", "rss reader", "topic:rss", "feed reader", "news aggregator", "ai news", "arxiv daily",
        "daily papers", "hacker news", "change detection", "热榜", "资讯"]},
    {"id": "D15", "name": "网页与视频内容提取", "min_stars": 3000, "queries": [
        "web scraper", "html to markdown", "youtube transcript", "video downloader", "bilibili", "pdf markdown",
        "document parser", "web clipper", "readability", "whisper", "crawler llm"]},
    {"id": "D16", "name": "前沿科技 Awesome·AI 与智能体", "min_stars": 5000, "queries": [
        "awesome llm", "awesome agents", "awesome ai", "awesome generative", "awesome machine learning",
        "awesome multimodal", "awesome reasoning", "world models", "awesome deep learning"]},
    {"id": "D17", "name": "前沿科技 Awesome·机器人 航天 脑机 密码学", "min_stars": 500, "queries": [
        "awesome robotics", "humanoid", "embodied ai", "awesome space", "aerospace", "satellite", "spacecraft",
        "brain computer interface", "bci", "eeg", "neuroscience", "awesome cryptography", "post-quantum",
        "quantum computing", "zero knowledge"]},
    {"id": "D18", "name": "前沿科技 Awesome·AI for Science", "min_stars": 300, "queries": [
        "ai4science", "ai for science", "scientific discovery", "theorem proving", "lean4", "ai math",
        "physics machine learning", "chemistry machine learning", "materials discovery", "weather forecasting",
        "climate model", "protein design", "drug discovery", "bioinformatics", "ai scientist", "single-cell"]},
    {"id": "D19", "name": "插画封面与概念图生成", "min_stars": 3000, "queries": [
        "stable diffusion", "comfyui", "image generation", "text-to-image", "topic:text-to-image", "flux",
        "ai art", "image editing ai", "character consistency", "lora training"]},
    {"id": "D20", "name": "短视频与章节视频生成", "min_stars": 1500, "queries": [
        "short video", "video generation", "text-to-video", "topic:text-to-video", "ai video", "video editing ai",
        "talking head", "lip sync", "短视频", "视频 生成", "novel video", "image to video"]},
    {"id": "D21", "name": "TTS 有声书与配音", "min_stars": 1500, "queries": [
        "text-to-speech", "tts", "topic:tts", "voice cloning", "audiobook", "speech synthesis", "podcast ai",
        "语音合成", "voice conversion"]},
    {"id": "D22", "name": "漫画分镜与视觉叙事", "min_stars": 300, "queries": [
        "comic", "manga", "storyboard", "visual novel", "webtoon", "story visualization", "漫画", "comic generator"]},
    {"id": "D23", "name": "MCP 与 Agent Skills", "min_stars": 2000, "queries": [
        "mcp server", "model context protocol", "awesome mcp", "agent skills", "claude skills", "awesome claude",
        "coding agent", "agent framework", "multi-agent", "topic:mcp", "subagents", "gemini cli"]},
    {"id": "D24", "name": "自动化编排与定时工作流", "min_stars": 3000, "queries": [
        "workflow automation", "n8n", "automation platform", "low-code", "cron scheduler", "llm app",
        "agent workflow", "workflow engine", "zapier"]},
    {"id": "D25", "name": "写作与创作 Awesome 总清单", "min_stars": 300, "queries": [
        "awesome writing", "awesome creative", "awesome storytelling", "awesome fiction", "science fiction",
        "sci-fi", "awesome publishing", "awesome ebook", "awesome prompts", "chinese poetry", "writing resources"]},
    {"id": "D26", "name": "电子书与多格式出版", "min_stars": 1000, "queries": [
        "epub", "ebook", "pandoc", "typesetting", "markdown pdf", "book publishing", "ebook reader", "slides markdown"]},
    {"id": "D27", "name": "商标品牌与命名", "min_stars": 100, "queries": [
        "trademark", "brand name generator", "name generator", "domain name", "naming", "logo generator"]},
]
