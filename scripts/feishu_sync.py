# -*- coding: utf-8 -*-
"""飞书新知识库同步（单向发布 + 评论回流），基于飞书官方 CLI `lark-cli`（larksuite/cli）。
前置：lark-cli 已安装并完成 `lark-cli config init --new` 与 `lark-cli auth login --recommend`（凭据存系统钥匙串，不落盘）。

用法：
  uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py init                 # 新建知识空间 + 栏目节点（只需一次）
  uv run --python 3.12 --with pyyaml python scripts/feishu_sync.py push [--all] [--dry-run] [paths...]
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
# Windows 下直接调用 exe，避免 .cmd 包装对 & 等字符的转义问题
LARK = str(_WIN_EXE) if _WIN_EXE.exists() else (shutil.which("lark-cli") or "lark-cli")
SPACE_NAME = "《族群》共创知识库 · 新版（自动同步）"
SECTIONS = [  # (key, 标题, 本地路径前缀列表)
    ("home", "🏠 首页门户", ["README.md", "README.en.md"]),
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
SKIP_NAMES = {"README.md"}  # 各子目录 README 不单独同步（根 README 除外）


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
        if rel.startswith(("_private", "06-Publish", ".", "node_modules", "site/", "90-System/templates")):
            continue
        if p.name in SKIP_NAMES and "/" in rel:
            continue
        if section_of(rel):
            yield p, rel


def render(p: pathlib.Path, rel: str, m: dict, names: dict) -> tuple[str, str]:
    """Obsidian Markdown → 飞书可导入 Markdown：去 frontmatter、wikilink 转文字/飞书链接、去自动标记。"""
    fm, body, _ = split_fm(read(p))
    en = "/en/" in rel or rel.endswith(".en.md")

    def link(mt):
        target, alias = mt.group(1).strip(), mt.group(2)
        n = names.get(target)
        text = alias or (n and (n.get("en") if en else n.get("zh"))) or target
        doc = next((d for r, d in m["docs"].items() if pathlib.Path(r).stem == target), None)
        return f"[{text}]({doc['url']})" if doc and doc.get("url") else text

    body = LINK_RE.sub(link, body)
    body = re.sub(r"<!-- AUTO:[A-Z]+ (START|END) -->\n?", "", body)
    title = fm.get("title") or fm.get("name_zh") or next((l[2:].strip() for l in body.splitlines() if l.startswith("# ")), p.stem)
    if fm.get("id") and str(fm.get("id")).startswith(("ch-", "EXS", "CHR", "WLD", "FAC", "LOC", "TEC", "EVT")):
        title = f"{fm['id']} · {title}" if not str(title).startswith(str(fm["id"])) else title
    footer = f"\n\n---\n> 本页由 GitHub 主库自动同步：`{rel}` · {datetime.datetime.now():%Y-%m-%d %H:%M}。请勿在飞书直接修改，意见请用评论（会回流到 GitHub Issue）。\n"
    return str(title), body.strip() + footer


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
                doc["hash"] = h; updated += 1; print(f"  ~ {rel}")
        if not a.dry_run:
            save_map(m)
    print(f"push 完成：新建 {created}，更新 {updated}，未变 {skipped}")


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
    print(json.dumps({"space_id": m.get("space_id"), "sections": len(m.get("sections", {})), "docs": len(m.get("docs", {})),
                      "lark_cli": LARK}, ensure_ascii=False, indent=1))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("init", "push", "comments", "status"):
        s = sub.add_parser(name)
        s.add_argument("--dry-run", action="store_true")
        if name == "push":
            s.add_argument("--all", action="store_true"); s.add_argument("paths", nargs="*")
        if name == "comments":
            s.add_argument("--to-github", action="store_true")
    a = ap.parse_args()
    {"init": cmd_init, "push": cmd_push, "comments": cmd_comments, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()
