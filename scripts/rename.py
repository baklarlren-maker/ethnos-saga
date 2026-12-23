# -*- coding: utf-8 -*-
"""改名：一处登记，全库替换。
用法：
  uv run --python 3.12 --with pyyaml python scripts/rename.py CHR-0001 --zh 新名 --en NewName          # 预览（dry-run）
  uv run --python 3.12 --with pyyaml python scripts/rename.py CHR-0001 --zh 新名 --en NewName --apply  # 执行
  uv run --python 3.12 --with pyyaml python scripts/rename.py WORK_NAME --zh 新书名 --en NewTitle --apply
选项：--no-plain  只替换 [[ID|别名]] 链接里的显示名，不替换正文纯文本出现（适合常用词名称）
"""
from __future__ import annotations
import argparse, datetime, re, subprocess, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT, iter_md, read, write_if_changed, load_names, save_names, is_en  # noqa


def find_entry(data, key):
    for cat, items in data.items():
        if isinstance(items, dict) and key in items and isinstance(items[key], dict):
            return cat, items[key]
    return None, None


def replace_text(text: str, key: str, old: str, new: str, plain: bool, is_work: bool, lang: str):
    count = 0
    if not old or old == new:
        return text, 0
    if is_work:
        pats = [(f"《{old}》", f"《{new}》")] if lang == "zh" else [(f"*{old}*", f"*{new}*"), (f"_{old}_", f"_{new}_")]
        for a, b in pats:
            count += text.count(a); text = text.replace(a, b)
        return text, count
    # 1) 链接显示名 [[ID|old]]
    pat = re.compile(r"\[\[" + re.escape(key) + r"(#[^\]|]*)?\|" + re.escape(old) + r"\]\]")
    text, c = pat.subn(lambda m: f"[[{key}{m.group(1) or ''}|{new}]]", text); count += c
    # 2) 纯文本（跳过 [[...]] 内部与 frontmatter 的 id 行）
    if plain:
        parts = re.split(r"(\[\[[^\]]*\]\])", text)
        for i in range(0, len(parts), 2):
            if lang == "en":
                rp = re.compile(r"(?<![A-Za-z])" + re.escape(old) + r"(?![A-Za-z])")
                parts[i], c = rp.subn(new, parts[i])
            else:
                c = parts[i].count(old); parts[i] = parts[i].replace(old, new)
            count += c
        text = "".join(parts)
    return text, count


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("key"); ap.add_argument("--zh"); ap.add_argument("--en")
    ap.add_argument("--apply", action="store_true"); ap.add_argument("--no-plain", action="store_true")
    a = ap.parse_args()
    data, header = load_names()
    cat, entry = find_entry(data, a.key)
    if entry is None:
        sys.exit(f"[ERR] {a.key} 不在 90-System/names.yml 中，请先登记。")
    is_work = cat == "work"
    old_zh, old_en = entry.get("zh", ""), entry.get("en", "")
    new_zh, new_en = a.zh or old_zh, a.en or old_en
    total, touched, plan = 0, 0, []
    for p in iter_md():
        if p.name in ("rename-log.md", "retcon-log.md"):
            continue
        text = read(p)
        lang = "en" if is_en(p) else "zh"
        t2, c1 = replace_text(text, a.key, old_zh, new_zh, not a.no_plain, is_work, "zh")
        c2 = 0
        if lang == "en" or p.name.startswith("README.en"):
            t2, c2 = replace_text(t2, a.key, old_en, new_en, not a.no_plain, is_work, "en")
        if c1 + c2:
            plan.append((p, t2, c1 + c2)); total += c1 + c2
    for p, _, c in plan:
        print(f"  {c:>4}  {p.relative_to(ROOT).as_posix()}")
    print(f"{'将' if not a.apply else '已'}替换 {total} 处 / {len(plan)} 个文件：{a.key}  {old_zh}/{old_en} → {new_zh}/{new_en}")
    if not a.apply:
        print("（预览模式，加 --apply 执行）"); return
    for p, t2, _ in plan:
        if write_if_changed(p, t2):
            touched += 1
    former = entry.setdefault("former", []) or []
    for o in (old_zh, old_en):
        if o and o not in former and o not in (new_zh, new_en):
            former.append(o)
    entry["former"], entry["zh"], entry["en"] = former, new_zh, new_en
    save_names(data, header)
    log = ROOT / "90-System" / "rename-log.md"
    with log.open("a", encoding="utf-8", newline="\n") as f:
        f.write(f"| {datetime.datetime.now():%Y-%m-%d %H:%M} | {a.key} | {old_zh} / {old_en} | {new_zh} / {new_en} | {touched} |\n")
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py")], check=False)


if __name__ == "__main__":
    main()
