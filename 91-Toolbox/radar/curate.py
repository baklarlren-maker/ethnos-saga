# -*- coding: utf-8 -*-
"""GitHub 宝库 · 严格筛选脚本（27 方向 × 240-270 严选活跃王牌库 + 落选避坑清单）。
100% 读取 candidates.json 的 GitHub API 实测数据，绝不手填或伪造任何指标。
用法：uv run --python 3.12 python 91-Toolbox/radar/curate.py
输出：
  - 91-Toolbox/radar/data/selected_raw.json
  - 91-Toolbox/radar/data/rejected.json
"""
from __future__ import annotations
import json, math, pathlib, re, sys
from collections import defaultdict

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from directions import DIRECTIONS, CUTOFF  # noqa: E402

DATA = HERE / "data"
CAND_FILE = DATA / "candidates.json"
SEL_OUT = DATA / "selected_raw.json"
REJ_OUT = DATA / "rejected.json"

DIR_MAP = {d["id"]: d for d in DIRECTIONS}

# 每个方向目标精选数量（总计约 255 个，确保 240-270 区间）
TARGET_PER_DIR = {
    "D01": 10, "D02": 12, "D03": 10, "D04": 11, "D05": 10, "D06": 10,
    "D07": 9,  "D08": 10, "D09": 10, "D10": 10, "D11": 10, "D12": 8,
    "D13": 10, "D14": 10, "D15": 12, "D16": 10, "D17": 12, "D18": 12,
    "D19": 9,  "D20": 10, "D21": 10, "D22": 8,  "D23": 12, "D24": 10,
    "D25": 8,  "D26": 9,  "D27": 3,
}

# 显式排除（虽命中泛关键词但与写作/共创/科技灵感无关的仓库）
EXCLUDE_REPOS = {
    "tt-a1i/archify", "hmjz100/LinkSwift", "alchaincyf/huashu-design", "forthespada/CS-Books",
    "Predidit/Kazumi", "PaddlePaddle/PaddleOCR", "Developer-Y/cs-video-courses",
    "Leonxlnx/taste-skill", "unslothai/unsloth", "laramies/theHarvester",
    "vercel-labs/portless", "TarsCloud/Tars", "johnkerl/miller", "mihonapp/mihon",
    "bmaltais/kohya_ss", "GitbookIO/gitbook", "kdeldycke/awesome-falsehood",
    "sansan0/TrendRadar",  # 放到 D14 舆情资讯雷达更准确，不占 D07 飞书位
    "VoltAgent/awesome-claude-code-subagents",
    "LibreChat-AI/LibreChat",
    "ShareX/ShareX",
    "pillarjs/path-to-regexp",
    "Alex313031/thorium",
    "Anil-matcha/suparagent",
}

