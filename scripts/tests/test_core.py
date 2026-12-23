# -*- coding: utf-8 -*-
"""核心脚本单测：build 反链/总览、rename 全库替换、check 校验。"""
import os, pathlib, shutil, subprocess, sys
import yaml

SCRIPTS = pathlib.Path(__file__).resolve().parents[1]
REPO = SCRIPTS.parent


def run(script, *args, root):
    env = {**os.environ, "ETHNOS_ROOT": str(root), "PYTHONIOENCODING": "utf-8"}
    return subprocess.run([sys.executable, str(SCRIPTS / script), *args], env=env, capture_output=True, text=True, encoding="utf-8")


def make_repo(tmp: pathlib.Path):
    shutil.copytree(REPO / "90-System", tmp / "90-System")
    shutil.copytree(REPO / "01-Canon", tmp / "01-Canon")
    names_path = tmp / "90-System" / "names.yml"
    data = yaml.safe_load(names_path.read_text(encoding="utf-8")) or {}
    data.setdefault("characters", {})["CHR-0001"] = {"zh": "林澈", "en": "Lin Che", "former": []}
    names_path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")
    (tmp / "01-Canon" / "characters" / "CHR-0001.md").write_text(
        "---\nid: CHR-0001\ntype: character\nstatus: draft\nexistence: EXS-03\nrelations:\n- {to: EXS-01, type: 出身}\n---\n# x\n", encoding="utf-8")
    for lang, body in (("zh", "[[CHR-0001|林澈]]走进雨里。林澈没有回头。"), ("en", "[[CHR-0001|Lin Che]] walked into the rain. Lin Che did not look back.")):
        d = tmp / "02-Manuscript" / lang / "vol-01"; d.mkdir(parents=True)
        (d / "ch-0001.md").write_text(f"---\nid: ch-0001\ntitle: 雨\nstatus: draft\nentities: [CHR-0001]\n---\n# 第 1 章\n\n{body}\n", encoding="utf-8")
    shutil.copy(REPO / "README.md", tmp / "README.md")


def test_build_and_backlinks(tmp_path):
    make_repo(tmp_path)
    r = run("build.py", root=tmp_path); assert r.returncode == 0, r.stderr
    chr_md = (tmp_path / "01-Canon/characters/CHR-0001.md").read_text(encoding="utf-8")
    assert "name_zh: 林澈" in chr_md and "# 林澈" in chr_md
    assert "[[ch-0001]]" in chr_md  # 出场章节反链
    exs = (tmp_path / "01-Canon/existences/EXS-03.md").read_text(encoding="utf-8")
    assert "CHR-0001" in exs  # 被人物引用
    dash = (tmp_path / "01-Canon/_dashboard.md").read_text(encoding="utf-8")
    assert "林澈" in dash and "```mermaid" in dash
    assert (tmp_path / "01-Canon/_relations.json").exists()


def test_rename_everywhere(tmp_path):
    make_repo(tmp_path)
    run("build.py", root=tmp_path)
    r = run("rename.py", "CHR-0001", "--zh", "沈渡", "--en", "Shen Du", "--apply", root=tmp_path)
    assert r.returncode == 0, r.stderr
    zh = (tmp_path / "02-Manuscript/zh/vol-01/ch-0001.md").read_text(encoding="utf-8")
    en = (tmp_path / "02-Manuscript/en/vol-01/ch-0001.md").read_text(encoding="utf-8")
    assert "[[CHR-0001|沈渡]]" in zh and "林澈" not in zh
    assert "[[CHR-0001|Shen Du]]" in en and "Lin Che" not in en
    names = (tmp_path / "90-System/names.yml").read_text(encoding="utf-8")
    assert "沈渡" in names and "林澈" in names  # former 保留曾用名
    assert "# 沈渡" in (tmp_path / "01-Canon/characters/CHR-0001.md").read_text(encoding="utf-8")


def test_rename_work_title(tmp_path):
    make_repo(tmp_path)
    r = run("rename.py", "WORK_NAME", "--zh", "新书名", "--apply", root=tmp_path)
    assert r.returncode == 0, r.stderr
    assert "《新书名》" in (tmp_path / "README.md").read_text(encoding="utf-8")


def test_check_detects_broken_entity(tmp_path):
    make_repo(tmp_path)
    p = tmp_path / "02-Manuscript/zh/vol-01/ch-0001.md"
    p.write_text(p.read_text(encoding="utf-8") + "\n[[CHR-9999|无名]]\n", encoding="utf-8")
    r = run("check.py", root=tmp_path)
    assert r.returncode == 1 and "CHR-9999" in r.stdout
