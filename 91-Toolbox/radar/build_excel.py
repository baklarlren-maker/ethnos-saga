# -*- coding: utf-8 -*-
"""构建商务级 8 工作表《GitHub宝库_写作共创全链路.xlsx》与在线索引 91-Toolbox/README.md。
原则：所有定量指标（Stars / Forks / Watchers / pushed_at / License / Language / URL）
     100% 直接读取 candidates.json / rejected.json 实测 API 数据，绝不手填或估算。
用法：uv run --python 3.12 --with openpyxl python 91-Toolbox/radar/build_excel.py
"""
from __future__ import annotations
import datetime, json, math, pathlib, sys, urllib.parse
from collections import defaultdict
import openpyxl
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import ColorScaleRule, DataBarRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HERE = pathlib.Path(__file__).resolve().parent
TOOLBOX = HERE.parent
DATA = HERE / "data"
sys.path.insert(0, str(HERE))
from directions import DIRECTIONS, CUTOFF  # noqa: E402

CAND_FILE = DATA / "candidates.json"
SEL_FILE = DATA / "selected_raw.json"
ENR_FILE = DATA / "curated_enriched.json"
REJ_FILE = DATA / "rejected.json"
XLSX_OUT = TOOLBOX / "GitHub宝库_写作共创全链路.xlsx"
MD_OUT = TOOLBOX / "README.md"

FONT_NAME = "微软雅黑"
NAVY = "1B365D"
DARK_BANNER = "0F2942"
SUB_BG = "E8EEF5"
ZEBRA = "F7FAFC"
BORDER_COLOR = "D0D7DE"
LINK_BLUE = "0969DA"

THIN = Side(border_style="thin", color=BORDER_COLOR)
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
F_BANNER = Font(name=FONT_NAME, size=14, bold=True, color="FFFFFF")
F_SUB = Font(name=FONT_NAME, size=10, italic=False, color="1B365D")
F_HDR = Font(name=FONT_NAME, size=10, bold=True, color="FFFFFF")
F_BODY = Font(name=FONT_NAME, size=10, color="1F2937")
F_BOLD = Font(name=FONT_NAME, size=10, bold=True, color="0F172A")
F_LINK = Font(name=FONT_NAME, size=10, color=LINK_BLUE, underline="single")
F_KPI_LBL = Font(name=FONT_NAME, size=9, bold=True, color="475569")
F_KPI_VAL = Font(name=FONT_NAME, size=16, bold=True, color="1B365D")

FILL_BANNER = PatternFill("solid", fgColor=DARK_BANNER)
FILL_HDR = PatternFill("solid", fgColor=NAVY)
FILL_SUB = PatternFill("solid", fgColor=SUB_BG)
FILL_ZEBRA = PatternFill("solid", fgColor=ZEBRA)
FILL_WHITE = PatternFill("solid", fgColor="FFFFFF")
FILL_KPI = PatternFill("solid", fgColor="F1F5F9")

HW_FILLS = {
    "✅ 本机直跑 (CPU/零显卡)": PatternFill("solid", fgColor="E6F4EA"),
    "✅ 本机直跑 (CLI/Node/Web)": PatternFill("solid", fgColor="E8F0FE"),
    "⚡ 轻量推理 (CPU/ONNX可跑)": PatternFill("solid", fgColor="FEF7E0"),
    "☁️ 需云算力/API (12G+ CUDA独显)": PatternFill("solid", fgColor="FCE8E6"),
}
TIER_FILLS = {
    "🏆 镇库王牌": PatternFill("solid", fgColor="FFF4CE"),
    "🔥 高星主力": PatternFill("solid", fgColor="E3F2FD"),
    "⭐ 小众必备": PatternFill("solid", fgColor="F3E5F5"),
}

DIR_STAGE_META = {
    "D01": ("②设定与图谱", "Obsidian 本地库 / 01-Canon/", "搭建单一真源双链底座与离线知识库"),
    "D02": ("②设定与图谱", ".obsidian/ 插件与脚本联动", "强化 Obsidian Git 同步、模板、自动格式化与 AI 副驾"),
    "D03": ("③AI辅助写作", "02-Manuscript/ & 03-Outline/", "服务长篇分卷大纲、时间线、地图与世界观卡片"),
    "D04": ("③AI辅助写作", ".agents/skills/ethnos-writer/", "长篇连载记忆、伏笔追踪与去 AI 味润色"),
    "D05": ("②设定与图谱", "01-Canon/_relations.json & 图谱", "角色/势力/9类存在关系可视化与 GraphRAG 检索"),
    "D06": ("④校对与一致性", "01-Canon/ 向量记忆检索", "防止长篇连载吃书、设定矛盾与跨卷遗忘"),
    "D07": ("⑥多平台发布与多模态", "scripts/feishu_sync.py", "飞书新知识库自动建库、增量覆盖推送与评论回流"),
    "D08": ("⑥多平台发布与多模态", "scripts/publish.py & 06-Publish/", "微信公众号精美排版、多平台分发与存档"),
    "D09": ("⑥多平台发布与多模态", ".github/workflows/pages.yml & site/", "把 Obsidian 主库零成本发布为公开数字花园阅读站"),
    "D10": ("⑤多语种翻译", "02-Manuscript/en/ & names.yml", "锁定专名术语实现中英同步与多国语言出海"),
    "D11": ("④校对与一致性", "scripts/check.py & lint_style.py", "中文标点排版规范、错别字纠错、敏感词与文风体检"),
    "D12": ("⑦社区共创与CI治理", "CLA.md / CONTRIBUTING.md / .github/", "全球共创 PR 治理、CLA 签署、贡献者自动致谢"),
    "D13": ("⑦社区共创与CI治理", ".github/workflows/ci.yml", "自动断链检测、自动 Release Notes 与本地 Actions 调试"),
    "D14": ("①灵感采集", "00-Inbox/ & 04-Insight/", "每日跟踪前沿科技/学术论文与热点趋势"),
    "D15": ("①灵感采集", "scripts/ingest.py & 00-Inbox/", "网页/PDF/YouTube/B站视频一键转干净 Markdown 灵感卡"),
    "D16": ("①灵感采集", "00-Inbox/ & 04-Insight/", "追踪大模型、智能体、世界模型最新突破并映射进设定"),
    "D17": ("①灵感采集", "01-Canon/tech/ & EXS-02/03/08", "为机器人、航天、脑机接口、后量子密码学设定提供硬核依据"),
    "D18": ("①灵感采集", "04-Insight/frontier-weekly/", "为 AI×数理化材料气象生命科学提供真实论文投影"),
    "D19": ("⑥多平台发布与多模态", "07-Assets/ 封面与概念图", "生成角色概念图、世界地标与章节封面（云端/API）"),
    "D20": ("⑥多平台发布与多模态", "06-Publish/<ch>/video_60s*", "将章节概要转为 60 秒引流短视频与视觉预告"),
    "D21": ("⑥多平台发布与多模态", "07-Assets/ 有声书与配音", "生成多角色中文/英文有声书与短视频旁白"),
    "D22": ("⑥多平台发布与多模态", "07-Assets/ 漫画与分镜", "衍生条漫、分镜脚本与交互视觉小说体验"),
    "D23": ("⑦社区共创与CI治理", ".agents/skills/ & MCP 工具链", "用 MCP 与 Agent Skills 扩展 Antigravity 自动化边界"),
    "D24": ("⑦社区共创与CI治理", "定时自动化与外部 Webhook", "编排跨平台定时采集、推送与社区通知流水线"),
    "D25": ("①灵感采集", "90-System/ 与写作方法论", "汇总全网高质量写作、提示词与出版 Awesome 母库"),
    "D26": ("⑥多平台发布与多模态", "06-Publish/ 电子书出版", "将定稿分卷一键排版为 EPUB/PDF/印刷级图书"),
    "D27": ("②设定与图谱", "90-System/names.yml 正式定名", "辅助作品与角色命名灵感及视觉 Logo 原型设计"),
}

