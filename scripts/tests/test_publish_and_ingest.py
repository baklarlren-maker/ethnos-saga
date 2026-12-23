# -*- coding: utf-8 -*-
"""publish.py 与 ingest.py 单元测试（使用临时沙盒目录，不污染正式库）。"""
import json, os, pathlib, shutil, subprocess, sys

SCRIPTS = pathlib.Path(__file__).resolve().parents[1]
REPO = SCRIPTS.parent


def run(script, *args, root):
    env = {**os.environ, "ETHNOS_ROOT": str(root), "PYTHONIOENCODING": "utf-8"}
    return subprocess.run([sys.executable, str(SCRIPTS / script), *args], env=env, capture_output=True, text=True, encoding="utf-8")


def setup_sandbox(tmp: pathlib.Path):
    shutil.copytree(REPO / "90-System", tmp / "90-System")
    shutil.copytree(REPO / "01-Canon", tmp / "01-Canon")
    names = (tmp / "90-System" / "names.yml").read_text(encoding="utf-8")
    names = names.replace("characters: {}", "characters:\n  CHR-0001: {zh: 林澈, en: Lin Che, former: []}")
    (tmp / "90-System" / "names.yml").write_text(names, encoding="utf-8")
    (tmp / "01-Canon" / "characters" / "CHR-0001.md").write_text(
        "---\nid: CHR-0001\ntype: character\nstatus: draft\nexistence: EXS-03\nrelations: []\n---\n# 林澈\n", encoding="utf-8")
    d_zh = tmp / "02-Manuscript" / "zh" / "vol-01"; d_zh.mkdir(parents=True)
    d_en = tmp / "02-Manuscript" / "en" / "vol-01"; d_en.mkdir(parents=True)
    (d_zh / "ch-0001.md").write_text(
        "---\nid: ch-0001\ntitle: 零号共振\nvolume: 1\nstatus: draft\nentities: [CHR-0001, EXS-03]\n---\n"
        "# 第 1 章 · 零号共振\n\n◆ 场景一\n\n[[CHR-0001|林澈]]站在观测塔边缘，俯瞰整座不叫地球的城市。\n\n"
        "远方的数据云正在缓慢塌缩，像一场无声的潮汐。\n",
        encoding="utf-8",
    )
    (d_en / "ch-0001.md").write_text(
        "---\nid: ch-0001\ntitle: Zero Resonance\nvolume: 1\nstatus: draft\nentities: [CHR-0001, EXS-03]\n---\n"
        "# Chapter 1 · Zero Resonance\n\n[[CHR-0001|Lin Che]] stood at the edge of the tower.\n",
        encoding="utf-8",
    )
    (tmp / "00-Inbox").mkdir(exist_ok=True)
    (tmp / "03-Outline").mkdir(exist_ok=True)
    shutil.copytree(SCRIPTS, tmp / "scripts")


def test_publish_generates_all_packs(tmp_path):
    setup_sandbox(tmp_path)
    r = run("publish.py", "--chapter", "ch-0001", "--targets", "packs,wechat", "--allow-draft", root=tmp_path)
    assert r.returncode == 0, r.stdout + r.stderr
    pub = tmp_path / "06-Publish" / "ch-0001"
    for fn in [
        "qidian_起点中文网.txt", "fanqie_番茄小说.txt", "jjwxc_晋江文学城.txt",
        "wechat_微信公众号.html", "zhihu_知乎专栏.md", "jianshu_简书.md",
        "xiaohongshu_小红书视觉卡.md", "xiaohongshu_cards.html",
        "video_60s_短视频分镜脚本.md", "royalroad.html", "wattpad.txt",
        "webnovel.txt", "medium.md", "substack.html", "MANIFEST.json",
    ]:
        assert (pub / fn).exists(), f"missing {fn}"
    qd = (pub / "qidian_起点中文网.txt").read_text(encoding="utf-8")
    assert "　　林澈站在观测塔边缘" in qd
    assert "[[" not in qd
    wc = (pub / "wechat_微信公众号.html").read_text(encoding="utf-8")
    assert 'style="' in wc and "<style" not in wc  # 100% inline CSS
    rr = (pub / "royalroad.html").read_text(encoding="utf-8")
    assert "Lin Che" in rr and "[[" not in rr
    mf = json.loads((pub / "MANIFEST.json").read_text(encoding="utf-8"))
    assert mf["has_en"] is True and mf["cjk_words"] > 20


def test_ingest_and_weekly_digest(tmp_path):
    setup_sandbox(tmp_path)
    r1 = run(
        "ingest.py", "--title", "量子纠错突破", "--url", "https://example.org/qec",
        "--domains", "密码学,物理", "--summary", "新型表面码降低逻辑错误率",
        "--hooks", "钩子A|钩子B|钩子C", "--affects", "EXS-04,EXS-08", "--no-fetch",
        root=tmp_path,
    )
    assert r1.returncode == 0, r1.stdout + r1.stderr
    cards = [p for p in (tmp_path / "00-Inbox").glob("*.md") if p.name != "README.md"]
    assert len(cards) == 1
    assert "[[EXS-04]]" in cards[0].read_text(encoding="utf-8")

    r2 = run("ingest.py", "--weekly-digest", root=tmp_path)
    assert r2.returncode == 0, r2.stdout + r2.stderr
    digests = list((tmp_path / "03-Outline" / "weekly").glob("*.md"))
    assert len(digests) == 1
    assert "钩子A" in digests[0].read_text(encoding="utf-8")
