# -*- coding: utf-8 -*-
"""飞书新知识库同步（单向发布 + 严格降级 + 必读星级多维表格 + 评论回流），基于飞书官方 CLI `lark-cli`。
前置：lark-cli 已安装并完成 `lark-cli config init --new` 与 `lark-cli auth login --recommend`（凭据存系统钥匙串，不落盘）。

用法：
  uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py init                 # 新建知识空间 + 栏目节点（只需一次）
  uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push [--all] [--dry-run] [paths...]
  uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py bitable [--dry-run]  # 单独初始化/同步必读星级多维表格
  uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py comments [--to-github]
  uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py status
原则：只写入「新建的知识库」，绝不触碰原《族群》知识库。映射表存于 _private/feishu_map.json。
"""
from __future__ import annotations
import argparse, datetime, hashlib, json, os, re, shutil, subprocess, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT, split_fm, read, load_names, flat_names, LINK_RE  # noqa

MAP = ROOT / "_private" / "feishu_map.json"
STAGE = ROOT / "06-Publish" / "feishu"
_WIN_EXE = pathlib.Path.home() / "AppData/Roaming/npm/node_modules/@larksuite/cli/bin/lark-cli.exe"
LARK = str(_WIN_EXE) if _WIN_EXE.exists() else (shutil.which("lark-cli") or "lark-cli")
SPACE_NAME = "《族群》共创知识库 · 新版（自动同步）"
BITABLE_TITLE = "📊 必读星级与每日更新总表"
BITABLE_TABLE_NAME = "星级必读与更新总表"

SECTIONS = [  # (key, 标题, 本地路径前缀列表)
    ("home", "🏠 首页门户", ["README.md", "README.en.md", "90-System/READING-ROADMAP.md", "90-System/CONTENT-GOVERNANCE-SOP.md", "90-System/PORTABLE-SETUP-GUIDE.md"]),
    ("bible", "🧬 设定总览（自动生成）", ["01-Canon/_dashboard.md"]),
    ("inbox", "💡 灵感卡收件箱", ["00-Inbox/"]),
    ("existence", "🌐 存在类别", ["01-Canon/existences/"]),
    ("world", "🪐 世界与地点", ["01-Canon/worlds/", "01-Canon/places/"]),
    ("character", "👤 人物", ["01-Canon/characters/"]),
    ("faction", "🏛️ 势力", ["01-Canon/factions/"]),
    ("tech", "⚙️ 科技与事件", ["01-Canon/tech/", "01-Canon/events/", "01-Canon/glossary/"]),
    ("outline", "🗺️ 大纲与时间线", ["03-Outline/"]),
    ("zh", "📖 正文 · 中文", ["02-Manuscript/zh/"]),
    ("en", "📘 Manuscript · English", ["02-Manuscript/en/"]),
    ("weekly", "🔭 每周认知边界", ["04-Insight/frontier-weekly/"]),
    ("daily", "✨ 每日震撼", ["04-Insight/daily-wonder/"]),
    ("community", "🤝 共创与贡献", ["CONTRIBUTING.md", "CONTRIBUTING.en.md", "FAN-WORKS-POLICY.md", "CLA.md",
                                  "LICENSE-CONTENT.md", "AI-DISCLOSURE.md", "05-Community/", "90-System/canon-tiers.md"]),
    ("toolbox", "🧰 GitHub 宝库", ["91-Toolbox/README.md"]),
    ("changelog", "📝 更新日志", ["90-System/rename-log.md", "90-System/retcon-log.md", "CHANGELOG.md"]),
]
SKIP_NAMES = {"README.md", "PROMPTS.md", "_learning-log.md"}

STAR_LABELS = {
    5: "⭐⭐⭐⭐⭐ 必读基石",
    4: "⭐⭐⭐⭐ 强推精读",
    3: "⭐⭐⭐ 选读参考",
}

