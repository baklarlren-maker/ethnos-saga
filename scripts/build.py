# -*- coding: utf-8 -*-
"""构建：名称同步 → 反向链接 → 关系网 → 设定总览页 → 正文目录 → 首页 Top 10 最新更新索引。
用法：uv run --python 3.12 --with pyyaml python scripts/build.py
"""
from __future__ import annotations
import datetime, json, re, sys, pathlib
from collections import defaultdict
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT, iter_md, split_fm, dump_fm, read, write_if_changed, load_names, flat_names, LINK_RE, ID_RE, cjk_count, strip_code, TEMPLATE_DIR  # noqa

TYPE_ZH = {"existence": "存在类别", "world": "世界", "character": "人物", "faction": "势力", "place": "地点",
           "tech": "科技", "event": "事件", "glossary": "术语"}
BL_START, BL_END = "<!-- AUTO:BACKLINKS START -->", "<!-- AUTO:BACKLINKS END -->"
LU_START, LU_END = "<!-- AUTO:LATEST_UPDATES START -->", "<!-- AUTO:LATEST_UPDATES END -->"


def collect():
    entities, chapters, docs = {}, [], {}
    for p in iter_md():
        if p.relative_to(ROOT).as_posix().startswith(TEMPLATE_DIR):
            continue
        fm, body, _ = split_fm(read(p))
        docs[p] = (fm, strip_code(body))
        eid = fm.get("id")
        if isinstance(eid, str) and ID_RE.match(eid) and str(p.relative_to(ROOT)).startswith("01-Canon"):
            entities[eid] = {"path": p, "fm": fm}
        if str(p.relative_to(ROOT)).startswith("02-Manuscript") and isinstance(eid, str) and eid.startswith("ch-"):
            chapters.append({"path": p, "fm": fm, "body": body})
    return entities, chapters, docs


def sync_names(entities, names):
    changed = 0
    for eid, e in entities.items():
        n = names.get(eid)
        if not n:
            continue
        p = e["path"]
        fm, body, _ = split_fm(read(p))
        fm["name_zh"], fm["name_en"] = n.get("zh", ""), n.get("en", "")
        fm["aliases"] = [x for x in [n.get("zh"), n.get("en"), *(n.get("former") or [])] if x]
        body = re.sub(r"^# .*$", f"# {n.get('zh','')}", body, count=1, flags=re.M)
        if write_if_changed(p, dump_fm(fm, body)):
            changed += 1
        e["fm"] = fm
    return changed


def backlinks(entities, docs):
    refs = defaultdict(set)
    for p, (fm, body) in docs.items():
        src = p.relative_to(ROOT).as_posix()
        if p.name.startswith("_"):  # 自动生成页（总览/目录）不计入反链
            continue
        for key in ("existence", "faction", "world"):
            t = fm.get(key)
            if isinstance(t, str) and t in entities and entities[t]["path"] != p:
                refs[t].add(src)
        for t in fm.get("pov") or []:
            if t in entities:
                refs[t].add(src)
        for m in LINK_RE.finditer(body):
            t = m.group(1).strip()
            if t in entities and entities[t]["path"] != p:
                refs[t].add(src)
        for t in fm.get("entities") or []:
            if t in entities:
                refs[t].add(src)
        for t in fm.get("affects") or []:
            if t in entities:
                refs[t].add(src)
        for r in fm.get("relations") or []:
            if isinstance(r, dict) and r.get("to") in entities and entities[r["to"]]["path"] != p:
                refs[r["to"]].add(src)
    changed = 0
    for eid, e in entities.items():
        p = e["path"]
        text = read(p)
        if BL_START not in text:
            text = text.rstrip() + f"\n\n{BL_START}\n{BL_END}\n"
        items = sorted(refs.get(eid, []))
        chap = [x for x in items if x.startswith("02-Manuscript/zh")]
        other = [x for x in items if x not in chap and not x.startswith("02-Manuscript/en")]
        lines = [BL_START, "## 反向链接（自动生成，请勿手改）", ""]
        lines.append(f"**出场章节（{len(chap)}）**：" + ("、".join(f"[[{pathlib.Path(x).stem}]]" for x in chap) if chap else "暂无"))
        lines.append("")
        lines.append(f"**被引用（{len(other)}）**：" + ("、".join(f"[[{pathlib.Path(x).stem}]]" for x in other) if other else "暂无"))
        lines.append(BL_END)
        new = re.sub(re.escape(BL_START) + r".*?" + re.escape(BL_END), "\n".join(lines), text, flags=re.S)
        if write_if_changed(p, new):
            changed += 1
        e["refs"] = items
    return changed


