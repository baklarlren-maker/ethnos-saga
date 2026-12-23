# -*- coding: utf-8 -*-
"""公共工具：路径、frontmatter 读写、名称注册表。"""
from __future__ import annotations
import os, pathlib, re
import yaml

# ETHNOS_ROOT 可覆盖仓库根（单元测试用临时目录）
ROOT = pathlib.Path(os.environ.get("ETHNOS_ROOT") or pathlib.Path(__file__).resolve().parents[1])
NAMES = ROOT / "90-System" / "names.yml"
EXCLUDE_DIRS = {"_private", "06-Publish", "node_modules", ".obsidian", ".git", "site", ".agents", ".github", "91-Toolbox", ".trash"}
ID_RE = re.compile(r"^[A-Z]{3}-\d{2,4}$")
FENCE_RE = re.compile(r"```.*?```", re.S)
TEMPLATE_DIR = "90-System/templates"
LINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def iter_md(root: pathlib.Path = ROOT):
    for p in sorted(root.rglob("*.md")):
        rel = p.relative_to(ROOT)
        if rel.parts and rel.parts[0] in EXCLUDE_DIRS:
            continue
        yield p


def split_fm(text: str):
    if text.startswith("---\n") or text.startswith("---\r\n"):
        text = text.replace("\r\n", "\n")
        end = text.find("\n---", 4)
        if end != -1:
            fm_raw = text[4:end]
            body = text[end + 4:]
            if body.startswith("\n"):
                body = body[1:]
            try:
                fm = yaml.safe_load(fm_raw) or {}
            except yaml.YAMLError:
                fm = {}
            return fm, body, fm_raw
    return {}, text, None


def dump_fm(fm: dict, body: str) -> str:
    raw = yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, default_flow_style=None, width=1000).strip()
    return f"---\n{raw}\n---\n{body}"


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8")


def write_if_changed(p: pathlib.Path, text: str) -> bool:
    old = p.read_text(encoding="utf-8") if p.exists() else None
    if old != text:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
        return True
    return False


def load_names():
    raw = NAMES.read_text(encoding="utf-8")
    data = yaml.safe_load(raw) or {}
    header = []
    for line in raw.splitlines():
        if line.startswith("#") or not line.strip():
            header.append(line)
        else:
            break
    return data, "\n".join(header).rstrip() + "\n\n"


def save_names(data: dict, header: str):
    body = yaml.safe_dump(data, allow_unicode=True, sort_keys=False, default_flow_style=None, width=1000)
    NAMES.write_text(header + body, encoding="utf-8", newline="\n")


def flat_names(data: dict) -> dict:
    """返回 {ID: {zh, en, former, category}}（不含 work 区）。"""
    out = {}
    for cat, items in data.items():
        if cat == "work" or not isinstance(items, dict):
            continue
        for k, v in items.items():
            if isinstance(v, dict):
                out[k] = {**v, "category": cat}
    return out


def strip_code(s: str) -> str:
    """去掉围栏代码块，避免示例中的链接被当成真实链接。"""
    return FENCE_RE.sub("", s)


def is_en(p: pathlib.Path) -> bool:
    parts = p.relative_to(ROOT).parts
    return (len(parts) > 1 and parts[0] == "02-Manuscript" and parts[1] == "en") or p.name.endswith(".en.md")


def cjk_count(s: str) -> int:
    return len(CJK_RE.findall(s))