BITABLE_FIELDS = [
    {"type": "text", "name": "标题"},
    {"type": "text", "name": "更新日期"},
    {
        "type": "select", "name": "所属板块", "multiple": False,
        "options": [
            {"name": "正史设定"}, {"name": "主线大纲"}, {"name": "必读路线图与规范"},
            {"name": "连载正文"}, {"name": "每日震撼"}, {"name": "每周认知边界"},
            {"name": "前沿灵感卡"}, {"name": "开源工具宝库"},
        ],
    },
    {
        "type": "select", "name": "必读星级", "multiple": False,
        "options": [
            {"name": "⭐⭐⭐⭐⭐ 必读基石"},
            {"name": "⭐⭐⭐⭐ 强推精读"},
            {"name": "⭐⭐⭐ 选读参考"},
        ],
    },
    {"type": "text", "name": "一句话亮点"},
    {"type": "text", "name": "关联设定"},
    {"type": "text", "name": "飞书文档链接", "style": {"type": "url"}},
    {
        "type": "select", "name": "状态", "multiple": False,
        "options": [{"name": "canon"}, {"name": "published"}, {"name": "inbox"}, {"name": "draft"}],
    },
]


def lark(*args, dry=False):
    cmd = [LARK, *args, "--format", "json"]
    if dry:
        print("  DRY:", " ".join(args)); return {"ok": True, "data": {}}
    env = {**os.environ, "LARKSUITE_CLI_NO_UPDATE_NOTIFIER": "1", "LARKSUITE_CLI_NO_SKILLS_NOTIFIER": "1"}
    p = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8")
    try:
        out = json.loads(p.stdout or "{}")
    except json.JSONDecodeError:
        out = {"ok": False, "raw": (p.stdout or "")[:500]}
    if p.returncode == 10:
        sys.exit(f"[需确认] 高风险操作被拦截，请人工确认后再执行：{p.stdout[:400]}")
    if p.returncode != 0 or not out.get("ok", p.returncode == 0):
        print(f"[lark-cli 失败] {' '.join(args)}\n  {(p.stderr or p.stdout)[:600]}")
        return None
    return out


def load_map():
    return json.loads(MAP.read_text(encoding="utf-8")) if MAP.exists() else {"space_id": None, "sections": {}, "docs": {}}


def save_map(m):
    MAP.parent.mkdir(parents=True, exist_ok=True)
    MAP.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")


def section_of(rel: str):
    for key, _, prefixes in SECTIONS:
        for pre in prefixes:
            if rel == pre or (pre.endswith("/") and rel.startswith(pre)):
                return key
    return None


def candidates(paths=None):
    files = [ROOT / p for p in paths] if paths else sorted(ROOT.rglob("*.md"))
    for p in files:
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith(("_private", "06-Publish", ".", "node_modules", "site/", "90-System/templates", "90-System/showcase-kit", "08-Raw/")):
            continue
        if p.name in SKIP_NAMES and "/" in rel and rel != "91-Toolbox/README.md":
            continue
        if section_of(rel):
            yield p, rel


def _mermaid_to_relation_table(mermaid_src: str) -> str:
    """将 _dashboard.md 的 Mermaid graph LR 转为飞书原生清晰关系速查表。"""
    labels = {}
    for m in re.finditer(r'^\s*([A-Za-z0-9_]+)\["([^"]+)"\]', mermaid_src, re.M):
        labels[m.group(1)] = m.group(2)
    edges = []
    for m in re.finditer(r'^\s*([A-Za-z0-9_]+)\s*-->\s*(?:\|"([^"]*)"\|\s*)?([A-Za-z0-9_]+)', mermaid_src, re.M):
        src = labels.get(m.group(1), m.group(1).replace("_", "-"))
        rel_type = (m.group(2) or "关联").strip()
        dst = labels.get(m.group(3), m.group(3).replace("_", "-"))
        edges.append((src, rel_type, dst))
    if not edges:
        return "> （本页关系网在 GitHub / Obsidian 中以交互图谱展示）"
    lines = [
        "> 飞书端自动降级视图（原 Mermaid 图谱已在 GitHub / Obsidian 中保留交互渲染，以下为等价有向关系速查表）：",
        "",
        "| 起点实体 | 关系类型 | 目标实体 |",
        "|---|---|---|",
    ]
    for s, r, d in edges:
        lines.append(f"| {s} | {r} | {d} |")
    return "\n".join(lines)