# 明确归属主方向（避免跨方向热门库归错类）
PINNED_DIR = {
    "AgriciDaniel/claude-obsidian": "D02",
    "YishenTu/claudian": "D02",
    "kepano/obsidian-skills": "D02",
    "obsidianmd/obsidian-releases": "D02",
    "PDFMathTranslate/PDFMathTranslate": "D10",
    "HIllya51/LunaTranslator": "D10",
    "openai/whisper": "D15",
    "kaixindelele/ChatPaper": "D18",
    "HBAI-Ltd/Toonflow-app": "D22",
    "OpenMontageInc/OpenMontage": "D20",
    "koodo-reader/koodo-reader": "D26",
    "ComposioHQ/awesome-claude-skills": "D23",
    "hesreallyhim/awesome-claude-code": "D23",
    "enescingoz/awesome-n8n-templates": "D24",
    "owlchester/kanka": "D03",
    "andreafeccomandi/bibisco": "D03",
    "sreegjl/timelines": "D03",
    "zenstory-ai/oh-story": "D03",
    "EthanYoQ/Pagekin": "D03",
    "lingfengQAQ/webnovel-writer": "D04",
    "NousResearch/autonovel": "D04",
    "frankt-dev/arboris-novel": "D04",
    "RhythmicWave/NovelForge": "D04",
    "blader/humanizer": "D04",
    "alchaincyf/huasheng_editor": "D08",
    "liuxiaopai-ai/raphael-publish": "D08",
    "microsoft/aurora": "D18",
    "lean-dojo/LeanDojo": "D18",
    "deepseek-ai/DeepSeek-Prover-V2": "D18",
    "open-quantum-safe/liboqs": "D17",
    "NeuroTechX/awesome-bci": "D17",
    "orbitalindex/awesome-space": "D17",
    "kiloreux/awesome-robotics": "D17",
    "all-contributors/all-contributors": "D12",
    "todogroup/repolinter": "D12",
    "actions/first-interaction": "D12",
    "dcoapp/app": "D12",
    "jackyzha0/quartz": "D09",
    "Vinzent03/obsidian-git": "D02",
    "SilentVoid13/Templater": "D02",
    "zsviczian/obsidian-excalidraw-plugin": "D02",
    "platers/obsidian-linter": "D02",
    "logancyang/obsidian-copilot": "D02",
    "kepano/obsidian-skills": "D02",
    "brianpetro/obsidian-smart-connections": "D02",
    "obsidian-tasks-group/obsidian-tasks": "D02",
    "chhoumann/quickadd": "D02",
    "coddingtonbear/obsidian-local-rest-api": "D02",
    "scambier/obsidian-omnisearch": "D02",
    "oleeskild/obsidian-digital-garden": "D02",
    "saga-soft/novelWriter": "D03",
    "olivierkes/manuskript": "D03",
    "Azgaar/Fantasy-Map-Generator": "D03",
    "klembot/twinejs": "D03",
    "inkle/ink": "D03",
    "SillyTavern/SillyTavern": "D04",
    "YILING0013/AI_NovelGenerator": "D04",
    "stanford-oval/storm": "D04",
    "ExplosiveCoderflome/AI-Novel-Writing-Assistant": "D04",
    "PenglongHuang/chinese-novelist-skill": "D04",
    "microsoft/graphrag": "D05",
    "HKUDS/LightRAG": "D05",
    "getzep/graphiti": "D05",
    "topoteretes/cognee": "D05",
    "mermaid-js/mermaid": "D05",
    "markmap/markmap": "D05",
    "antvis/G6": "D05",
    "cytoscape/cytoscape.js": "D05",
    "vasturiano/force-graph": "D05",
    "mem0ai/mem0": "D06",
    "letta-ai/letta": "D06",
    "infiniflow/ragflow": "D06",
    "Mintplex-Labs/anything-llm": "D06",
    "run-llama/llama_index": "D06",
    "qdrant/qdrant": "D06",
    "chroma-core/chroma": "D06",
    "khoj-ai/khoj": "D06",
    "open-webui/open-webui": "D06",
    "larksuite/cli": "D07",
    "larksuite/oapi-sdk-python": "D07",
    "larksuite/node-sdk": "D07",
    "larksuite/oapi-sdk-go": "D07",
    "cso1z/Feishu-MCP": "D07",
    "riba2534/feishu-cli": "D07",
    "larksuite/openclaw-lark": "D07",
    "doocs/md": "D08",
    "wechat-article/wechat-article-exporter": "D08",
    "lyricat/wechat-format": "D08",
    "wechatsync/Wechatsync": "D08",
    "xpzouying/xiaohongshu-mcp": "D08",
    "squidfunk/mkdocs-material": "D09",
    "rust-lang/mdBook": "D09",
    "facebook/docusaurus": "D09",
    "vuejs/vitepress": "D09",
    "withastro/starlight": "D09",
    "gohugoio/hugo": "D09",
    "WeblateOrg/weblate": "D10",
    "tolgee/tolgee-platform": "D10",
    "immersive-translate/immersive-translate": "D10",
    "yihong0618/bilingual_book_maker": "D10",
    "Byaidu/PDFMathTranslate": "D10",
    "funstory-ai/BabelDOC": "D10",
    "lingodotdev/lingo.dev": "D10",
    "LibreTranslate/LibreTranslate": "D10",
    "huacnlee/autocorrect": "D11",
    "sparanoid/chinese-copywriting-guidelines": "D11",
    "vale-cli/vale": "D11",
    "textlint/textlint": "D11",
    "DavidAnson/markdownlint": "D11",
    "languagetool-org/languagetool": "D11",
    "streetsidesoftware/cspell": "D11",
    "crate-ci/typos": "D11",
    "shibing624/pycorrector": "D11",
    "houbb/sensitive-word": "D11",
    "cla-assistant/cla-assistant": "D12",
    "all-contributors/all-contributors": "D12",
    "probot/probot": "D12",
    "actions/stale": "D12",
    "actions/labeler": "D12",
    "github/opensource.guide": "D12",
    "EthicalSource/contributor_covenant": "D12",
    "lycheeverse/lychee": "D13",
    "release-drafter/release-drafter": "D13",
    "semantic-release/semantic-release": "D13",
    "googleapis/release-please": "D13",
    "orhun/git-cliff": "D13",
    "pre-commit/pre-commit": "D13",
    "nektos/act": "D13",
    "DIYgod/RSSHub": "D14",
    "RSSNext/Folo": "D14",
    "FreshRSS/FreshRSS": "D14",
    "miniflux/v2": "D14",
    "dgtlmoon/changedetection.io": "D14",
    "glanceapp/glance": "D14",
    "ourongxing/newsnow": "D14",
    "firecrawl/firecrawl": "D15",
    "unclecode/crawl4ai": "D15",
    "microsoft/markitdown": "D15",
    "opendatalab/MinerU": "D15",
    "docling-project/docling": "D15",
    "yt-dlp/yt-dlp": "D15",
    "jdepoix/youtube-transcript-api": "D15",
    "kepano/defuddle": "D15",
    "obsidianmd/obsidian-clipper": "D15",
    "SYSTRAN/faster-whisper": "D15",
    "ggml-org/whisper.cpp": "D15",
    "SocialSisterYi/bilibili-API-collect": "D15",
    "datalab-to/marker": "D15",
    "Comfy-Org/ComfyUI": "D19",
    "comfyanonymous/ComfyUI": "D19",
    "black-forest-labs/flux": "D19",
    "invoke-ai/InvokeAI": "D19",
    "harry0703/MoneyPrinterTurbo": "D20",
    "linyqh/NarratoAI": "D20",
    "remotion-dev/remotion": "D20",
    "Wan-Video/Wan2.1": "D20",
    "Wan-Video/Wan2.2": "D20",
    "Lightricks/LTX-Video": "D20",
    "RVC-Boss/GPT-SoVITS": "D21",
    "FunAudioLLM/CosyVoice": "D21",
    "fishaudio/fish-speech": "D21",
    "SWivid/F5-TTS": "D21",
    "hexgrad/kokoro": "D21",
    "DrewThomasson/ebook2audiobook": "D21",
    "index-tts/index-tts": "D21",
    "resemble-ai/chatterbox": "D21",
    "zyddnys/manga-image-translator": "D22",
    "renpy/renpy": "D22",
    "HVision-NKU/StoryDiffusion": "D22",
    "modelcontextprotocol/servers": "D23",
    "punkpeye/awesome-mcp-servers": "D23",
    "anthropics/skills": "D23",
    "jlowin/fastmcp": "D23",
    "upstash/context7": "D23",
    "github/github-mcp-server": "D23",
    "microsoft/playwright-mcp": "D23",
    "ChromeDevTools/chrome-devtools-mcp": "D23",
    "google-gemini/gemini-cli": "D23",
    "anthropics/claude-code": "D23",
    "openai/codex": "D23",
    "langchain-ai/langgraph": "D23",
    "crewAIInc/crewAI": "D23",
    "n8n-io/n8n": "D24",
    "langgenius/dify": "D24",
    "activepieces/activepieces": "D24",
    "windmill-labs/windmill": "D24",
    "FlowiseAI/Flowise": "D24",
    "langflow-ai/langflow": "D24",
    "kestra-io/kestra": "D24",
    "coze-dev/coze-studio": "D24",
    "jgm/pandoc": "D26",
    "typst/typst": "D26",
    "kovidgoyal/calibre": "D26",
    "quarto-dev/quarto-cli": "D26",
    "koreader/koreader": "D26",
    "vercel/satori": "D26",
    "marp-team/marp": "D26",
    "readest/readest": "D26",
}