def relations_json(entities, chapters):
    nodes = [{"id": k, "name_zh": v["fm"].get("name_zh", ""), "name_en": v["fm"].get("name_en", ""),
              "type": v["fm"].get("type", ""), "status": v["fm"].get("status", ""),
              "stars": v["fm"].get("stars", 4),
              "path": v["path"].relative_to(ROOT).as_posix(), "refs": len(v.get("refs", []))} for k, v in sorted(entities.items())]
    edges = []
    for k, v in sorted(entities.items()):
        for r in v["fm"].get("relations") or []:
            if isinstance(r, dict) and r.get("to"):
                edges.append({"from": k, "to": r["to"], "type": r.get("type", ""), "note": r.get("note", "")})
        for key in ("existence", "faction"):
            t = v["fm"].get(key)
            if isinstance(t, str) and t in entities:
                edges.append({"from": k, "to": t, "type": {"existence": "属于", "faction": "隶属"}[key], "note": ""})
    data = {"generated_at": datetime.datetime.now().isoformat(timespec="seconds"), "nodes": nodes, "edges": edges,
            "chapters": [{"id": c["fm"].get("id"), "title": c["fm"].get("title"), "status": c["fm"].get("status"),
                          "path": c["path"].relative_to(ROOT).as_posix(), "entities": c["fm"].get("entities") or []}
                         for c in chapters]}
    write_if_changed(ROOT / "01-Canon" / "_relations.json", json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    return data


def mermaid(data, limit=80):
    def nid(x):
        return x.replace("-", "_")
    names = {n["id"]: (n["name_zh"] or n["id"]).replace('"', "'") for n in data["nodes"]}
    lines = ["```mermaid", "graph LR"]
    for n in data["nodes"][:limit]:
        lines.append(f'  {nid(n["id"])}["{names[n["id"]]}"]')
    for e in data["edges"][:limit * 2]:
        if e["from"] in names and e["to"] in names:
            lab = (e["type"] or "").replace('"', "'")
            lines.append(f'  {nid(e["from"])} -->|"{lab}"| {nid(e["to"])}' if lab else f'  {nid(e["from"])} --> {nid(e["to"])}')
    lines.append("```")
    return "\n".join(lines)


def dashboard(data, work, chapters):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    wn = work.get("WORK_NAME", {})
    by_type = defaultdict(list)
    for n in data["nodes"]:
        by_type[n["type"]].append(n)
    out = [
        "---", "type: dashboard", "auto_generated: true", "---",
        f"# 《{wn.get('zh','')}》设定总览 · Story Bible Dashboard", "",
        f"> 自动生成于 {now}（`scripts/build.py`），**请勿手改**。改名请用 `scripts/rename.py`，设定请改各实体文件。",
        f"> 作品名：**{wn.get('zh','')}** / *{wn.get('en','')}*（{wn.get('status','')}）", "",
        "## 统计", "", "| 类型 | 数量 |", "|---|---|",
    ]
    for t, items in sorted(by_type.items()):
        out.append(f"| {TYPE_ZH.get(t, t)} | {len(items)} |")
    out += [f"| 章节（中文） | {sum(1 for c in chapters if '/zh/' in c['path'].as_posix())} |", ""]
    for t, items in sorted(by_type.items()):
        out += [f"## {TYPE_ZH.get(t, t)}", "", "| ID | 星级 | 中文名 | English | 状态 | 被引用 |", "|---|:---:|---|---|---|---|"]
        for n in items:
            st = "⭐" * int(n.get("stars") or 4)
            out.append(f"| [[{n['id']}]] | {st} | {n['name_zh']} | {n['name_en']} | {n['status']} | {n['refs']} |")
        out.append("")
    out += ["## 关系网", "", mermaid(data), "", "## 章节", "", "| 章节 | 标题 | 状态 | 出场实体 |", "|---|---|---|---|"]
    for c in sorted(data["chapters"], key=lambda x: x["path"]):
        if "/zh/" in c["path"]:
            ents = "、".join(f"[[{e}]]" for e in c["entities"])
            out.append(f"| [[{pathlib.Path(c['path']).stem}]] | {c['title'] or ''} | {c['status'] or ''} | {ents} |")
    out.append("")
    write_if_changed(ROOT / "01-Canon" / "_dashboard.md", "\n".join(out) + "\n")


def toc(chapters):
    for lang, title in (("zh", "目录"), ("en", "Table of Contents")):
        rows = sorted([c for c in chapters if f"/{lang}/" in c["path"].as_posix()], key=lambda c: c["path"].as_posix())
        lines = [f"# {title}", "", "> 自动生成 / auto-generated", ""]
        for c in rows:
            fm = c["fm"]
            words = cjk_count(c["body"]) if lang == "zh" else len(re.findall(r"[A-Za-z']+", c["body"]))
            unit = "字" if lang == "zh" else "words"
            lines.append(f"- [[{c['path'].stem}]] {fm.get('title') or ''}（{fm.get('status') or 'draft'} · {words} {unit}）")
        if not rows:
            lines.append("（暂无章节 / no chapters yet）")
        write_if_changed(ROOT / "02-Manuscript" / lang / "_toc.md", "\n".join(lines) + "\n")


def _extract_title(fm: dict, body: str, fallback: str) -> str:
    if fm.get("title"):
        return str(fm["title"]).strip()
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def _latest_items() -> list[dict]:
    """收集用于首页最新更新速览的精选条目（倒序 Top 10）。"""
    sources = [
        ("02-Manuscript/zh", "📖 连载正文", "Chapter", 10),
        ("04-Insight/daily-wonder", "✨ 每日震撼", "Daily Wonder", 9),
        ("04-Insight/frontier-weekly", "🔭 每周认知边界", "Weekly Frontier", 8),
        ("00-Inbox", "💡 前沿灵感卡", "Inspiration", 7),
        ("03-Outline", "🗺️ 主线与卷纲", "Outline", 6),
        ("90-System", "🧭 路线图与治理", "Governance", 5),
    ]
    skip_names = {"README.md", "PROMPTS.md", "_toc.md", "_learning-log.md"}
    allowed_system = {"READING-ROADMAP.md", "CONTENT-GOVERNANCE-SOP.md"}
    items = []
    for folder, cat_zh, cat_en, priority in sources:
        d = ROOT / folder
        if not d.exists():
            continue
        for p in sorted(d.rglob("*.md")):
            if p.name in skip_names or p.name.startswith("_"):
                continue
            rel = p.relative_to(ROOT).as_posix()
            if folder == "90-System" and p.name not in allowed_system:
                continue
            fm, body, _ = split_fm(read(p))
            if not fm:
                continue
            dt = str(fm.get("date") or fm.get("week") or "")
            if not dt:
                m = re.match(r"(\d{4}-\d{2}-\d{2}|\d{4}-W\d{2})", p.stem)
                dt = m.group(1) if m else "2026-12-23"
            stars = int(fm.get("stars") or 4)
            title = _extract_title(fm, body, p.stem).replace("|", "｜")
            summary = str(fm.get("summary") or "").strip().replace("|", "｜").replace("\n", " ")
            if not summary:
                summary = "点击查看详情与原始信源溯源"
            items.append({
                "date": dt, "stars": stars, "priority": priority,
                "cat_zh": cat_zh, "cat_en": cat_en,
                "title": title, "summary": summary[:96], "rel": rel,
            })
    tb = ROOT / "91-Toolbox" / "README.md"
    if tb.exists():
        fm, body, _ = split_fm(read(tb))
        if fm.get("stars"):
            items.append({
                "date": str(fm.get("date") or "2026-12-23"),
                "stars": int(fm.get("stars") or 5),
                "priority": 4,
                "cat_zh": "🧰 开源工具宝库",
                "cat_en": "Toolbox",
                "title": _extract_title(fm, body, "GitHub 宝库").replace("|", "｜"),
                "summary": str(fm.get("summary") or "").replace("|", "｜")[:96],
                "rel": "91-Toolbox/README.md",
            })
    items.sort(key=lambda x: (x["date"], x["stars"], x["priority"], x["rel"]), reverse=True)
    return items[:10]


def update_readme_latest() -> int:
    items = _latest_items()
    updated = 0
    for fname, is_english in (("README.md", False), ("README.en.md", True)):
        p = ROOT / fname
        if not p.exists():
            continue
        text = read(p)
        if LU_START not in text or LU_END not in text:
            continue
        if is_english:
            lines = [LU_START, "| Date | Category | Rating | Title | 30-Second Highlight |", "|---|---|:---:|---|---|"]
            for it in items:
                lines.append(f"| `{it['date']}` | {it['cat_en']} | {'⭐' * it['stars']} | [{it['title']}]({it['rel']}) | {it['summary']} |")
        else:
            lines = [LU_START, "| 日期 | 栏目 | 必读星级 | 标题（点击直读） | 30 秒一句话亮点 |", "|---|---|:---:|---|---|"]
            for it in items:
                lines.append(f"| `{it['date']}` | {it['cat_zh']} | {'⭐' * it['stars']} | [{it['title']}]({it['rel']}) | {it['summary']} |")
        lines.append(LU_END)
        new = re.sub(re.escape(LU_START) + r".*?" + re.escape(LU_END), "\n".join(lines), text, flags=re.S)
        if write_if_changed(p, new):
            updated += 1
    return updated


def main():
    data_names, _ = load_names()
    names = flat_names(data_names)
    entities, chapters, docs = collect()
    n1 = sync_names(entities, names)
    entities, chapters, docs = collect()
    n2 = backlinks(entities, docs)
    data = relations_json(entities, chapters)
    dashboard(data, data_names.get("work", {}), chapters)
    toc(chapters)
    n3 = update_readme_latest()
    print(f"build ok · entities={len(entities)} chapters={len(chapters)} names_synced={n1} backlinks_updated={n2} edges={len(data['edges'])} readmes_updated={n3}")


if __name__ == "__main__":
    main()
