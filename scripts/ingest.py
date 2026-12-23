# -*- coding: utf-8 -*-
"""灵感投喂入库（自动落盘 08-Raw 原始快照 + 生成星级灵感卡）与周一灵感汇总引擎。
用法：
  # 投喂一条外部链接/资讯生成灵感卡
  uv run --python 3.12 --with pyyaml python scripts/ingest.py --title "脑机接口新突破" --url "https://..." --domains "脑机接口,AI" --stars 4 --summary "..." --hooks "钩子1|钩子2|钩子3" --affects "EXS-02,EXS-03"
  # 每周一汇总全部 inbox 灵感卡 → 03-Outline/weekly/YYYY-Www.md
  uv run --python 3.12 --with pyyaml python scripts/ingest.py --weekly-digest
"""
from __future__ import annotations
import argparse, datetime, json, pathlib, re, sys, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT, split_fm, read, write_if_changed  # noqa


def slugify(s: str) -> str:
    s = re.sub(r"[^\w\u4e00-\u9fff-]+", "-", s.strip()).strip("-")
    return s[:48] or "note"


def probe_url(url: str) -> tuple[bool, str]:
    if not url or not url.startswith(("http://", "https://")):
        return False, ""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 EthnosIngest/1.0"})
        with urllib.request.urlopen(req, timeout=8) as resp:
            ok = 200 <= resp.status < 400
            raw = resp.read(65536).decode("utf-8", errors="ignore")
            m = re.search(r"<title[^>]*>(.*?)</title>", raw, re.I | re.S)
            title = re.sub(r"\s+", " ", m.group(1)).strip() if m else ""
            return ok, title
    except Exception:
        return False, ""


def cmd_ingest(a):
    today = datetime.date.today().isoformat()
    ym = today[:7]
    verified, fetched_title = (False, "") if a.no_fetch else probe_url(a.url or "")
    title = a.title or fetched_title or "未命名灵感"
    slug = slugify(title)
    domains = [x.strip() for x in (a.domains or "").split(",") if x.strip()]
    affects = [x.strip() for x in (a.affects or "").split(",") if x.strip()]
    hooks = [x.strip() for x in (a.hooks or "").split("|") if x.strip()] or ["（待延展钩子 1）", "（待延展钩子 2）", "（待延展钩子 3）"]
    hooks_md = "\n".join(f"{i}. {h}" for i, h in enumerate(hooks, 1))
    aff_md = "、".join(f"[[{x}]]" for x in affects) if affects else "（待关联实体 ID）"
    stars = max(3, min(5, int(a.stars)))
    summary = (a.summary or "（待补充一句话概括）").replace('"', "'")

    # L1 原生态只读快照落盘至 08-Raw/web-snapshots/YYYY-MM/
    raw_rel = f"08-Raw/web-snapshots/{ym}/{today}-{slug}.json"
    raw_payload = {
        "captured_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "source_type": "web_ingest",
        "title": title,
        "fetched_title": fetched_title,
        "source_url": a.url or "",
        "source_verified": verified,
        "domains": domains,
        "summary": a.summary or "",
    }
    write_if_changed(ROOT / raw_rel, json.dumps(raw_payload, ensure_ascii=False, indent=2) + "\n")

    md = f"""---
type: inspiration
title: "灵感卡 · {title.replace('"', "'")}"
date: "{today}"
stars: {stars}
summary: "{summary}"
domains: [{", ".join(domains)}]
source_title: "{(fetched_title or title).replace('"', "'")}"
source_url: "{a.url or ''}"
source_raw: "{raw_rel}"
source_verified: {"true" if verified else "false"}
affects: [{", ".join(affects)}]
status: inbox
---
# 灵感卡 · {title}

> 💡 **30 秒核心结论卡片**
> - **推荐星级**：{"⭐" * stars}
> - **一句话亮点**：{a.summary or "（待补充一句话概括）"}
> - **影响设定**：{aff_md}

## 发生了什么（事实，附来源）
- 来源：{a.url or "（手工笔记/无外链）"}（自动可达性核验：{"✅ 通过" if verified else "⚠️ 未自动核验，请人工确认"}）
- 原始快照：`{raw_rel}`
- 要点：{a.summary or "（待补充）"}

## 原理讲解（用自己的话）
{a.principle or "（待补充核心科学/技术原理）"}

## 故事钩子 ×{len(hooks)}
{hooks_md}

## 可能影响的设定
{aff_md}

## 原创性提醒
对照 `90-System/trope-blacklist.md` 检查：避免落入已有科幻定型桥段，保留本作独有代价机制。
"""
    out = ROOT / "00-Inbox" / f"{today}-{slug}.md"
    write_if_changed(out, md)
    print(f"ingest ok -> {out.relative_to(ROOT).as_posix()} (raw={raw_rel}, stars={stars}, verified={verified})")


