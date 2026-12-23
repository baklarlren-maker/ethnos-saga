# -*- coding: utf-8 -*-
"""文风体检：防模板化退化（重复数字意象、链式等号句、AI 腔套话、句式重复）。
用法：uv run --python 3.12 --with pyyaml python scripts/lint_style.py [文件...]   # 默认检查全部中文章节
输出：控制台报告；超阈值的项标 ⚠。不阻断 CI（--strict 时阻断）。
"""
from __future__ import annotations
import re, sys, pathlib
from collections import Counter
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT, split_fm, read  # noqa

CLICHES = ["值得注意的是", "总而言之", "综上所述", "不禁", "仿佛在诉说", "命运的齿轮", "空气仿佛凝固", "嘴角勾起",
           "一丝不易察觉", "眼中闪过一丝", "心中五味杂陈", "宛如", "这一刻，", "毫无疑问"]
LIMITS = {"chain_eq": 2, "not_but": 3, "cliche": 3, "num_motif_book": 3}


def analyse(text: str):
    r = {}
    r["chain_eq"] = len(re.findall(r"[^=\n]{1,30}=[^=\n]{1,30}=[^=\n]{1,30}", text))
    r["not_but"] = len(re.findall(r"不是[^。！？\n]{1,30}(?:而是|，是)", text))
    r["cliche"] = {c: text.count(c) for c in CLICHES if text.count(c)}
    r["nums"] = Counter(re.findall(r"\d+(?:\.\d+)?", text))
    sents = [s.strip() for s in re.split(r"[。！？\n]", text) if len(s.strip()) >= 6]
    r["openers"] = Counter(s[:4] for s in sents).most_common(3)
    return r


def main():
    strict = "--strict" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    files = [pathlib.Path(a) for a in args] or sorted((ROOT / "02-Manuscript" / "zh").rglob("ch-*.md"))
    book_nums, bad = Counter(), 0
    for p in files:
        _, body, _ = split_fm(read(p))
        r = analyse(body)
        book_nums.update({k: 1 for k in r["nums"] if len(k.replace(".", "")) >= 3})
        flags = []
        if r["chain_eq"] > LIMITS["chain_eq"]:
            flags.append(f"⚠ 链式等号句 {r['chain_eq']}（≤{LIMITS['chain_eq']}）")
        if r["not_but"] > LIMITS["not_but"]:
            flags.append(f"⚠ “不是…而是”句式 {r['not_but']}（≤{LIMITS['not_but']}）")
        cl = sum(r["cliche"].values())
        if cl > LIMITS["cliche"]:
            flags.append(f"⚠ 套话 {cl}：{r['cliche']}")
        top = [f"{k}×{v}" for k, v in r["openers"] if v >= 4]
        if top:
            flags.append(f"⚠ 句首重复：{top}")
        bad += bool(flags)
        print(f"[{p.name}] " + ("；".join(flags) if flags else "✓ 通过"))
    motif = {k: v for k, v in book_nums.items() if v > LIMITS["num_motif_book"]}
    if motif:
        bad += 1
        print(f"⚠ 全书重复数字意象（出现于 >{LIMITS['num_motif_book']} 章）：{motif}")
    print(f"lint_style: {len(files)} file(s), {bad} flagged")
    sys.exit(1 if (strict and bad) else 0)


if __name__ == "__main__":
    main()