def degrade_for_feishu(body: str, rel: str = "") -> str:
    """严格降级为飞书 100% 原生可读 Markdown：去 <picture>、去 SVG 分隔条、去 shields.io 外链徽章、降级 Mermaid。"""
    # 1. 移除 <picture>...</picture> 深浅模式头图块
    body = re.sub(r"<picture\b[^>]*>.*?</picture>", "", body, flags=re.S | re.I)
    # 2. 移除 SVG 分隔条与本地 SVG 图片
    body = re.sub(r"!\[[^\]]*\]\([^)]*\.svg(?:\?[^)]*)?\)", "", body, flags=re.I)
    body = re.sub(r"<img\b[^>]*\.svg[^>]*>", "", body, flags=re.I)
    # 3. 剥离 img.shields.io 徽章（兼容包在 <a> 里的 HTML <img> 与 Markdown 语法）
    body = re.sub(r"<a\b[^>]*>\s*<img\b[^>]*img\.shields\.io[^>]*>\s*</a>", "", body, flags=re.S | re.I)
    body = re.sub(r"<img\b[^>]*img\.shields\.io[^>]*>", "", body, flags=re.I)
    body = re.sub(r"\[!\[[^\]]*\]\(https://img\.shields\.io/[^)]+\)\]\([^)]+\)", "", body)
    body = re.sub(r"!\[[^\]]*\]\(https://img\.shields\.io/[^)]+\)", "", body)
    # 4. 清理空 HTML 居中容器与页内 HTML 锚点栏（飞书不支持 GitHub 风格 #中文锚点）
    body = re.sub(r"<p\b[^>]*>\s*(?:<a\b[^>]*href=\"#[^\"]*\"[^>]*>.*?</a>\s*·?\s*)+</p>", "", body, flags=re.S | re.I)
    body = re.sub(r"</?(?:div|p)\b[^>]*>", "", body, flags=re.I)
    # 5. 处理 Mermaid 代码块
    if rel == "01-Canon/_dashboard.md":
        body = re.sub(r"```mermaid\s*\n(.*?)```", lambda m: _mermaid_to_relation_table(m.group(1)), body, flags=re.S)
    else:
        body = re.sub(r"```mermaid\s*\n.*?```", "", body, flags=re.S)
    # 6. 清理表格里因为剥离徽章留下的纯空白单元格，替换为“已启用（文字见左列）”
    fixed_lines = []
    for line in body.splitlines():
        if line.startswith("|") and line.endswith("|") and not set(line.replace("|", "").replace("-", "").replace(":", "").strip()) == set():
            cells = line.split("|")
            # 保留首尾空槽，检查中间单元格是否因删徽章变空
            if len(cells) >= 5 and cells[3].strip() == "":
                cells[3] = " 飞书文字降级（见左列） "
                line = "|".join(cells)
        fixed_lines.append(line.rstrip())
    body = "\n".join(fixed_lines)
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body.strip()


def render(p: pathlib.Path, rel: str, m: dict, names: dict) -> tuple[str, str]:
    """Obsidian Markdown → 飞书可导入降级 Markdown：去 frontmatter、wikilink 转飞书链接、去外链徽章与 Mermaid。"""
    fm, body, _ = split_fm(read(p))
    en = "/en/" in rel or rel.endswith(".en.md")

    def link(mt):
        target, alias = mt.group(1).strip(), mt.group(2)
        n = names.get(target)
        text = alias or (n and (n.get("en") if en else n.get("zh"))) or target
        doc = next((d for r, d in m["docs"].items() if pathlib.Path(r).stem == target), None)
        return f"[{text}]({doc['url']})" if doc and doc.get("url") else text

    body = LINK_RE.sub(link, body)
    body = re.sub(r"<!-- AUTO:[A-Z_]+ (START|END) -->\n?", "", body)
    body = degrade_for_feishu(body, rel)
    title = fm.get("title") or fm.get("name_zh") or next((l[2:].strip() for l in body.splitlines() if l.startswith("# ")), p.stem)
    if fm.get("id") and str(fm.get("id")).startswith(("ch-", "EXS", "CHR", "WLD", "FAC", "LOC", "TEC", "EVT")):
        title = f"{fm['id']} · {title}" if not str(title).startswith(str(fm["id"])) else title
    footer = f"\n\n---\n> 本页由 GitHub 主库自动同步并完成飞书端降级排版：`{rel}` · {datetime.datetime.now():%Y-%m-%d %H:%M}。请勿在飞书直接修改，意见请用评论（会回流到 GitHub Issue）。\n"
    return str(title), body + footer