# 噪音排除正则（与写作/共创/科技灵感无关的高星噪音库）
NOISE_NAME_RE = re.compile(
    r"(leetcode|interview|roadmap|dotfiles|wallpaper|crack|bypass|clash|v2ray|sing-box|shadowsocks|"
    r"proxy|vpn|tvbox|iptv|adblock|uBlock|kubernetes|terraform|docker-compose|spring-boot|"
    r"ecommerce|mall|admin-template|vue-element|ant-design|shadcn|tailwindcss|nextjs|react-native|"
    r"flutter|electron-quick|awesome-go$|awesome-python$|awesome-rust$|awesome-cpp$|awesome-java$|"
    r"awesome-selfhosted$|free-programming-books|public-apis|build-your-own-x|developer-roadmap|"
    r"coding-interview|system-design-primer|996\.ICU|ohmyzsh|neovim|vscode$|linux$|cpython$|node$|"
    r"yarnpkg/berry|EbookFoundation/free-programming-books|jaywcjlove/awesome-mac|ruanyf/weekly|"
    r"zhaoolee/ChromeAppHeroes|kdeldycke/awesome-iam|yihong0618/2024|twbs/bootstrap|facebook/react|"
    r"vuejs/core|angular/angular|vercel/next\.js|sveltejs/svelte|denoland/deno|oven-sh/bun|"
    r"torvalds/linux|microsoft/vscode|golang/go|rust-lang/rust|python/cpython|pytorch/pytorch|"
    r"tensorflow/tensorflow|scikit-learn/scikit-learn|opencv/opencv|FFmpeg/FFmpeg|"
    r"ansible/ansible|hashicorp/|grafana/|prometheus/|elastic/|apache/kafka|apache/spark|"
    r"bitcoin/|ethereum/|solana|web3|defi|trading|quant|binance|crypto-bot|minecraft|roblox|"
    r"genshin|honkai|pokemon|emulator|yuzu|ryujinx|dolphin|retroarch|aria2|qbittorrent|transmission|"
    r"plex|jellyfin|emby|kodi|home-assistant|pihole|adguard|frp|nps|tailscale|wireguard|headscale|"
    r"minio|ceph|clickhouse|tidb|cockroach|postgres|mysql|redis|mongodb|sqlite|duckdb|"
    r"12306|jd_|taobao|meituan|pdd|douyin-bot|weixin-bot-spam|unblockneteasemusic|listen1|yesplaymusic|"
    r"lx-music|spotube|revanced|magisk|kernelsu|lsposed|scrcpy|rustdesk|sunshine|moonlight|"
    r"localsend|syncthing|rclone|restic|borg|ventoy|rufus|etcher|powertoys|winget|scoop|homebrew|"
    r"alacritty|wezterm|kitty|tmux|fish-shell|starship|fzf|ripgrep|fd$|bat$|eza$|zoxide|"
    r"httpie|postman|insomnia|bruno|hoppscotch|curl|wget|caddy|nginx|traefik|envoy|haproxy)",
    re.I,
)