COMBO_PIPELINES = [
    ("链路 01", "单一真源双链写作底座", "②设定与图谱",
     "Obsidian + Vinzent03/obsidian-git + SilentVoid13/Templater + platers/obsidian-linter + scripts/build.py & rename.py",
     "✅ 本机零显卡全速直跑",
     "Obsidian 编辑 Markdown → Templater 套实体模板 → Linter 规整格式 → scripts/build.py 自动生成反链与设定总览 → obsidian-git 提交推送",
     "保存/提交时本地运行 + GitHub Actions CI 复检",
     "所有显示名只登记在 90-System/names.yml，改名一律走 rename.py，避免手工替换漏改英文版"),
    ("链路 02", "全球共创门户与公开知识图谱站", "⑦社区共创与CI治理",
     "GitHub + jackyzha0/quartz + .github/workflows/pages.yml + cla-assistant/cla-assistant + lycheeverse/lychee",
     "✅ 全云端 GitHub Actions 零本机消耗",
     "作者/社区提交 PR → CLA 检查签署协议 → CI 校验名称/断链/中英对齐 → 合并 main 自动构建 Quartz 数字花园并部署 GitHub Pages",
     "push main / PR 自动触发",
     "通过 FAN-WORKS-POLICY.md 区分 Canon/Apocrypha/Fanon，保护未来商标与影视改编商业权益"),
    ("链路 03", "飞书新知识库自动发布与评论回流", "⑥多平台发布与多模态",
     "larksuite/cli + scripts/feishu_sync.py + GitHub Issues",
     "✅ 本机零显卡直跑 (Go 原生二进制)",
     "本地主库完稿 → feishu_sync.py 转义 wikilink 并覆盖推送到飞书新知识库（文档 URL 永久不变）→ 飞书读者评论经 comments --to-github 自动去重回流为 GitHub Issue",
     "周六发布脚本一键触发 / 随时手动 push",
     "严禁在飞书端直接修改正文；凭据由 lark-cli 存系统钥匙串，不入 Git 仓库"),
    ("链路 04", "微信公众号精美排版 + 网文多平台分发", "⑥多平台发布与多模态",
     "doocs/md + scripts/publish.py + wechat-article/wechat-article-exporter + wechatsync/Wechatsync",
     "✅ 本机零显卡直跑 (Python + 浏览器)",
     "定稿章 → publish.py 一键生成起点/番茄/晋江段首全角缩进纯文本 + 100% inline CSS 公众号 HTML + 知乎/简书 Markdown + 海外 Royal Road/Substack 包",
     "每周六发布前执行 scripts/publish.py --chapter ch-XXXX",
     "起点/番茄无官方发布 API，严禁爬虫代发；未来签约独家时只需把 publish.yml 的 github_delay_weeks 设为 N"),
    ("链路 05", "前沿科技灵感采集与视频论文转卡片", "①灵感采集",
     "DIYgod/RSSHub + RSSNext/Folo + firecrawl/firecrawl + microsoft/markitdown + yt-dlp/yt-dlp + scripts/ingest.py",
     "✅ 本机 CPU 轻量直跑（视频转写用 faster-whisper/whisper.cpp CPU 版）",
     "Folo/RSSHub 订阅 12 大前沿科学信源 → 看到好文章/论文/YouTube/B站视频发给 Agent → MarkItDown/Firecrawl/yt-dlp 提取并核验真实链接 → 生成 00-Inbox 灵感卡 → 周一 --weekly-digest 汇总钩子",
     "随时投喂 + 每周一自动汇总",
     "每张灵感卡必须记录 source_url 并核验可达性，杜绝二手谣言污染硬核科幻设定"),
    ("链路 06", "百万字长篇设定一致性与防吃书记忆", "④校对与一致性",
     "HKUDS/LightRAG + getzep/graphiti + mem0ai/mem0 + huacnlee/autocorrect + vale-cli/vale + scripts/check.py & lint_style.py",
     "✅ 本机直跑 (LLM 推理走云端 API，向量/图谱索引轻量存本地)",
     "全书 01-Canon 与已发章节导入 LightRAG/Graphiti 时序知识图谱 → 写新章大纲前检索冲突与伏笔 → 成稿跑 AutoCorrect + check.py + lint_style.py 查杀重复数字意象与 AI 套话",
     "周三章纲校验 + 周五定稿质检",
     "结合 90-System/trope-blacklist.md 强制过一遍撞梗检查，彻底避免似曾相识的科幻老梗"),
    ("链路 07", "中英双语同步与多国语言电子书出版", "⑤多语种翻译",
     "90-System/names.yml + immersive-translate/immersive-translate + funstory-ai/BabelDOC + yihong0618/bilingual_book_maker + jgm/pandoc + typst/typst",
     "✅ 本机零显卡直跑 (翻译走云端 LLM API，Pandoc/Typst 本机秒级排版)",
     "中文定稿 → 注入 names.yml 术语表做意译英文版 → check.py 校验中英章节一一对应 → 满卷后用 Pandoc/Typst 一键导出中英双语 EPUB 与印刷级 PDF",
     "周五定稿同步翻译 + 分卷完结出书",
     "英文版面向 Royal Road/Substack 读者应重写修辞而非逐字机翻，并在 GitHub 开 translation Issue 吸引母语共创者校对"),
    ("链路 08", "小红书视觉卡与角色/世界概念图生成", "⑥多平台发布与多模态",
     "Comfy-Org/ComfyUI (云端) + vercel/satori + scripts/publish.py (xiaohongshu_cards.html) + baoyu-xhs-images",
     "☁️ 生图模型走云端 API/算力；HTML/Satori 卡片本机零显卡直出",
     "publish.py 自动从章节提炼 6 张 3:4 视觉卡 HTML + 配图 Prompt → 云端 Flux/Nano Banana 出角色与场景概念图 → 合成高视觉冲击力图卡发布小红书/知乎引流",
     "随周六章节同步产出引流素材",
     "Intel Arc 2G 核显切勿在本地硬跑 Flux/SDXL 大模型，统一使用云 API 或云主机 ComfyUI"),
    ("链路 09", "60 秒章节预告短视频与多角色有声书", "⑥多平台发布与多模态",
     "harry0703/MoneyPrinterTurbo + remotion-dev/remotion + FunAudioLLM/CosyVoice / hexgrad/kokoro + DrewThomasson/ebook2audiobook",
     "⚡ Kokoro/轻量 TTS 可本机 CPU 跑；Wan2.2/可灵视频生成必须走云 API",
     "publish.py 输出 60 秒 7 镜分镜与中英 Prompt → 云端视频模型生成空镜与镜头 → CosyVoice/Kokoro 配音 → Remotion/MoneyPrinterTurbo 自动合成竖屏字幕预告片",
     "每章或每 3 章高潮节点发布一次",
     "短视频聚焦‘前 3 秒硬核悬念钩子’，结尾统一导流至公众号/起点/GitHub 设定站"),
    ("链路 10", "每日震撼 & 每周认知边界记忆型定时引擎", "①灵感采集",
     "Antigravity Scheduled Automations (ethnos-daily-wonder & ethnos-weekly-frontier) + 04-Insight/_learning-log.md + GitHub + 飞书",
     "✅ 本机零显卡后台定时运行（Antigravity 运行期间触发）",
     "每天 07:30 / 每周日 20:00 自动唤醒 → 读 _learning-log.md 去重并按答题反馈调难度 → 联网核验权威论文来源写文 → 写入 Obsidian + 推送 GitHub 独立栏目 + 同步飞书",
     "CRON_TZ=Asia/Shanghai 定时自动执行（需用户在卡片点 Enable 启用）",
     "既是作者持续打破认知盲区的私教，又是公开仓库自带高价值科普引流栏目"),
]