def cmd_digest():
    inbox = ROOT / "00-Inbox"
    cards = []
    if inbox.exists():
        for p in sorted(inbox.glob("*.md")):
            if p.name in ("README.md", "PROMPTS.md"):
                continue
            fm, body, _ = split_fm(read(p))
            if fm.get("status", "inbox") != "inbox":
                continue
            m = re.search(r"## 故事钩子[^\n]*\n(.*?)(?:\n## |\Z)", body, re.S)
            hooks = m.group(1).strip() if m else "（无钩子）"
            cards.append((p, fm, hooks))
    today = datetime.date.today().isoformat()
    iso = datetime.date.today().isocalendar()
    week_id = f"{iso.year}-W{iso.week:02d}"
    lines = [
        "---", "type: weekly-digest", f'title: "本周灵感汇总与候选钩子 · {week_id}"',
        f'date: "{today}"', f'week: "{week_id}"', "stars: 4",
        f'summary: "汇总 {week_id} 共 {len(cards)} 张前沿灵感卡与候选剧情钩子，用于周一选题评审。"',
        f"count: {len(cards)}", "---",
        f"# 本周灵感汇总与候选钩子 · {week_id}", "",
        f"> 生成时间：{datetime.datetime.now():%Y-%m-%d %H:%M} · 来源于 `00-Inbox/`（共 {len(cards)} 张待处理灵感卡）", "",
    ]
    if not cards:
        lines.append("本周暂无待处理的灵感卡。随时投喂链接、论文或视频即可入库。")
    for p, fm, hooks in cards:
        doms = " / ".join(fm.get("domains") or ["未分类"])
        st = "⭐" * int(fm.get("stars") or 4)
        lines += [
            f"## [[{p.stem}]]（{st} · {doms}）",
            f"- 来源：{fm.get('source_url') or '无'}（核验：{fm.get('source_verified')} · Raw：`{fm.get('source_raw') or '未登记'}`）",
            f"- 影响实体：{', '.join(fm.get('affects') or ['暂无'])}",
            "", hooks, "",
        ]
    out = ROOT / "03-Outline" / "weekly" / f"{week_id}.md"
    write_if_changed(out, "\n".join(lines) + "\n")
    print(f"digest ok -> {out.relative_to(ROOT).as_posix()} (cards={len(cards)})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weekly-digest", action="store_true")
    ap.add_argument("--title", default="")
    ap.add_argument("--url", default="")
    ap.add_argument("--domains", default="")
    ap.add_argument("--stars", type=int, default=4, choices=[3, 4, 5])
    ap.add_argument("--summary", default="")
    ap.add_argument("--principle", default="")
    ap.add_argument("--hooks", default="")
    ap.add_argument("--affects", default="")
    ap.add_argument("--no-fetch", action="store_true")
    a = ap.parse_args()
    if a.weekly_digest:
        cmd_digest()
    else:
        cmd_ingest(a)


if __name__ == "__main__":
    main()