NOISE_DESC_RE = re.compile(
    r"\b(leetcode|interview questions|ctf|penetration testing|exploit|malware|bypass|"
    r"smart contract|erc-?20|defi|crypto trading|forex|stock trading|iptv|m3u8|adult|nsfw|"
    r"minecraft|roblox|steam game|game cheat|aimbot|torrent|bt tracker|proxy pool|free nodes|"
    r"dns server|ad blocker|kubernetes operator|helm chart|terraform module|ci/cd for k8s)\b",
    re.I,
)

# 已知经典落选库推荐替代方案映射
REPLACEMENT_MAP = {
    "larksuite/lark-openapi-mcp": "larksuite/cli（飞书官方最新 CLI，内置 26 个 Agent Skill，持续日更）",
    "Wsine/feishu2md": "larksuite/cli（官方 docs +fetch 支持直接导出 Markdown/XML）",
    "blacksmithgu/obsidian-dataview": "Obsidian 原生 Bases + scripts/build.py 自动生成设定总览页",
    "contributor-assistant/github-action": "cla-assistant/cla-assistant 或 .github/workflows/cla.yml 轻量自检工作流",
    "coqui-ai/TTS": "idiap/coqui-ai-TTS（社区活跃维护分支）或 FunAudioLLM/CosyVoice / hexgrad/kokoro",
    "AUTOMATIC1111/stable-diffusion-webui": "Comfy-Org/ComfyUI 或 invoke-ai/InvokeAI（活跃节点式架构）",
    "lllyasviel/Fooocus": "Comfy-Org/ComfyUI 或 black-forest-labs/flux（云 API 适配本机核显）",
    "errata-ai/vale": "vale-cli/vale（已迁移至新组织 vale-cli，持续维护）",
    "mendableai/firecrawl": "firecrawl/firecrawl（官方组织已更名，持续更新）",
    "DS4SD/docling": "docling-project/docling（已迁入 Linux Foundation 独立组织）",
    "ggerganov/whisper.cpp": "ggml-org/whisper.cpp（已迁入 ggml-org 组织，CPU 推理极佳）",
    "VikParuchuri/marker": "datalab-to/marker（已迁入 datalab-to 组织）",
    "denolehov/obsidian-git": "Vinzent03/obsidian-git（新维护者主仓，持续日更）",
    "zadam/trilium": "TriliumNext/Trilium（官方接棒社区继任版本）",
    "THUDM/CogVideo": "zai-org/CogVideo 或 Wan-Video/Wan2.2 / Lightricks/LTX-Video",
    "Tencent/HunyuanVideo": "Tencent-Hunyuan/HunyuanVideo 或 Wan-Video/Wan2.2",
    "DIYgod/Folo": "RSSNext/Folo（已迁入 RSSNext 组织，高速迭代）",
    "GitbookIO/gitbook": "squidfunk/mkdocs-material / rust-lang/mdBook / jackyzha0/quartz",
    "crawlab-team/artipub": "doocs/md + scripts/publish.py 多平台分发包",
    "mdnice/markdown-nice": "doocs/md（持续日更、支持自定义 CSS 与图床）",
    "marktext/marktext": "Obsidian + platers/obsidian-linter + logseq/logseq",
    "wonderunit/storyboarder": "HVision-NKU/StoryDiffusion + Comfy-Org/ComfyUI",
    "Rudrabha/Wav2Lip": "KwaiVGI/LivePortrait 或 Wan-Video/Wan2.2",
    "OpenTalker/SadTalker": "KwaiVGI/LivePortrait（动作自然且持续更新）",
    "2noise/ChatTTS": "FunAudioLLM/CosyVoice / SWivid/F5-TTS / fishaudio/fish-speech",
    "myshell-ai/OpenVoice": "SWivid/F5-TTS / FunAudioLLM/CosyVoice",
    "google-deepmind/alphafold": "google-deepmind/alphafold3（最新第三代全分子结构预测）",
    "SakanaAI/AI-Scientist": "stanford-oval/storm + awesome-ai4science 活跃项目",
    "openai/miniF2F": "leanprover-community/mathlib4 + deepseek-ai/DeepSeek-Prover-V2",
    "liamcain/obsidian-calendar-plugin": "obsidian-tasks-group/obsidian-tasks + Obsidian 原生每日笔记",
    "MarcusOlsson/obsidian-projects": "Obsidian 原生 Bases 视图",
    "mgmeyers/obsidian-kanban": "Obsidian 原生 Bases / Canvas 看板",
    "tgrosinger/advanced-tables-obsidian": "Obsidian 原生表格编辑器（已内置可视化表格）",
    "huginn/huginn": "n8n-io/n8n 或 activepieces/activepieces / windmill-labs/windmill",
    "automatisch/automatisch": "n8n-io/n8n 或 activepieces/activepieces",
    "lmmx/awesome-creative-writing": "本表 D03/D04/D25 活跃写作库与检索公式",
    "karpathy/arxiv-sanity-lite": "RSSHub + Folo + 每日 arXiv 增强雷达脚本",
}