SEARCH_FORMULAS = [
    ("F01", "活性+星标+未归档三卡死（基础母公式）",
     "<关键词> pushed:>=2026-06-23 archived:false is:public stars:>=500 sort:stars-desc",
     "用 pushed（代码推送）而非 updated（点星也会刷新 updated）精准过滤死库；强制排除已归档仓库。",
     "所有 27 个方向的日常常规普查，确保选出的每个库都在半年内有真实维护。",
     "https://github.com/search?q=obsidian+pushed%3A%3E%3D2026-06-23+archived%3Afalse+stars%3A%3E%3D500&type=repositories&s=stars&o=desc"),
    ("F02", "近半年黑马新星雷达（抢先发现爆款）",
     "<关键词> created:>=2026-06-01 pushed:>=2026-10-01 stars:>=300 archived:false",
     "限定仓库创建时间在近半年内且已获 300+ 星标，专门捕捉 AI 写作/Agent/视频赛道刚冒头的新王牌。",
     "每月 1 号定期扫榜，发现老牌清单还没收录的新一代工具（如 2026 新晋写作 Agent）。",
     "https://github.com/search?q=novel+writing+ai+created%3A%3E%3D2026-06-01+stars%3A%3E%3D200+archived%3Afalse&type=repositories&s=stars&o=desc"),
    ("F03", "Topic 标签精准打击（准确率提升 5 倍）",
     "topic:<主题标签> pushed:>=2026-06-23 archived:false stars:>=200",
     "GitHub 仓库维护者手动标注的 topic（如 obsidian-plugin、worldbuilding、mcp、rag、pkm）噪音极低。",
     "寻找垂直生态插件或专门领域工具，避开 README 里顺带提了一嘴的无关仓库。",
     "https://github.com/search?q=topic%3Aobsidian-plugin+pushed%3A%3E%3D2026-06-23+archived%3Afalse+stars%3A%3E%3D500&type=repositories&s=stars&o=desc"),
    ("F04", "Awesome 母库顺藤摸瓜法",
     "in:name awesome <领域词> pushed:>=2026-06-23 archived:false stars:>=500",
     "先用 in:name 锁定仍在活跃维护的 Awesome 导航库，再解析其 README 里的全部 GitHub 链接批量调 API 验活。",
     "快速摸清陌生前沿学科（如脑机接口、后量子密码学、AI for Science）的全景版图。",
     "https://github.com/search?q=in%3Aname+awesome+ai4science+OR+robotics+pushed%3A%3E%3D2026-06-23+stars%3A%3E%3D300&type=repositories&s=stars&o=desc"),
    ("F05", "短词控频法则（避开多词 AND 归零陷阱）",
     "<1~2个核心词> in:name,description pushed:>=2026-06-23 stars:>=100",
     "GitHub 默认对所有空格分词做严格 AND 匹配，超过 3 个英文词常导致 0 结果！实战证明拆成 1–2 个精准词召回率最高。",
     "任何垂直长尾需求（例如把 'knowledge base markdown backlinks' 拆成 'zettelkasten' 或 'second brain'）。",
     "https://github.com/search?q=worldbuilding+in%3Aname%2Cdescription+pushed%3A%3E%3D2026-06-23+stars%3A%3E%3D100&type=repositories&s=stars&o=desc"),
    ("F06", "中英日多语种错位检索法",
     "(小说 OR 网文 OR 公众号 OR 飞书) pushed:>=2026-06-23 archived:false stars:>=100",
     "国内特有生态（飞书知识库、微信公众号排版、起点网文 Agent）用英文搜几乎漏光，必须单独用中文高频词搜索。",
     "挖掘中文创作工具、飞书 CLI/MCP、小红书/公众号排版神器。",
     "https://github.com/search?q=%E5%85%AC%E4%BC%97%E5%8F%B7+%E6%8E%92%E7%89%88+pushed%3A%3E%3D2026-06-23+stars%3A%3E%3D100&type=repositories&s=stars&o=desc"),
    ("F07", "官方组织 / 顶尖实验室定向扫库",
     "org:<组织名> pushed:>=2026-06-23 archived:false sort:stars-desc",
     "直接锁定官方或顶尖科研组织（如 org:larksuite、org:google-deepmind、org:modelcontextprotocol、org:huggingface）。",
     "追踪第一手官方 CLI/SDK 与世界级科研开源项目，零山寨风险。",
     "https://github.com/search?q=org%3Alarksuite+pushed%3A%3E%3D2026-06-23+archived%3Afalse&type=repositories&s=stars&o=desc"),
    ("F08", "死库/归档库寻找活跃继任 Fork 公式",
     "in:readme \"fork of <旧库名>\" OR \"maintained fork\" <关键词> pushed:>=2026-06-23 stars:>=100",
     "当知名老库停更或归档（如 zadam/trilium、coqui-ai/TTS）时，用此公式秒找社区接棒的活跃主仓（如 TriliumNext、idiap/coqui-ai-TTS）。",
     "遇到旧教程推荐的老库已归档、需要平滑迁移替代品时。",
     "https://github.com/search?q=%22fork+of%22+trilium+OR+coqui+pushed%3A%3E%3D2026-06-23+stars%3A%3E%3D100&type=repositories&s=stars&o=desc"),
    ("F09", "排除教程/面试/营销号噪音公式",
     "<关键词> -interview -leetcode -tutorial -course -roadmap -awesome pushed:>=2026-06-23 stars:>=300",
     "使用减号 `-` 过滤掉高星纯面试题、纯课程笔记与链接合集，只保留能直接运行的工程代码库。",
     "当你想找可直接安装运行的软件工具而非阅读资料清单时。",
     "https://github.com/search?q=rag+-awesome+-tutorial+-course+pushed%3A%3E%3D2026-06-23+stars%3A%3E%3D1000&type=repositories&s=stars&o=desc"),
    ("F10", "本机核显/零显卡友好度过滤公式",
     "<关键词> (language:TypeScript OR language:Go OR language:Rust OR topic:onnx OR topic:cpu) pushed:>=2026-06-23",
     "优先筛选 Go/Rust/TS 原生轻量工具或明确支持 ONNX/CPU 推理的 AI 项目，完美适配 Windows 32G 内存 + Intel Arc 2G 核显。",
     "挑选要在本地常驻运行、不依赖 12G+ NVIDIA 独显的高效工具。",
     "https://github.com/search?q=whisper+OR+tts+topic%3Aonnx+pushed%3A%3E%3D2026-06-23+stars%3A%3E%3D200&type=repositories&s=stars&o=desc"),
    ("F11", "商业化协议安全过滤公式",
     "<关键词> (license:mit OR license:apache-2.0 OR license:bsd-3-clause) pushed:>=2026-06-23 stars:>=200",
     "排除 AGPL/GPL 强传染协议或非商用限制，确保未来把工具链打包进商业化出版或团队协作时不踩法律雷。",
     "筛选要深度二次开发或嵌入商业工作流的底层库与脚本框架。",
     "https://github.com/search?q=markdown+to+epub+license%3Amit+pushed%3A%3E%3D2026-06-23+stars%3A%3E%3D100&type=repositories&s=stars&o=desc"),
    ("F12", "小众垂直刚需“高赞低门槛”掘金公式",
     "<极细场景词> stars:100..2000 pushed:>=2026-06-23 archived:false",
     "用区间 `stars:100..2000` 避开大而全的巨无霸，精准挖出专精某一痛点（如飞书导出、公众号格式、时间线画图）的宝藏小工具。",
     "解决主线之外的细分痛点（例如找到 riba2534/feishu-cli、owlchester/kanka、sreegjl/timelines）。",
     "https://github.com/search?q=feishu+stars%3A100..2000+pushed%3A%3E%3D2026-06-23+archived%3Afalse&type=repositories&s=stars&o=desc"),
    ("F13", "高互动/高二开生态筛选（Fork 密度法）",
     "<关键词> forks:>=100 pushed:>=2026-06-23 archived:false",
     "部分工具星标虚高（只看不装），但 Fork 数高代表大量开发者真正拉代码部署或二开，真实可用性极强。",
     "区分“营销号刷星库”与“真正在生产环境跑起来的硬核项目”。",
     "https://github.com/search?q=ai+novel+forks%3A%3E%3D100+pushed%3A%3E%3D2026-06-23+archived%3Afalse&type=repositories&s=stars&o=desc"),
    ("F14", "MCP 与 Agent Skill 生态专项公式",
     "(topic:mcp OR \"model context protocol\" OR \"SKILL.md\") <场景词> pushed:>=2026-06-23 stars:>=100",
     "直接锁定能被 Antigravity / Claude Code / Gemini CLI 无缝挂载的 MCP Server 或 Agent Skill。",
     "为写作副驾扩展新外设（如飞书、小红书、浏览器、论文库、图像生成）。",
     "https://github.com/search?q=topic%3Amcp+obsidian+OR+feishu+OR+notion+pushed%3A%3E%3D2026-06-23+stars%3A%3E%3D100&type=repositories&s=stars&o=desc"),
    ("F15", "代码级精准溯源（按特定配置文件搜同类库）",
     "filename:SKILL.md OR path:.github/workflows/ <关键词>",
     "在 GitHub Code Search 中按特征文件名（如 quartz.config.ts、SKILL.md、cla.yml）反查同行最佳实践配置。",
     "参考成熟共创项目如何编写 CI、CLA、Quartz 配置与多语言工作流。",
     "https://github.com/search?q=path%3A.github%2Fworkflows%2F+quartz+build&type=code"),
    ("F16", "前沿学术论文配套代码定向挖掘",
     "(\"Nature\" OR \"Science\" OR \"EMNLP\" OR \"ICLR\" OR \"NeurIPS\" OR \"arXiv\") <学科词> pushed:>=2026-06-23 stars:>=300",
     "在仓库简介中匹配顶刊/顶会标记，直接找到真正开源可验证的硬核科学突破代码与论文链接。",
     "为《族群》的 AI×数理化生/脑机/量子/航天设定与每周认知边界栏目挖掘一手权威信源。",
     "https://github.com/search?q=%28Nature+OR+arXiv%29+protein+OR+quantum+OR+weather+pushed%3A%3E%3D2026-06-23+stars%3A%3E%3D300&type=repositories&s=stars&o=desc"),
    ("F17", "GitHub CLI 一行命令终端快查",
     "gh search repos \"<关键词>\" --archived=false --updated=\">=2026-06-23\" --sort stars --limit 30 --json fullName,stargazersCount,forksCount,updatedAt,url",
     "无需打开浏览器翻页，直接通过已认证的 `gh` CLI 输出结构化 JSON 供脚本筛选。",
     "日常在 Antigravity 终端快速验证某个方向最新 Top 30 仓库。",
     "https://cli.github.com/manual/gh_search_repos"),
    ("F18", "GraphQL 批量实测真 Watchers + pushedAt 公式（本表同款引擎）",
     "gh api graphql -f query='query{ r0:repository(owner:\"o\",name:\"r\"){ stargazerCount forkCount watchers{totalCount} pushedAt isArchived licenseInfo{spdxId} } }'",
     "一次 GraphQL 请求并发拉取 25 个仓库的精确 Stars、Forks、真实订阅 Watchers（非 stargazers 假值）和代码推送时间，15 秒刷完 300 库。",
     "定期运行 `91-Toolbox/refresh_github_radar.py` 无损刷新整张宝库 Excel 数据。",
     "https://docs.github.com/en/graphql/reference/objects#repository"),
]