def _bitable_board_of(rel: str) -> str:
    if rel.startswith("01-Canon/"):
        return "正史设定"
    if rel.startswith("03-Outline/"):
        return "主线大纲"
    if rel.startswith("90-System/"):
        return "必读路线图与规范"
    if rel.startswith("02-Manuscript/"):
        return "连载正文"
    if rel.startswith("04-Insight/daily-wonder/"):
        return "每日震撼"
    if rel.startswith("04-Insight/frontier-weekly/"):
        return "每周认知边界"
    if rel.startswith("00-Inbox/"):
        return "前沿灵感卡"
    if rel.startswith("91-Toolbox/"):
        return "开源工具宝库"
    return "正史设定"


def ensure_bitable(m: dict, dry: bool = False) -> dict | None:
    """在飞书新版知识库中创建并配置 📊 必读星级与每日更新总表（幂等）。"""
    if m.get("bitable") and m["bitable"].get("base_token") and m["bitable"].get("table_id"):
        return m["bitable"]
    if not m.get("space_id"):
        sys.exit("请先运行 init")
    r = lark("wiki", "+node-create", "--space-id", m["space_id"], "--obj-type", "bitable",
             "--title", BITABLE_TITLE, "--as", "user", dry=dry)
    if not r:
        return None
    d = r.get("data", r)
    node = d.get("node", d)
    node_token = node.get("node_token") or "DRY_NODE"
    base_token = node.get("obj_token") or "DRY_BASE"

    r_tbl = lark("base", "+table-create", "--base-token", base_token, "--name", BITABLE_TABLE_NAME,
                 "--fields", json.dumps(BITABLE_FIELDS, ensure_ascii=False), "--as", "user", dry=dry)
    if not r_tbl:
        return None
    td = r_tbl.get("data", r_tbl)
    table_id = (
        td.get("table_id") or td.get("id")
        or (td.get("table") or {}).get("table_id")
        or (td.get("table") or {}).get("id")
        or BITABLE_TABLE_NAME
    )

    bt = {
        "title": BITABLE_TITLE,
        "node_token": node_token,
        "base_token": base_token,
        "table_id": table_id,
        "url": f"https://my.feishu.cn/wiki/{node_token}",
        "records": {},
    }
    m["bitable"] = bt
    if not dry:
        save_map(m)
    print(f"bitable created: {bt['url']} (base={base_token}, table={table_id})")
    return bt


