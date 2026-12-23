# -*- coding: utf-8 -*-
"""装修与治理门禁单测：飞书严格降级、首页 Top 10 自动回写、6 项写时门禁拦截。"""
import os, pathlib, shutil, subprocess, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import feishu_sync  # noqa

SCRIPTS = pathlib.Path(__file__).resolve().parents[1]
REPO = SCRIPTS.parent


def run(script, *args, root):
    env = {**os.environ, "ETHNOS_ROOT": str(root), "PYTHONIOENCODING": "utf-8"}
    return subprocess.run([sys.executable, str(SCRIPTS / script), *args], env=env, capture_output=True, text=True, encoding="utf-8")


def test_feishu_degradation_strips_badges_picture_and_mermaid():
    sample = """<div align="center">
![divider](07-Assets/brand/divider-top.svg)
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark.svg">
  <img alt="banner" src="light.svg">
</picture>
<p align="center">
  <a href="https://example.com"><img src="https://img.shields.io/badge/Python-3.12-blue" alt="Python" /></a>
</p>
</div>

| 能力 | 文字 | 徽章 | 落点 |
|---|---|---|---|
| 脚本 | Python 3.12 | ![Python](https://img.shields.io/badge/Python-3776AB) | CI |

```text
[ASCII 降级底座]
```

```mermaid
flowchart LR
  A --> B
```
"""
    out = feishu_sync.degrade_for_feishu(sample, "README.md")
    assert "<picture" not in out
    assert "img.shields.io" not in out
    assert "divider-top.svg" not in out
    assert "```mermaid" not in out
    assert "[ASCII 降级底座]" in out
    assert "Python 3.12" in out


def test_feishu_dashboard_mermaid_to_table():
    dash = """# Dashboard
```mermaid
graph LR
  WLD_001["母星·零号"]
  WLD_002["算力深层·零号"]
  WLD_001 -->|"承载物理底座"| WLD_002
```
"""
    out = feishu_sync.degrade_for_feishu(dash, "01-Canon/_dashboard.md")
    assert "```mermaid" not in out
    assert "| 母星·零号 | 承载物理底座 | 算力深层·零号 |" in out


def test_lint_gate_blocks_fictional_badge_missing_raw_and_secret(tmp_path):
    shutil.copytree(REPO / "90-System", tmp_path / "90-System")
    shutil.copytree(REPO / "01-Canon", tmp_path / "01-Canon")
    (tmp_path / "04-Insight" / "daily-wonder").mkdir(parents=True)
    (tmp_path / "04-Insight" / "daily-wonder" / "2026-12-23-bad.md").write_text(
        "---\ntype: daily-wonder\ndate: '2026-12-23'\nstars: 5\nsource_raw: 08-Raw/missing.json\n---\n# bad\n",
        encoding="utf-8",
    )
    (tmp_path / "README.md").write_text(
        "<!-- AUTO:LATEST_UPDATES START -->\n<!-- AUTO:LATEST_UPDATES END -->\n"
        "![](https://img.shields.io/badge/PHP-8-blue?logo=php)\n"
        "![](https://visitor-badge.laobi.icu/badge?page_id=test)\n",
        encoding="utf-8",
    )
    r = run("check.py", root=tmp_path)
    assert r.returncode == 1
    assert "source_raw 指向的原档不存在" in r.stdout
    assert "虚构语言徽章" in r.stdout
    assert "个人主页专属挂件" in r.stdout
    assert "缺少 alt 可读文字" in r.stdout


def test_build_updates_readme_latest_table(tmp_path):
    shutil.copytree(REPO / "90-System", tmp_path / "90-System")
    shutil.copytree(REPO / "01-Canon", tmp_path / "01-Canon")
    (tmp_path / "04-Insight" / "daily-wonder").mkdir(parents=True)
    (tmp_path / "04-Insight" / "daily-wonder" / "2026-12-23-demo.md").write_text(
        "---\ntype: daily-wonder\ntitle: 测试暗氧\ndate: '2026-12-23'\nstars: 5\nsummary: 测试一句话亮点\n---\n# 测试暗氧\n",
        encoding="utf-8",
    )
    (tmp_path / "README.md").write_text(
        "# Home\n<!-- AUTO:LATEST_UPDATES START -->\nold\n<!-- AUTO:LATEST_UPDATES END -->\n",
        encoding="utf-8",
    )
    r = run("build.py", root=tmp_path)
    assert r.returncode == 0, r.stderr
    readme = (tmp_path / "README.md").read_text(encoding="utf-8")
    assert "测试暗氧" in readme and "⭐⭐⭐⭐⭐" in readme and "测试一句话亮点" in readme