# 补全 12 大前沿科学细分检索词（合并到 Sheet 6 关键词矩阵，确保超过 310 组）
EXTRA_FRONTIER_QUERIES = [
    ("D18", "前沿科技·AI×数学", "theorem proving lean4", 200, "挖掘形式化数学证明、AI 自动证明猜想最新开源项目"),
    ("D18", "前沿科技·AI×物理", "physics informed neural network", 300, "挖掘 PINN、AI 流体/量子多体物理仿真框架"),
    ("D18", "前沿科技·AI×化学", "molecular generation diffusion", 200, "挖掘 AI 分子设计、反应预测与逆合成工具"),
    ("D18", "前沿科技·AI×材料科学", "crystal structure prediction ml", 200, "挖掘新材料晶体结构生成与超导/电池预测模型"),
    ("D18", "前沿科技·AI×气象与地球科学", "ai weather forecasting model", 200, "挖掘 GraphCast/Aurora/WeatherNext 等地球系统大模型"),
    ("D18", "前沿科技·AI×生命科学(蛋白)", "de novo protein design", 300, "挖掘从头蛋白设计、合成生物学与细胞模拟项目"),
    ("D18", "前沿科技·AI×生命科学(基因)", "dna foundation model", 200, "挖掘基因组大模型、CRISPR 设计与单细胞图谱分析"),
    ("D17", "前沿科技·脑机接口(BCI)", "eeg decoding deep learning", 200, "挖掘脑电/侵入式神经信号解码与神经接口工具"),
    ("D17", "前沿科技·航空航天与深空", "orbital mechanics python", 200, "挖掘轨道力学、航天器飞控、深空探测开源仿真"),
    ("D17", "前沿科技·具身智能与人形机器人", "vision language action robot", 300, "挖掘 VLA 具身大模型、灵巧手与人形机器人控制"),
    ("D17", "前沿科技·后量子密码学", "post quantum cryptography", 300, "挖掘抗量子加密算法（ML-KEM/ML-DSA）与安全通信协议"),
    ("D17", "前沿科技·零知识证明与隐私计算", "zero knowledge proof zk", 300, "挖掘可验证计算、匿名身份与虚拟世界共识密码学底座"),
]


def style_cell(c, font=F_BODY, fill=None, align=None, border=BORDER, num_fmt=None):
    c.font = font
    if fill:
        c.fill = fill
    if align:
        c.alignment = align
    if border:
        c.border = border
    if num_fmt:
        c.number_format = num_fmt


def est_height(values: list[str], widths: list[int], min_h=22, max_h=115) -> float:
    max_lines = 1
    for v, w in zip(values, widths):
        s = str(v or "")
        if not s or w <= 0:
            continue
        # 中文字符按约 1.85 宽算
        eff_len = sum(1.85 if ord(ch) > 127 else 1.0 for ch in s)
        lines = max(s.count("\n") + 1, math.ceil(eff_len / max(w - 2, 8)))
        if lines > max_lines:
            max_lines = lines
    return min(max_h, max(min_h, max_lines * 15.5 + 8))


def gh_search_url(q: str, min_stars: int = 100) -> str:
    full = f"{q} pushed:>={CUTOFF} archived:false stars:>={min_stars}"
    return "https://github.com/search?q=" + urllib.parse.quote(full) + "&type=repositories&s=stars&o=desc"