def sync_bitable(m: dict, names: dict, dry: bool = False) -> tuple[int, int, int]:
    """将全库所有带星级 stars 的精品条目增量同步至飞书多维表格。"""
    bt = ensure_bitable(m, dry=dry)
    if not bt:
        print("[bitable 跳过] 初始化失败，请检查飞书 bitable 权限或重新授权。")
        return 0, 0, 0

    STAGE.mkdir(parents=True, exist_ok=True)
    to_create = []   # list[(rel, hash, fields_dict)]
    to_update = []   # list[(rel, record_id, hash, fields_dict)]
    skipped = 0

    for p, rel in candidates():
        if rel in ("README.md", "README.en.md") or rel.startswith("02-Manuscript/en/"):
            continue
        fm, body, _ = split_fm(read(p))
        stars = fm.get("stars")
        if not isinstance(stars, int) or stars not in STAR_LABELS:
            continue
        title = fm.get("title") or fm.get("name_zh") or next((l[2:].strip() for l in body.splitlines() if l.startswith("# ")), p.stem)
        if fm.get("id") and str(fm.get("id")).startswith(("ch-", "EXS", "CHR", "WLD", "FAC", "LOC", "TEC", "EVT")):
            title = f"{fm['id']} · {title}" if not str(title).startswith(str(fm["id"])) else title
        dt = str(fm.get("date") or fm.get("week") or "2026-12-23")
        summary = str(fm.get("summary") or "").strip()[:300]
        aff = fm.get("affects") or fm.get("entities") or ([fm["existence"]] if fm.get("existence") else [])
        aff_str = "、".join(str(x) for x in aff) if isinstance(aff, list) else str(aff)
        doc_info = m["docs"].get(rel) or {}
        doc_url = doc_info.get("url") or ""
        status = str(fm.get("status") or "canon")
        if status not in ("canon", "published", "inbox", "draft"):
            status = "canon"

        rec = {
            "标题": str(title),
            "更新日期": dt,
            "所属板块": [_bitable_board_of(rel)],
            "必读星级": [STAR_LABELS[stars]],
            "一句话亮点": summary,
            "关联设定": aff_str,
            "状态": [status],
        }
        if doc_url:
            rec["飞书文档链接"] = doc_url

        rh = hashlib.sha256(json.dumps(rec, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:16]
        old = bt["records"].get(rel)
        if old and old.get("hash") == rh:
            skipped += 1
            continue
        if old and old.get("record_id"):
            to_update.append((rel, old["record_id"], rh, rec))
        else:
            to_create.append((rel, rh, rec))

    created = updated = 0
    if to_create:
        for i in range(0, len(to_create), 200):
            chunk = to_create[i:i + 200]
            payload_path = STAGE / "_bitable_create.json"
            payload_path.write_text(json.dumps({"create_records": [x[2] for x in chunk]}, ensure_ascii=False, indent=1), encoding="utf-8")
            srel = "./" + payload_path.relative_to(ROOT).as_posix()
            r = lark("base", "+record-batch-create", "--base-token", bt["base_token"], "--table-id", bt["table_id"],
                     "--json", f"@{srel}", "--as", "user", dry=dry)
            if r:
                d = r.get("data", r)
                rids = d.get("record_id_list") or [x.get("record_id") for x in (d.get("records") or [])] or [f"DRY_{k}" for k in range(len(chunk))]
                for (rel, rh, _), rid in zip(chunk, rids):
                    bt["records"][rel] = {"record_id": rid, "hash": rh}
                    created += 1
                if not dry:
                    save_map(m)

    if to_update:
        for i in range(0, len(to_update), 200):
            chunk = to_update[i:i + 200]
            payload_path = STAGE / "_bitable_update.json"
            payload_path.write_text(json.dumps({"update_records": {x[1]: x[3] for x in chunk}}, ensure_ascii=False, indent=1), encoding="utf-8")
            srel = "./" + payload_path.relative_to(ROOT).as_posix()
            r = lark("base", "+record-batch-update", "--base-token", bt["base_token"], "--table-id", bt["table_id"],
                     "--json", f"@{srel}", "--as", "user", dry=dry)
            if r:
                for rel, rid, rh, _ in chunk:
                    bt["records"][rel] = {"record_id": rid, "hash": rh}
                    updated += 1
                if not dry:
                    save_map(m)

    print(f"bitable 同步完成：新增 {created}，更新 {updated}，未变 {skipped} -> {bt['url']}")
    return created, updated, skipped


def cmd_init(a):
    m = load_map()
    if m.get("space_id"):
        print(f"已初始化：space_id={m['space_id']}"); return
    r = lark("wiki", "+space-create", "--name", SPACE_NAME, "--description",
             "《族群》（暂定名）新版写作知识库：由 GitHub 主库 baklarlren-maker/ethnos-saga 自动单向同步。原旧版知识库保持不变。",
             "--as", "user", dry=a.dry_run)
    if not r:
        sys.exit(1)
    data = r.get("data", r)
    m["space_id"] = data.get("space_id") or "DRY"
    for key, title, _ in SECTIONS:
        n = lark("wiki", "+node-create", "--space-id", m["space_id"], "--title", title, "--as", "user", dry=a.dry_run)
        if n:
            d = n.get("data", n)
            m["sections"][key] = {"title": title, "node_token": d.get("node_token"), "obj_token": d.get("obj_token")}
            print(f"  + {title}")
    if not a.dry_run:
        save_map(m)
    print(f"init 完成：space_id={m['space_id']}，栏目 {len(m['sections'])} 个。")


def cmd_push(a):
    m = load_map()
    if not m.get("space_id"):
        sys.exit("请先运行 init")
    names = flat_names(load_names()[0])
    STAGE.mkdir(parents=True, exist_ok=True)
    created = updated = skipped = 0
    for p, rel in candidates(a.paths or None):
        title, md = render(p, rel, m, names)
        h = hashlib.sha256(md.split("\n\n---\n> 本页由")[0].encode("utf-8")).hexdigest()[:16]
        doc = m["docs"].get(rel)
        if doc and doc.get("hash") == h and not a.all:
            skipped += 1; continue
        stage = STAGE / (rel.replace("/", "__"))
        stage.write_text(md, encoding="utf-8")
        srel = "./" + stage.relative_to(ROOT).as_posix()
        if not doc:
            parent = m["sections"][section_of(rel)]["node_token"]
            r = lark("docs", "+create", "--doc-format", "markdown", "--title", title, "--content", f"@{srel}",
                     "--parent-token", parent, "--as", "user", dry=a.dry_run)
            if r:
                d = (r.get("data") or {}).get("document", {})
                m["docs"][rel] = {"doc": d.get("document_id"), "url": d.get("url"), "hash": h, "title": title}
                created += 1; print(f"  + {rel}")
        else:
            if not a.dry_run:
                pull_comments(m, rel)  # 覆盖前先把评论拉回本地
            r = lark("docs", "+update", "--doc", doc["doc"], "--command", "overwrite", "--doc-format", "markdown",
                     "--content", f"@{srel}", "--as", "user", dry=a.dry_run)
            if r:
                doc["hash"] = h; doc["title"] = title; updated += 1; print(f"  ~ {rel}")
        if not a.dry_run:
            save_map(m)
    print(f"push 完成：新建 {created}，更新 {updated}，未变 {skipped}")
    if not a.no_bitable:
        sync_bitable(m, names, dry=a.dry_run)


def cmd_bitable(a):
    m = load_map()
    names = flat_names(load_names()[0])
    sync_bitable(m, names, dry=a.dry_run)


def pull_comments(m, rel):
    doc = m["docs"].get(rel)
    if not doc or not doc.get("url"):
        return []
    r = lark("drive", "+list-comments", "--url", doc["url"], "--solved-status", "all", "--as", "user")
    items = ((r or {}).get("data") or {}).get("items", [])
    if items:
        store = ROOT / "_private" / "feishu_comments.json"
        allc = json.loads(store.read_text(encoding="utf-8")) if store.exists() else {}
        allc[rel] = items
        store.write_text(json.dumps(allc, ensure_ascii=False, indent=1), encoding="utf-8")
    return items


def cmd_comments(a):
    m = load_map()
    sync_log = ROOT / "_private" / "feishu_comments_synced.json"
    synced = set(json.loads(sync_log.read_text(encoding="utf-8"))) if sync_log.exists() else set()
    total = created = 0
    for rel in list(m["docs"]):
        items = pull_comments(m, rel)
        for it in items:
            cid = str(it.get("comment_id") or hashlib.sha1(json.dumps(it, sort_keys=True).encode()).hexdigest()[:12])
            replies = (it.get("reply_list") or {}).get("replies") or []
            text = " / ".join(json.dumps(r.get("content", ""), ensure_ascii=False)[:300] for r in replies)
            total += 1
            print(f"- {rel} [{cid}]: {text[:200]}")
            if a.to_github and cid not in synced:
                r = subprocess.run(["gh.cmd" if sys.platform == "win32" else "gh", "issue", "create", "-R", "baklarlren-maker/ethnos-saga",
                                    "--title", f"[飞书评论] {rel}", "--label", "feishu-feedback",
                                    "--body", f"来源文档：{m['docs'][rel].get('url')}\n本地文件：`{rel}`\n评论 ID：`{cid}`\n\n评论内容：\n\n{text}"], check=False)
                if r.returncode == 0:
                    synced.add(cid); created += 1
    if a.to_github:
        sync_log.parent.mkdir(parents=True, exist_ok=True)
        sync_log.write_text(json.dumps(sorted(synced), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"comments：共 {total} 条（新回流 GitHub Issue {created} 条）")


def cmd_status(a):
    m = load_map()
    bt = m.get("bitable") or {}
    print(json.dumps({
        "space_id": m.get("space_id"), "sections": len(m.get("sections", {})), "docs": len(m.get("docs", {})),
        "bitable_url": bt.get("url"), "bitable_records": len(bt.get("records") or {}), "lark_cli": LARK,
    }, ensure_ascii=False, indent=1))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("init", "push", "bitable", "comments", "status"):
        s = sub.add_parser(name)
        s.add_argument("--dry-run", action="store_true")
        if name == "push":
            s.add_argument("--all", action="store_true")
            s.add_argument("--no-bitable", action="store_true")
            s.add_argument("paths", nargs="*")
        if name == "comments":
            s.add_argument("--to-github", action="store_true")
    a = ap.parse_args()
    {"init": cmd_init, "push": cmd_push, "bitable": cmd_bitable, "comments": cmd_comments, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()
