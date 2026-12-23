# -*- coding: utf-8 -*-
"""一致性校验与 6 项内容治理写时门禁（CI 与本地共用）。错误 → 退出码 1；警告不阻断。
用法：uv run --python 3.12 --with pyyaml python scripts/check.py
"""
from __future__ import annotations
import re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import ROOT, iter_md, split_fm, read, load_names, flat_names, LINK_RE, ID_RE, cjk_count, strip_code, TEMPLATE_DIR  # noqa

FICTIONAL_BADGE_RE = re.compile(r"img\.shields\.io[^\s)\"']*logo=(?:php|ruby|cplusplus|rust|openjdk|java|swift|kotlin)\b", re.I)
PROFILE_WIDGET_RE = re.compile(r"(visitor-badge|flagcounter\.com|github-profile-trophy|readme-typing-svg|streak-stats)", re.I)
MD_SHIELD_RE = re.compile(r"!\[([^\]]*)\]\((https://img\.shields\.io/[^)]+)\)")
HTML_SHIELD_RE = re.compile(r"<img\b([^>]*img\.shields\.io[^>]*)>", re.I)
SECRET_LEAK_RE = re.compile(
    r"(cli_[a-f0-9]{16,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{24,}|qingqing-ip-private|C:\\Users\\)",
    re.I,
)
CURATED_SKIP = {"README.md", "PROMPTS.md", "_learning-log.md"}


def run_checks() -> tuple[list[str], list[str], int]:
    errors, warns = [], []
    data, _ = load_names()
    names = flat_names(data)
    files = list(iter_md())
    stems = {p.stem for p in files} | {p.name for p in files}
    ids = {}

    for p in files:
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith(TEMPLATE_DIR):
            continue
        raw_text = read(p)
        fm, body, raw = split_fm(raw_text)
        body_clean = strip_code(body)
        if raw is not None and not fm and raw.strip():
            errors.append(f"{rel}: frontmatter YAML 解析失败")

        # 门禁 6：防凭据、私有仓名与本机私人路径泄漏
        if not rel.startswith("90-System/showcase-kit/"):
            m_sec = SECRET_LEAK_RE.search(raw_text)
            if m_sec:
                errors.append(f"{rel}: 检测到敏感凭据/私有路径/私有仓名泄漏 ({m_sec.group(1)[:24]})")

        # 实体 ID 与命名一致校验
        eid = fm.get("id")
        if rel.startswith("01-Canon") and isinstance(eid, str) and ID_RE.match(eid):
            if eid in ids:
                errors.append(f"{rel}: ID 重复 {eid}（另见 {ids[eid]}）")
            ids[eid] = rel
            if p.stem != eid:
                errors.append(f"{rel}: 文件名应与 ID 一致（{eid}.md）")
            if eid not in names:
                warns.append(f"{rel}: {eid} 未在 names.yml 登记显示名")

        # 门禁 1 & 2：提炼层星级、Raw 溯源与防万字原始原稿直塞
        is_curated = (
            (rel.startswith("04-Insight/daily-wonder/") or rel.startswith("04-Insight/frontier-weekly/") or rel.startswith("00-Inbox/"))
            and p.name not in CURATED_SKIP
        )
        if is_curated:
            stars = fm.get("stars")
            if not isinstance(stars, int) or stars not in (3, 4, 5):
                errors.append(f"{rel}: 提炼层文档缺少合法必读星级 stars (需为 3/4/5)")
            has_src = bool(fm.get("source_raw") or fm.get("source_url") or fm.get("sources"))
            if not has_src:
                errors.append(f"{rel}: 提炼层文档缺少溯源字段 (source_raw / source_url / sources)")
            src_raw = fm.get("source_raw")
            if src_raw and not (ROOT / str(src_raw)).exists():
                errors.append(f"{rel}: source_raw 指向的原档不存在 ({src_raw})")
            if cjk_count(body_clean) > 12000 and not str(fm.get("summary") or "").strip():
                errors.append(f"{rel}: 提炼层正文超过 12000 字且缺失 summary 提炼，疑似原始长稿未分流至 08-Raw/")

        # 门禁 4 & 5：专题仓 README 徽章零虚构、非空 alt 与禁止个人主页花哨挂件
        if rel in ("README.md", "README.en.md") and "AUTO:LATEST_UPDATES" in raw_text:
            m_fic = FICTIONAL_BADGE_RE.search(raw_text)
            if m_fic:
                errors.append(f"{rel}: 检测到仓内不存在的虚构语言徽章 ({m_fic.group(0)[:60]})")
            m_prof = PROFILE_WIDGET_RE.search(raw_text)
            if m_prof:
                errors.append(f"{rel}: 专题仓禁止引入个人主页专属挂件 ({m_prof.group(1)})")
            for m_b in MD_SHIELD_RE.finditer(raw_text):
                if not m_b.group(1).strip():
                    errors.append(f"{rel}: shields.io 徽章缺少 alt 可读文字 ({m_b.group(2)[:60]})")
            for m_h in HTML_SHIELD_RE.finditer(raw_text):
                attrs = m_h.group(1)
                m_alt = re.search(r'alt\s*=\s*["\']([^"\']+)["\']', attrs, re.I)
                if not m_alt or not m_alt.group(1).strip():
                    errors.append(f"{rel}: HTML shields.io 徽章缺少非空 alt 文字")

        # 双链有效性检查
        for m in LINK_RE.finditer(body_clean):
            t = m.group(1).strip()
            if ID_RE.match(t):
                if t not in names and not any(x.endswith(f"/{t}.md") for x in ids.values()):
                    errors.append(f"{rel}: 链接到不存在的实体 [[{t}]]")
            elif t not in stems and not (ROOT / t).exists() and not (ROOT / f"{t}.md").exists():
                warns.append(f"{rel}: 可能的断链 [[{t}]]")

    # 中英章节对齐与字数
    zh_dir = ROOT / "02-Manuscript" / "zh"
    en_dir = ROOT / "02-Manuscript" / "en"
    zh = {p.relative_to(zh_dir).as_posix(): p for p in zh_dir.rglob("ch-*.md")} if zh_dir.exists() else {}
    en = {p.relative_to(en_dir).as_posix(): p for p in en_dir.rglob("ch-*.md")} if en_dir.exists() else {}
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

    return errors, warns, len(files)


def main():
    errors, warns, total = run_checks()
    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"check: {len(errors)} error(s), {len(warns)} warning(s), {total} files")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