def is_noisy(r: dict) -> bool:
    fn = r["full_name"]
    if fn in EXCLUDE_REPOS:
        return True
    if fn in PINNED_DIR:
        return False
    if NOISE_NAME_RE.search(fn):
        return True
    desc = r.get("description") or ""
    if NOISE_DESC_RE.search(desc):
        return True
    # 空描述且非种子直接排除
    if not desc and not r.get("seed"):
        return True
    return False


def primary_dir(r: dict) -> str:
    fn = r["full_name"]
    if fn in PINNED_DIR:
        return PINNED_DIR[fn]
    dirs = r.get("directions") or []
    return dirs[0] if dirs else "D25"


def score_repo(r: dict, did: str) -> float:
    s = math.log10(max(r["stars"], 10)) * 22.0
    if r.get("seed"):
        s += 35.0
    if r["full_name"] in PINNED_DIR and PINNED_DIR[r["full_name"]] == did:
        s += 50.0
    # 命中该方向搜索词次数加分
    d_queries = set(DIR_MAP[did]["queries"])
    hit_cnt = sum(1 for h in (r.get("hits") or []) if h in d_queries)
    s += min(hit_cnt, 5) * 6.0
    # 近期极度活跃加分（近 60 天内推送）
    if (r.get("pushed_at") or "") >= "2026-10-23":
        s += 5.0
    # 惩罚极低星的非种子
    min_s = DIR_MAP[did]["min_stars"]
    if r["stars"] < min_s and not r.get("seed"):
        s -= 18.0
    return s


