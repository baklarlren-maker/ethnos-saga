# -*- coding: utf-8 -*-
"""一致性校验（CI 与本地共用）。错误 → 退出码 1；警告不阻断。
用法：uv run --python 3.12 --with pyyaml python scripts/check.py
"""
from __future__ import annotations
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT, iter_md, split_fm, read, load_names, flat_names, LINK_RE, ID_RE, cjk_count, strip_code, TEMPLATE_DIR  # noqa

errors, warns = [], []


def main():
    data, _ = load_names()
    names = flat_names(data)
    files = list(iter_md())
    stems = {p.stem for p in files} | {p.name for p in files}
    ids = {}
    for p in files:
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith(TEMPLATE_DIR):
            continue
        fm, body, raw = split_fm(read(p))
        body = strip_code(body)
        if raw is not None and not fm and raw.strip():
            errors.append(f"{rel}: frontmatter YAML 解析失败")
        eid = fm.get("id")
        if rel.startswith("01-Canon") and isinstance(eid, str) and ID_RE.match(eid):
            if eid in ids:
                errors.append(f"{rel}: ID 重复 {eid}（另见 {ids[eid]}）")
            ids[eid] = rel
            if p.stem != eid:
                errors.append(f"{rel}: 文件名应与 ID 一致（{eid}.md）")
            if eid not in names:
                warns.append(f"{rel}: {eid} 未在 names.yml 登记显示名")
        for m in LINK_RE.finditer(body):
            t = m.group(1).strip()
            if ID_RE.match(t):
                if t not in names and not any(x.endswith(f"/{t}.md") for x in ids.values()):
                    errors.append(f"{rel}: 链接到不存在的实体 [[{t}]]")
            elif t not in stems and not (ROOT / t).exists() and not (ROOT / f"{t}.md").exists():
                warns.append(f"{rel}: 可能的断链 [[{t}]]")
    # 中英章节对齐与字数
    zh = {p.relative_to(ROOT / "02-Manuscript" / "zh").as_posix(): p for p in (ROOT / "02-Manuscript" / "zh").rglob("ch-*.md")}
    en = {p.relative_to(ROOT / "02-Manuscript" / "en").as_posix(): p for p in (ROOT / "02-Manuscript" / "en").rglob("ch-*.md")}
    for k, p in zh.items():
        fm, body, _ = split_fm(read(p))
        st = fm.get("status", "draft")
        if st in ("final", "published"):
            if k not in en:
                errors.append(f"02-Manuscript/zh/{k}: 状态 {st}，但缺少英文版 en/{k}")
            n = cjk_count(body)
            if not 4000 <= n <= 6000:
                warns.append(f"02-Manuscript/zh/{k}: 中文字数 {n}（目标 4000–6000）")
            for e in fm.get("entities") or []:
                if e not in names:
                    errors.append(f"02-Manuscript/zh/{k}: entities 中 {e} 未登记")
    for k in en:
        if k not in zh:
            warns.append(f"02-Manuscript/en/{k}: 无对应中文章节")
    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"check: {len(errors)} error(s), {len(warns)} warning(s), {len(files)} files")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