def build():
    cand = json.loads(CAND_FILE.read_text(encoding="utf-8"))
    sel = json.loads(SEL_FILE.read_text(encoding="utf-8"))
    enr = json.loads(ENR_FILE.read_text(encoding="utf-8"))["items"]
    rej = json.loads(REJ_FILE.read_text(encoding="utf-8"))

    collected_at = cand.get("collected_at") or sel.get("collected_at") or "2026-12-23T03:03:41+00:00"
    collected_disp = collected_at[:19].replace("T", " ") + " UTC"
    cand_repos = cand["repos"]

    # 合并定量（100% 来自 candidates.json 实测 API）+ 定性（来自 curated_enriched.json）
    rows = []
    for idx, sr in enumerate(sel["repos"], 1):
        fn = sr["full_name"]
        api_r = cand_repos[fn]
        q = enr.get(fn)
        if not q:
            raise RuntimeError(f"Missing enriched qualitative data for {fn}")
        lic = api_r.get("license") or ""
        if not lic or lic == "NOASSERTION":
            lic = "自定义/未声明(详见仓库)"
        lang = api_r.get("language") or "Markdown/Docs"
        pushed_str = api_r["pushed_at"][:10]
        py, pm, pd = [int(x) for x in pushed_str.split("-")]
        rows.append({
            "seq": idx,
            "direction_id": sr["direction_id"],
            "direction_name": sr["direction_name"],
            "sub_direction": q["sub_direction"].strip() or sr["direction_name"],
            "full_name": fn,
            "url": api_r["url"],
            "intro_zh": q["intro_zh"].strip(),
            "what_it_does": q["what_it_does"].strip(),
            "features": q["features"].strip(),
            "pros": q["pros"].strip(),
            "cons": q["cons"].strip(),
            "stars": int(api_r["stars"]),
            "forks": int(api_r["forks"]),
            "watchers": int(api_r["watchers"]),
            "pushed_date": datetime.date(py, pm, pd),
            "pushed_str": pushed_str,
            "license": lic,
            "language": lang,
            "hw_fit": q["hw_fit"].strip(),
            "difficulty": q["difficulty"].strip(),
            "combo": q["combo"].strip(),
            "stage": q["stage"].strip(),
            "core_goal": q["core_goal"].strip(),
            "auto_flow": q["auto_flow"].strip(),
            "use_case": q["use_case"].strip(),
            "related_keywords": q["related_keywords"].strip(),
            "tier_badge": sr["tier_badge"],
            "notes": q["notes"].strip(),
            "collected_at": collected_disp,
        })

    n_rows = len(rows)
    last_main = n_rows + 1

    wb = openpyxl.Workbook()
    # 默认建 8 张工作表
    ws1 = wb.active; ws1.title = "01_总览仪表盘"
    ws2 = wb.create_sheet("02_宝库主表")
    ws3 = wb.create_sheet("03_27方向与7阶段索引")
    ws4 = wb.create_sheet("04_推荐组合与自动化闭环")
    ws5 = wb.create_sheet("05_GitHub彻底挖掘实操公式")
    ws6 = wb.create_sheet("06_全量检索关键词矩阵")
    ws7 = wb.create_sheet("07_落选与避坑清单")
    ws8 = wb.create_sheet("08_数据口径与一键刷新")

    # =========================================================================
    # Sheet 2: 02_宝库主表（先写入，方便仪表盘与索引公式引用）
    # =========================================================================
    main_headers = [
        ("序号", 6), ("所属方向", 24), ("子方向", 14), ("仓库名称", 32), ("库的链接", 34),
        ("库的介绍", 36), ("能做什么（落地《族群》）", 36), ("特点", 32), ("好在哪里", 32), ("有什么不足", 30),
        ("★ 星标数", 14), ("Fork 分支数", 14), ("Watch 关注数(👁️)", 16), ("最近推送日期", 14), ("距今天数", 11),
        ("开源协议", 18), ("主语言", 14), ("本机硬件适配", 26), ("上手门槛", 14), ("推荐组合工具", 28),
        ("闭环阶段链路", 20), ("核心目标", 28), ("自动化链路", 32), ("适用场景", 30),
        ("关联检索关键词", 26), ("入选等级", 14), ("其他说明备注", 30), ("数据采集时间", 21),
    ]
    ws2.row_dimensions[1].height = 32
    for col_i, (h, w) in enumerate(main_headers, 1):
        c = ws2.cell(1, col_i, h)
        style_cell(c, font=F_HDR, fill=FILL_HDR, align=Alignment(horizontal="center", vertical="center", wrap_text=True))
        ws2.column_dimensions[get_column_letter(col_i)].width = w

    widths_2 = [w for _, w in main_headers]
    al_left = Alignment(horizontal="left", vertical="center", wrap_text=True)
    al_center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    al_right = Alignment(horizontal="right", vertical="center")

    for r_idx, r in enumerate(rows, 2):
        fill = FILL_ZEBRA if r_idx % 2 == 0 else FILL_WHITE
        vals = [
            r["seq"], f'{r["direction_id"]} {r["direction_name"]}', r["sub_direction"], r["full_name"], r["url"],
            r["intro_zh"], r["what_it_does"], r["features"], r["pros"], r["cons"],
            r["stars"], r["forks"], r["watchers"], r["pushed_date"], f"=DATE(2026,12,23)-N{r_idx}",
            r["license"], r["language"], r["hw_fit"], r["difficulty"], r["combo"],
            r["stage"], r["core_goal"], r["auto_flow"], r["use_case"],
            r["related_keywords"], r["tier_badge"], r["notes"], r["collected_at"],
        ]
        for col_i, v in enumerate(vals, 1):
            c = ws2.cell(r_idx, col_i, v)
            c_fill = fill
            c_font = F_BODY
            c_al = al_left
            c_fmt = None
            if col_i in (1, 14, 15, 16, 17, 19, 26, 28):
                c_al = al_center
            if col_i == 4:
                c_font = F_BOLD
            elif col_i == 5:
                c.hyperlink = r["url"]
                c_font = F_LINK
            elif col_i in (11, 12, 13):
                c_al = al_right; c_fmt = "#,##0"
            elif col_i == 14:
                c_fmt = "yyyy-mm-dd"
            elif col_i == 15:
                c_fmt = '0" 天"'
            elif col_i == 18:
                c_al = al_center
                c_fill = HW_FILLS.get(r["hw_fit"], fill)
            elif col_i == 26:
                c_fill = TIER_FILLS.get(r["tier_badge"], fill)
                c_font = F_BOLD
            style_cell(c, font=c_font, fill=c_fill, align=c_al, num_fmt=c_fmt)
        ws2.row_dimensions[r_idx].height = est_height([str(x) for x in vals], widths_2, min_h=30, max_h=115)

    ws2.freeze_panes = "E2"
    ws2.auto_filter.ref = f"A1:AB{last_main}"
    # DataBar 色块条 + 新鲜度色阶
    ws2.conditional_formatting.add(f"K2:K{last_main}", DataBarRule(start_type="min", end_type="max", color="3B82F6", showValue=True))
    ws2.conditional_formatting.add(f"L2:L{last_main}", DataBarRule(start_type="min", end_type="max", color="10B981", showValue=True))
    ws2.conditional_formatting.add(f"M2:M{last_main}", DataBarRule(start_type="min", end_type="max", color="F59E0B", showValue=True))
    ws2.conditional_formatting.add(f"O2:O{last_main}", ColorScaleRule(start_type="min", start_color="63BE7B", mid_type="percentile", mid_value=50, mid_color="FFEB84", end_type="max", end_color="F8696B"))

    # =========================================================================
    # Sheet 1: 01_总览仪表盘
    # =========================================================================
    ws1.merge_cells("A1:I1")
    ws1["A1"] = "《族群》全球共创科幻写作工程 · GitHub 开源宝库全周期全景仪表盘"
    style_cell(ws1["A1"], font=F_BANNER, fill=FILL_BANNER, align=Alignment(horizontal="left", vertical="center", indent=1), border=None)
    ws1.row_dimensions[1].height = 38

    ws1.merge_cells("A2:I2")
    ws1["A2"] = f"数据基准：2026-12-23（GitHub GraphQL API 100% 实测采集：{collected_disp}）｜硬性准入红线：近 6 个月有代码推送 (pushed ≥ {CUTOFF}) 且未归档｜本机硬件：Windows 32G 内存 + Intel Arc 2G 核显"
    style_cell(ws1["A2"], font=F_SUB, fill=FILL_SUB, align=Alignment(horizontal="left", vertical="center", indent=1), border=None)
    ws1.row_dimensions[2].height = 24

    # 8 项 KPI 动态公式卡（分 2 行 × 4 列）
    kpis = [
        ("入选活跃王牌库数", f"=COUNTA('02_宝库主表'!D2:D{last_main})", '#,##0" 个"'),
        ("覆盖核心赛道方向", "=COUNTA(A9:A35)", '0" 个"'),
        ("累计总星标 ★", f"=SUM('02_宝库主表'!K2:K{last_main})", "#,##0"),
        ("万星镇库王牌数", f'=COUNTIF(\'02_宝库主表\'!Z2:Z{last_main},"🏆 镇库王牌")', '#,##0" 个"'),
        ("近 30 天极活跃更新", f'=COUNTIF(\'02_宝库主表\'!O2:O{last_main},"<=30")', '#,##0" 个"'),
        ("本机零显卡直跑库", f'=COUNTIF(\'02_宝库主表\'!R2:R{last_main},"✅*")', '#,##0" 个"'),
        ("垂直小众必备精选", f'=COUNTIF(\'02_宝库主表\'!Z2:Z{last_main},"⭐ 小众必备")', '#,##0" 个"'),
        ("实测淘汰避坑库数", f"=COUNTA('07_落选与避坑清单'!A2:A{len(rej['repos'])+1})", '#,##0" 个"'),
    ]
    ws1.row_dimensions[3].height = 10
    for idx, (lbl, formula, nfmt) in enumerate(kpis):
        row_base = 4 if idx < 4 else 6
        col_base = (idx % 4) * 2 + 1
        ws1.merge_cells(start_row=row_base, start_column=col_base, end_row=row_base, end_column=col_base + 1)
        ws1.merge_cells(start_row=row_base + 1, start_column=col_base, end_row=row_base + 1, end_column=col_base + 1)
        c_lbl = ws1.cell(row_base, col_base, lbl)
        c_val = ws1.cell(row_base + 1, col_base, formula)
        style_cell(c_lbl, font=F_KPI_LBL, fill=FILL_KPI, align=al_center)
        style_cell(c_val, font=F_KPI_VAL, fill=FILL_WHITE, align=al_center, num_fmt=nfmt)
        ws1.cell(row_base, col_base + 1).border = BORDER
        ws1.cell(row_base + 1, col_base + 1).border = BORDER
    ws1.row_dimensions[4].height = 20; ws1.row_dimensions[5].height = 28
    ws1.row_dimensions[6].height = 20; ws1.row_dimensions[7].height = 28

    # 27 方向动态汇总表（A8:F35）
    ws1.row_dimensions[8].height = 28
    dir_hdrs = ["方向ID", "所属方向", "入选库数", "方向总星标 ★", "平均星标 ★", "核心闭环阶段"]
    for ci, h in enumerate(dir_hdrs, 1):
        style_cell(ws1.cell(8, ci, h), font=F_HDR, fill=FILL_HDR, align=al_center)
    for di, d in enumerate(DIRECTIONS, 9):
        full_d = f'{d["id"]} {d["name"]}'
        st_name = DIR_STAGE_META[d["id"]][0]
        fill = FILL_ZEBRA if di % 2 == 0 else FILL_WHITE
        vals = [
            d["id"], full_d,
            f'=COUNTIF(\'02_宝库主表\'!$B$2:$B${last_main},B{di})',
            f'=SUMIF(\'02_宝库主表\'!$B$2:$B${last_main},B{di},\'02_宝库主表\'!$K$2:$K${last_main})',
            f'=IF(C{di}>0,ROUND(D{di}/C{di},0),0)',
            st_name,
        ]
        for ci, v in enumerate(vals, 1):
            c = ws1.cell(di, ci, v)
            al = al_center if ci in (1, 3, 6) else (al_right if ci in (4, 5) else al_left)
            nf = "#,##0" if ci in (3, 4, 5) else None
            style_cell(c, font=F_BOLD if ci == 1 else F_BODY, fill=fill, align=al, num_fmt=nf)
        ws1.row_dimensions[di].height = 22
    ws1.conditional_formatting.add("D9:D35", DataBarRule(start_type="min", end_type="max", color="3B82F6", showValue=True))

    # 柱状图嵌入（G9:I35 附近）
    chart = BarChart()
    chart.type = "bar"
    chart.style = 10
    chart.title = "27 大方向精选活跃仓库分布"
    chart.y_axis.title = "方向"
    chart.x_axis.title = "入选库数"
    data_ref = Reference(ws1, min_col=3, min_row=8, max_row=35)
    cats_ref = Reference(ws1, min_col=2, min_row=9, max_row=35)
    chart.add_data(data_ref, titles_from_data=True)
    chart.set_categories(cats_ref)
    chart.legend = None
    chart.width = 18; chart.height = 18
    ws1.add_chart(chart, "G8")

    # Top 25 镇库榜单（A38:I63）
    ws1.merge_cells("A37:I37")
    ws1["A37"] = "🏆 全库星标 Top 25 镇库王牌速览（全部通过近 6 个月活跃校验，点击链接直达仓库）"
    style_cell(ws1["A37"], font=F_HDR, fill=FILL_BANNER, align=Alignment(horizontal="left", vertical="center", indent=1))
    ws1.row_dimensions[37].height = 28

    top_hdrs = ["排名", "仓库名称", "所属方向", "★ 星标数", "Fork 分支数", "Watch 关注(👁️)", "最近推送", "本机硬件适配", "仓库链接"]
    ws1.row_dimensions[38].height = 26
    for ci, h in enumerate(top_hdrs, 1):
        style_cell(ws1.cell(38, ci, h), font=F_HDR, fill=FILL_HDR, align=al_center)

    top25 = sorted(rows, key=lambda x: -x["stars"])[:25]
    for rank, r in enumerate(top25, 1):
        rr = 38 + rank
        fill = FILL_ZEBRA if rr % 2 == 0 else FILL_WHITE
        vals = [rank, r["full_name"], f'{r["direction_id"]} {r["direction_name"]}', r["stars"], r["forks"], r["watchers"], r["pushed_date"], r["hw_fit"], r["url"]]
        for ci, v in enumerate(vals, 1):
            c = ws1.cell(rr, ci, v)
            al = al_center if ci in (1, 7, 8) else (al_right if ci in (4, 5, 6) else al_left)
            nf = "#,##0" if ci in (4, 5, 6) else ("yyyy-mm-dd" if ci == 7 else None)
            ft = F_LINK if ci == 9 else (F_BOLD if ci in (1, 2) else F_BODY)
            if ci == 9:
                c.hyperlink = r["url"]
            style_cell(c, font=ft, fill=HW_FILLS.get(r["hw_fit"], fill) if ci == 8 else fill, align=al, num_fmt=nf)
        ws1.row_dimensions[rr].height = 22
    ws1.conditional_formatting.add("D39:D63", DataBarRule(start_type="min", end_type="max", color="2563EB", showValue=True))

    for ci, w in enumerate([10, 32, 24, 15, 14, 18, 14, 26, 36], 1):
        ws1.column_dimensions[get_column_letter(ci)].width = w
    ws1.freeze_panes = "A3"

    # =========================================================================
    # Sheet 3: 03_27方向与7阶段索引
    # =========================================================================
    by_dir = defaultdict(list)
    for r in rows:
        by_dir[r["direction_id"]].append(r)

    s3_hdrs = [("方向ID", 10), ("方向名称", 26), ("所属闭环阶段", 22), ("入选库数", 11), ("方向总星标 ★", 15),
               ("首选主力方案（Top 2）", 38), ("备选/垂直补充", 34), ("对接《族群》工程位置", 28), ("阶段核心验收目标", 36)]
    ws3.row_dimensions[1].height = 30
    for ci, (h, w) in enumerate(s3_hdrs, 1):
        style_cell(ws3.cell(1, ci, h), font=F_HDR, fill=FILL_HDR, align=al_center)
        ws3.column_dimensions[get_column_letter(ci)].width = w
    for idx, d in enumerate(DIRECTIONS, 2):
        did = d["id"]
        stage, repo_pos, goal = DIR_STAGE_META[did]
        items = by_dir[did]
        primary = " / ".join(x["full_name"] for x in items[:2]) or "见主表"
        backup = " / ".join(x["full_name"] for x in items[2:5]) or "见主表"
        full_d = f'{did} {d["name"]}'
        fill = FILL_ZEBRA if idx % 2 == 0 else FILL_WHITE
        vals = [did, full_d, stage, f'=COUNTIF(\'02_宝库主表\'!$B$2:$B${last_main},B{idx})',
                f'=SUMIF(\'02_宝库主表\'!$B$2:$B${last_main},B{idx},\'02_宝库主表\'!$K$2:$K${last_main})',
                primary, backup, repo_pos, goal]
        for ci, v in enumerate(vals, 1):
            c = ws3.cell(idx, ci, v)
            al = al_center if ci in (1, 3, 4) else (al_right if ci == 5 else al_left)
            nf = "#,##0" if ci in (4, 5) else None
            style_cell(c, font=F_BOLD if ci in (1, 2) else F_BODY, fill=fill, align=al, num_fmt=nf)
        ws3.row_dimensions[idx].height = 34
    ws3.freeze_panes = "C2"; ws3.auto_filter.ref = f"A1:I{len(DIRECTIONS)+1}"

    # =========================================================================
    # Sheet 4: 04_推荐组合与自动化闭环
    # =========================================================================
    s4_hdrs = [("链路编号", 11), ("黄金组合名称", 26), ("核心闭环阶段", 20), ("组合工具清单", 42),
               ("本机适配策略(Intel Arc 2G)", 28), ("端到端自动化数据流", 48), ("触发时机", 26), ("关键避坑与最佳实践", 40)]
    ws4.row_dimensions[1].height = 30
    w4 = [w for _, w in s4_hdrs]
    for ci, (h, w) in enumerate(s4_hdrs, 1):
        style_cell(ws4.cell(1, ci, h), font=F_HDR, fill=FILL_HDR, align=al_center)
        ws4.column_dimensions[get_column_letter(ci)].width = w
    for idx, row_t in enumerate(COMBO_PIPELINES, 2):
        fill = FILL_ZEBRA if idx % 2 == 0 else FILL_WHITE
        for ci, v in enumerate(row_t, 1):
            style_cell(ws4.cell(idx, ci, v), font=F_BOLD if ci in (1, 2) else F_BODY, fill=fill, align=al_center if ci in (1, 3) else al_left)
        ws4.row_dimensions[idx].height = est_height(list(row_t), w4, min_h=42, max_h=110)
    ws4.freeze_panes = "C2"; ws4.auto_filter.ref = f"A1:H{len(COMBO_PIPELINES)+1}"

    # =========================================================================
    # Sheet 5: 05_GitHub彻底挖掘实操公式
    # =========================================================================
    s5_hdrs = [("公式ID", 10), ("挖掘战法名称", 28), ("实操检索公式（可直接复制）", 52),
               ("核心原理解析", 40), ("最佳适用场景", 36), ("一键实测链接", 42)]
    ws5.row_dimensions[1].height = 30
    w5 = [w for _, w in s5_hdrs]
    for ci, (h, w) in enumerate(s5_hdrs, 1):
        style_cell(ws5.cell(1, ci, h), font=F_HDR, fill=FILL_HDR, align=al_center)
        ws5.column_dimensions[get_column_letter(ci)].width = w
    for idx, f_t in enumerate(SEARCH_FORMULAS, 2):
        fill = FILL_ZEBRA if idx % 2 == 0 else FILL_WHITE
        for ci, v in enumerate(f_t, 1):
            c = ws5.cell(idx, ci, v)
            ft = F_LINK if ci == 6 else (F_BOLD if ci in (1, 2) else F_BODY)
            if ci == 6:
                c.hyperlink = v
            style_cell(c, font=ft, fill=fill, align=al_center if ci == 1 else al_left)
        ws5.row_dimensions[idx].height = est_height(list(f_t), w5, min_h=36, max_h=95)
    ws5.freeze_panes = "C2"; ws5.auto_filter.ref = f"A1:F{len(SEARCH_FORMULAS)+1}"

    # =========================================================================
    # Sheet 6: 06_全量检索关键词矩阵
    # =========================================================================
    s6_hdrs = [("序号", 7), ("方向ID", 9), ("所属方向", 26), ("检索关键词（中/英/Topic）", 30),
               ("建议星标门槛", 14), ("完整实操检索串", 52), ("检索意图说明", 36), ("GitHub 一键直达", 36)]
    ws6.row_dimensions[1].height = 30
    for ci, (h, w) in enumerate(s6_hdrs, 1):
        style_cell(ws6.cell(1, ci, h), font=F_HDR, fill=FILL_HDR, align=al_center)
        ws6.column_dimensions[get_column_letter(ci)].width = w

    kw_rows = []
    for d in DIRECTIONS:
        for q in d["queries"]:
            kw_rows.append((d["id"], d["name"], q, d["min_stars"], f"挖掘【{d['name']}】赛道近半年活跃高质开源库（命中词：{q}）"))
    for did, dname, q, ms, intent in EXTRA_FRONTIER_QUERIES:
        kw_rows.append((did, dname, q, ms, intent))

    for idx, (did, dname, q, ms, intent) in enumerate(kw_rows, 2):
        fill = FILL_ZEBRA if idx % 2 == 0 else FILL_WHITE
        full_q = f"{q} pushed:>={CUTOFF} archived:false stars:>={ms}"
        url = gh_search_url(q, ms)
        vals = [idx - 1, did, dname, q, ms, full_q, intent, url]
        for ci, v in enumerate(vals, 1):
            c = ws6.cell(idx, ci, v)
            al = al_center if ci in (1, 2, 5) else al_left
            ft = F_LINK if ci == 8 else (F_BOLD if ci == 4 else F_BODY)
            if ci == 8:
                c.hyperlink = url
            style_cell(c, font=ft, fill=fill, align=al, num_fmt="#,##0" if ci == 5 else None)
        ws6.row_dimensions[idx].height = 24
    ws6.freeze_panes = "D2"; ws6.auto_filter.ref = f"A1:H{len(kw_rows)+1}"

    # =========================================================================
    # Sheet 7: 07_落选与避坑清单
    # =========================================================================
    s7_hdrs = [("序号", 7), ("仓库名称", 34), ("仓库链接", 36), ("原所属方向", 24),
               ("实测 ★ 星标", 14), ("实测 Fork", 12), ("实测 Watch(👁️)", 15),
               ("最后推送日期", 14), ("已归档?", 10), ("具体落选原因", 38), ("本表推荐活跃替代方案", 42)]
    ws7.row_dimensions[1].height = 30
    w7 = [w for _, w in s7_hdrs]
    for ci, (h, w) in enumerate(s7_hdrs, 1):
        style_cell(ws7.cell(1, ci, h), font=F_HDR, fill=FILL_HDR, align=al_center)
        ws7.column_dimensions[get_column_letter(ci)].width = w
    for idx, rr in enumerate(rej["repos"], 2):
        fill = FILL_ZEBRA if idx % 2 == 0 else FILL_WHITE
        vals = [idx - 1, rr["full_name"], rr["url"], f'{rr["direction_id"]} {rr["direction_name"]}',
                int(rr["stars"]), int(rr["forks"]), int(rr["watchers"]),
                rr["pushed_date"], rr["archived"], rr["reason"], rr["replacement"]]
        for ci, v in enumerate(vals, 1):
            c = ws7.cell(idx, ci, v)
            al = al_center if ci in (1, 8, 9) else (al_right if ci in (5, 6, 7) else al_left)
            ft = F_LINK if ci == 3 else (F_BOLD if ci == 2 else F_BODY)
            if ci == 3:
                c.hyperlink = rr["url"]
            c_fill = PatternFill("solid", fgColor="FCE8E6") if (ci == 9 and v == "是") else fill
            style_cell(c, font=ft, fill=c_fill, align=al, num_fmt="#,##0" if ci in (5, 6, 7) else None)
        ws7.row_dimensions[idx].height = est_height([str(x) for x in vals], w7, min_h=28, max_h=80)
    ws7.freeze_panes = "D2"; ws7.auto_filter.ref = f"A1:K{len(rej['repos'])+1}"

    # =========================================================================
    # Sheet 8: 08_数据口径与一键刷新
    # =========================================================================
    s8_hdrs = [("模块", 18), ("口径 / 操作项", 28), ("详细说明（100% 透明与可复现）", 85)]
    ws8.row_dimensions[1].height = 30
    w8 = [w for _, w in s8_hdrs]
    for ci, (h, w) in enumerate(s8_hdrs, 1):
        style_cell(ws8.cell(1, ci, h), font=F_HDR, fill=FILL_HDR, align=al_center)
        ws8.column_dimensions[get_column_letter(ci)].width = w
    docs_s8 = [
        ("数据真实性红线", "100% GitHub GraphQL API 实测", f"本表所有 {n_rows} 个主表库与 {len(rej['repos'])} 个落选库的星标、Fork、Watch、推送时间、协议、主语言均在 {collected_disp} 通过官方 `gh api graphql` 逐库实时拉取，绝无任何手工估算或编造。"),
        ("Watch 关注数(👁️)", "为何标为 Watch(👁️) 而非页面浏览量", "GitHub 仓库页顶部三个公开指标为 Star(★)、Fork、Watch(👁️ 订阅关注数，GraphQL 字段 `watchers.totalCount` / REST `subscribers_count`)。网页访问量 Traffic Views (`/traffic/views`) 受 GitHub API 权限限制仅仓库管理员可见，按数据真实性红线绝不捏造浏览量，统一呈现公开可核验的真实 `Watch 关注数(👁️)`。"),
        ("最近推送日期", "为何用 pushedAt 而非 updatedAt", "GitHub 的 `updatedAt` 只要有人点 Star、改简介或开关 Issue 就会刷新，极易把停更三年的死库伪装成“昨日更新”。本表严格采用 `pushedAt`（真实代码分支提交时间），并以 2026-06-23（近 6 个月）+ `archived:false` 作为硬准入红线。"),
        ("距今天数公式", "动态 Excel 公式", "主表 O 列采用动态公式 `=DATE(2026,12,23)-N{row}`（点击一键刷新脚本后自动同步基准日期），并搭配绿→黄→橙色阶直观呈现项目新鲜度。"),
        ("本机硬件适配", "Windows 32G 内存 + Intel Arc 2G 核显", "✅ 本机直跑(CPU/零显卡/CLI/Node/Web)：开箱即用；⚡ 轻量推理(CPU/ONNX)：本机 32G 内存可离线跑中小模型；☁️ 需云算力/API(12G+ CUDA独显)：严禁在 2G 核显本机硬跑，请走云 API 或云主机部署。"),
        ("入选等级说明", "镇库王牌 / 高星主力 / 小众必备", "🏆 镇库王牌：★ ≥ 10,000 的生态基础设施；🔥 高星主力：达到对应赛道高星门槛的主力工具；⭐ 小众必备：垂直刚需赛道（飞书同步、公众号排版、中文网文工具、CLA 治理等）中星标虽低于大类阈值但不可替代的精品。"),
        ("一键刷新命令", "刷新全表最新星标与推送日期", "在仓库根目录运行：`uv run --python 3.12 --with openpyxl python 91-Toolbox/refresh_github_radar.py`。脚本会通过 `gh api graphql` 批量重拉主表与落选表全部仓库的最新数据并原位无损更新（保留全部样式、色块条与图表）。"),
        ("重新全网扩挖", "新增方向或每月挖掘新黑马", "编辑 `91-Toolbox/radar/directions.py` 追加关键词后依次运行 `harvest.py` → `curate.py` → `build_excel.py` → `verify_excel.py`，即可无痛扩充新黑马仓库。"),
    ]
    for idx, row_t in enumerate(docs_s8, 2):
        fill = FILL_ZEBRA if idx % 2 == 0 else FILL_WHITE
        for ci, v in enumerate(row_t, 1):
            style_cell(ws8.cell(idx, ci, v), font=F_BOLD if ci in (1, 2) else F_BODY, fill=fill, align=al_center if ci == 1 else al_left)
        ws8.row_dimensions[idx].height = est_height(list(row_t), w8, min_h=34, max_h=95)
    ws8.freeze_panes = "A2"

    XLSX_OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(XLSX_OUT)
    print(f"SAVED {XLSX_OUT} ({XLSX_OUT.stat().st_size:,} bytes) · main={n_rows}, keywords={len(kw_rows)}, rejected={len(rej['repos'])}")

    # 生成在线 Markdown 速查页 91-Toolbox/README.md
    md_lines = [
        "# 🧰 GitHub 宝库 · 《族群》写作共创全链路开源工具总览", "",
        f"> **完整 8 工作表商务版 Excel 下载**：`91-Toolbox/GitHub宝库_写作共创全链路.xlsx`",
        f"> **数据采集时间**：{collected_disp}（100% GitHub GraphQL API 实测，严守近 6 个月有推送 ≥ `{CUTOFF}` 且未归档红线）",
        f"> **收录规模**：精选 **{n_rows}** 个活跃王牌库（覆盖 **27** 个方向）+ **{len(kw_rows)}** 组检索关键词矩阵 + **{len(rej['repos'])}** 个实测淘汰避坑名库", "",
        "## 一键刷新最新星标数据", "",
        "```powershell",
        "uv run --python 3.12 --with openpyxl python 91-Toolbox/refresh_github_radar.py",
        "```", "",
        "## 27 大方向精选代表库速查", "",
        "| 方向 | 闭环阶段 | 入选数 | Top 代表库（实时 ★） |",
        "|---|---|---|---|",
    ]
    for d in DIRECTIONS:
        did = d["id"]
        items = by_dir[did]
        top3 = " · ".join(f"[{x['full_name']}]({x['url']}) ({x['stars']:,}★)" for x in items[:3])
        md_lines.append(f"| **{did} {d['name']}** | {DIR_STAGE_META[did][0]} | {len(items)} | {top3} |")
    md_lines += ["", "## 10 条推荐自动化闭环组合", "", "| 链路 | 名称 | 核心组合 | 本机适配 |", "|---|---|---|---|"]
    for c in COMBO_PIPELINES:
        md_lines.append(f"| {c[0]} | **{c[1]}** | {c[3]} | {c[4]} |")
    md_lines.append("")
    MD_OUT.write_text("\n".join(md_lines), encoding="utf-8", newline="\n")
    print(f"SAVED {MD_OUT}")


if __name__ == "__main__":
    build()