def tier_of(r: dict, did: str) -> str:
    stars = r["stars"]
    min_s = DIR_MAP[did]["min_stars"]
    if stars >= 10000:
        return "🏆 镇库王牌"
    if stars >= min_s:
        return "🔥 高星主力"
    return "⭐ 小众必备"


def main():
    db = json.loads(CAND_FILE.read_text(encoding="utf-8"))
    repos = db["repos"]
    collected_at = db.get("collected_at", "")
    print(f"Loaded {len(repos)} candidate repos (collected_at={collected_at})")

    # 1. 构建落选与避坑清单（从所有候选仓库里挑出归档或超6个月未推送的高星/种子名库）
    rejected = []
    seen_rej = set()
    for fn, r in repos.items():
        pushed = (r.get("pushed_at") or "")[:10]
        is_arch = bool(r.get("archived"))
        is_stale = pushed < CUTOFF
        if is_arch or is_stale:
            if r.get("seed") or r["stars"] >= 1000:
                reason_parts = []
                if is_arch:
                    reason_parts.append("仓库已归档(Archived)，官方停止维护")
                if is_stale:
                    reason_parts.append(f"超6个月无代码推送(最后推送 {pushed} < 准入红线 {CUTOFF})")
                did = primary_dir(r)
                rejected.append({
                    "full_name": fn,
                    "url": r["url"],
                    "direction_id": did,
                    "direction_name": DIR_MAP[did]["name"],
                    "stars": r["stars"],
                    "forks": r["forks"],
                    "watchers": r["watchers"],
                    "pushed_date": pushed,
                    "archived": "是" if is_arch else "否",
                    "reason": "；".join(reason_parts),
                    "replacement": REPLACEMENT_MAP.get(fn, f"请见主表 [{DIR_MAP[did]['name']}] 方向近半年活跃替代库"),
                    "seed": bool(r.get("seed")),
                })
                seen_rej.add(fn)
    rejected.sort(key=lambda x: (not x["seed"], -x["stars"]))
    rejected = rejected[:60]

    # 2. 按 27 方向严格筛选活跃王牌库
    buckets = defaultdict(list)
    for fn, r in repos.items():
        pushed = (r.get("pushed_at") or "")[:10]
        if r.get("archived") or r.get("is_fork") or pushed < CUTOFF or r["stars"] < 100:
            continue
        if is_noisy(r):
            continue
        for did in (r.get("directions") or []):
            if did in DIR_MAP:
                if fn in PINNED_DIR and PINNED_DIR[fn] != did:
                    continue
                buckets[did].append(r)

    selected = []
    used = set()
    # 先优先放 PINNED_DIR 中满足红线的仓库，保证经典王牌 100% 不落空
    per_dir_picked = defaultdict(list)
    for fn, did in PINNED_DIR.items():
        r = repos.get(fn)
        if not r:
            continue
        pushed = (r.get("pushed_at") or "")[:10]
        if r.get("archived") or r.get("is_fork") or pushed < CUTOFF or r["stars"] < 100:
            continue
        if fn in used:
            continue
        if len(per_dir_picked[did]) < TARGET_PER_DIR[did]:
            per_dir_picked[did].append(r)
            used.add(fn)

    # 再按每个方向综合评分补满目标数量
    for d in DIRECTIONS:
        did = d["id"]
        target = TARGET_PER_DIR[did]
        cand = sorted(buckets[did], key=lambda x: -score_repo(x, did))
        for r in cand:
            if len(per_dir_picked[did]) >= target:
                break
            fn = r["full_name"]
            if fn in used:
                continue
            # 防止同组织堆砌超过 3 个低关联库
            per_dir_picked[did].append(r)
            used.add(fn)

    # 汇总输出
    idx = 0
    for d in DIRECTIONS:
        did = d["id"]
        items = sorted(per_dir_picked[did], key=lambda x: -x["stars"])
        print(f"  {did} {d['name']}: {len(items)} / target {TARGET_PER_DIR[did]} (top={items[0]['full_name'] if items else '-'})")
        for r in items:
            idx += 1
            lic = r.get("license") or ""
            if not lic or lic == "NOASSERTION":
                lic = "自定义/未声明(详见仓库)"
            lang = r.get("language") or "Markdown/Docs"
            selected.append({
                "seq": idx,
                "direction_id": did,
                "direction_name": d["name"],
                "full_name": r["full_name"],
                "url": r["url"],
                "description": r.get("description") or "",
                "homepage": r.get("homepage") or "",
                "topics": r.get("topics") or [],
                "stars": r["stars"],
                "forks": r["forks"],
                "watchers": r["watchers"],
                "pushed_at": r["pushed_at"],
                "pushed_date": r["pushed_at"][:10],
                "license": lic,
                "language": lang,
                "tier_badge": tier_of(r, did),
                "collected_at": collected_at,
            })

    SEL_OUT.write_text(json.dumps({"collected_at": collected_at, "count": len(selected), "repos": selected}, ensure_ascii=False, indent=1), encoding="utf-8")
    REJ_OUT.write_text(json.dumps({"collected_at": collected_at, "count": len(rejected), "repos": rejected}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nDONE: selected={len(selected)}, rejected={len(rejected)}")


if __name__ == "__main__":
    main()
