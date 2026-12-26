# -*- coding: utf-8 -*-
"""《族群》（ethnos-saga）跨电脑换机一键环境体检与 Obsidian 自动挂载脚本。

用法：
  # 仅做只读环境体检（不改动本机任何配置）
  uv run --python 3.12 --with pyyaml python scripts/bootstrap_new_machine.py --check

  # 新电脑（台式机）一键补齐缺失的 Obsidian 4 大社区插件 + 注册 Obsidian Vault + 全库校验
  uv run --python 3.12 --with pyyaml python scripts/bootstrap_new_machine.py --setup-obsidian
"""
from __future__ import annotations
import argparse, datetime, hashlib, json, os, pathlib, shutil, subprocess, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
REQUIRED_FILES = [
    "AGENTS.md",
    "MIGRATION-GUIDE.md",
    "90-System/names.yml",
    "90-System/CONTENT-GOVERNANCE-SOP.md",
    "90-System/READING-ROADMAP.md",
    ".agents/skills/ethnos-writer/SKILL.md",
    ".agents/skills/ethnos-bootstrap/SKILL.md",
]
OBSIDIAN_PLUGINS = [
    ("obsidian-git", "Vinzent03/obsidian-git"),
    ("templater-obsidian", "SilentVoid13/Templater"),
    ("obsidian-linter", "platers/obsidian-linter"),
    ("obsidian-excalidraw-plugin", "zsviczian/obsidian-excalidraw-plugin"),
]


def run_cmd(cmd: list[str], extra_env: dict | None = None) -> tuple[int, str, str]:
    env = {**os.environ, **(extra_env or {})}
    try:
        r = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
        return r.returncode, r.stdout.strip(), r.stderr.strip()
    except FileNotFoundError:
        return 127, "", "command not found"


def find_lark_cli() -> str | None:
    win_exe = pathlib.Path.home() / "AppData/Roaming/npm/node_modules/@larksuite/cli/bin/lark-cli.exe"
    if win_exe.exists():
        return str(win_exe)
    return shutil.which("lark-cli")


def obsidian_config_path() -> pathlib.Path | None:
    appdata = os.environ.get("APPDATA")
    if appdata:
        return pathlib.Path(appdata) / "Obsidian" / "obsidian.json"
    home = pathlib.Path.home()
    mac_cfg = home / "Library" / "Application Support" / "obsidian" / "obsidian.json"
    if mac_cfg.parent.exists():
        return mac_cfg
    return home / ".config" / "obsidian" / "obsidian.json"


def install_missing_obsidian_plugins(gh_bin: str | None) -> list[str]:
    installed = []
    plugins_dir = ROOT / ".obsidian" / "plugins"
    plugins_dir.mkdir(parents=True, exist_ok=True)
    for pid, repo in OBSIDIAN_PLUGINS:
        target = plugins_dir / pid
        if (target / "main.js").exists() and (target / "manifest.json").exists():
            continue
        target.mkdir(parents=True, exist_ok=True)
        rel_data = None
        if gh_bin:
            rc, out, _ = run_cmd([gh_bin, "api", f"repos/{repo}/releases/latest"])
            if rc == 0 and out:
                try:
                    rel_data = json.loads(out)
                except json.JSONDecodeError:
                    rel_data = None
        if not rel_data:
            req = urllib.request.Request(
                f"https://api.github.com/repos/{repo}/releases/latest",
                headers={"User-Agent": "EthnosBootstrap/1.0"},
            )
            try:
                with urllib.request.urlopen(req, timeout=15) as resp:
                    rel_data = json.loads(resp.read().decode("utf-8"))
            except Exception as exc:
                print(f"  [WARN] 获取插件 {pid} 发行版失败：{exc}")
                continue
        assets = {a["name"]: a["browser_download_url"] for a in rel_data.get("assets") or []}
        ok_main = False
        for fname in ("main.js", "manifest.json", "styles.css"):
            url = assets.get(fname)
            if not url:
                continue
            try:
                req = urllib.request.Request(url, headers={"User-Agent": "EthnosBootstrap/1.0"})
                with urllib.request.urlopen(req, timeout=25) as resp:
                    (target / fname).write_bytes(resp.read())
                if fname == "main.js":
                    ok_main = True
            except Exception as exc:
                print(f"  [WARN] 下载 {pid}/{fname} 失败：{exc}")
        if ok_main:
            installed.append(pid)
    return installed


def register_obsidian_vault() -> str:
    cfg_path = obsidian_config_path()
    if not cfg_path:
        return "未找到 Obsidian 配置路径"
    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    if cfg_path.exists():
        raw = cfg_path.read_text(encoding="utf-8")
        data = json.loads(raw) if raw.strip() else {"vaults": {}}
    else:
        data = {"vaults": {}}
    vaults = data.setdefault("vaults", {})
    norm_root = os.path.normcase(os.path.normpath(str(ROOT)))
    for vid, info in vaults.items():
        if os.path.normcase(os.path.normpath(str(info.get("path", "")))) == norm_root:
            return f"已注册（vaultId={vid}）"
    if cfg_path.exists():
        bak = cfg_path.with_name(f"obsidian.json.bak-{datetime.date.today():%Y%m%d}")
        if not bak.exists():
            shutil.copy2(cfg_path, bak)
    vid = hashlib.sha1(norm_root.encode("utf-8")).hexdigest()[:16]
    vaults[vid] = {"path": str(ROOT), "ts": int(datetime.datetime.now().timestamp() * 1000), "open": True}
    cfg_path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return f"已新注册并备份原配置（vaultId={vid}）"


def main():
    ap = argparse.ArgumentParser(description="《族群》换机环境自检与 Obsidian 自动配置")
    ap.add_argument("--check", action="store_true", help="仅体检（默认）")
    ap.add_argument("--setup-obsidian", action="store_true", help="补齐缺失 Obsidian 插件并注册当前 Vault")
    a = ap.parse_args()

    issues = []
    print(f"=== 《族群》专项工程换机体检 · 根目录：{ROOT} ===\n")

    # 1. 核心规则与技能文件
    missing_core = [f for f in REQUIRED_FILES if not (ROOT / f).exists()]
    if missing_core:
        issues.append(f"缺失核心文件：{', '.join(missing_core)}")
        print(f"[FAIL] 核心规则/技能缺失：{missing_core}")
    else:
        print(f"[PASS] 核心规则与双技能完整（{len(REQUIRED_FILES)}/{len(REQUIRED_FILES)}）")

    # 2. Git 仓库状态
    rc_git, out_git, _ = run_cmd(["git", "remote", "get-url", "origin"])
    if rc_git == 0:
        print(f"[PASS] Git 远程主仓：{out_git}")
    else:
        issues.append("未检测到 Git 远程仓库 origin")
        print("[WARN] Git origin 未配置")

    # 3. GitHub CLI (gh)
    gh_bin = shutil.which("gh") or shutil.which("gh.cmd")
    if gh_bin:
        rc_gh, _, _ = run_cmd([gh_bin, "auth", "status"])
        if rc_gh == 0:
            print("[PASS] GitHub CLI (gh) 已登录")
        else:
            issues.append("GitHub CLI 未登录（请运行 gh auth login）")
            print("[ACTION] GitHub CLI 已安装但未登录 -> 请运行：gh auth login")
    else:
        issues.append("未安装 GitHub CLI (gh)")
        print("[ACTION] 未安装 GitHub CLI -> 建议安装后运行 gh auth login")

    # 4. 飞书 CLI 与映射表
    lark_bin = find_lark_cli()
    if lark_bin:
        rc_lk, out_lk, _ = run_cmd(
            [lark_bin, "auth", "status", "--json"],
            {"LARKSUITE_CLI_NO_UPDATE_NOTIFIER": "1", "LARKSUITE_CLI_NO_SKILLS_NOTIFIER": "1"},
        )
        lk_ready = False
        lk_user = ""
        if rc_lk == 0 and out_lk:
            try:
                lk_data = json.loads(out_lk)
                uinfo = (lk_data.get("identities") or {}).get("user") or {}
                lk_ready = (uinfo.get("status") == "ready" and uinfo.get("tokenStatus") == "valid") or bool(uinfo.get("available"))
                lk_user = uinfo.get("userName") or ""
            except json.JSONDecodeError:
                lk_ready = "ready" in out_lk.lower()
        if lk_ready:
            print(f"[PASS] 飞书 lark-cli 已安装且登录态有效{f'（用户：{lk_user}）' if lk_user else ''}")
        else:
            issues.append("飞书 lark-cli 未登录（请运行 lark-cli auth login --recommend）")
            print("[ACTION] 飞书 lark-cli 未登录 -> 请运行：lark-cli auth login --recommend")
    else:
        issues.append("未安装 @larksuite/cli")
        print("[ACTION] 未安装飞书 CLI -> 请运行：npm.cmd install -g @larksuite/cli")

    fmap = ROOT / "_private" / "feishu_map.json"
    if fmap.exists():
        m = json.loads(fmap.read_text(encoding="utf-8"))
        bt = m.get("bitable") or {}
        print(f"[PASS] 飞书映射表就绪：space_id={m.get('space_id')} · 文档 {len(m.get('docs') or {})} 篇 · 多维表记录 {len(bt.get('records') or {})} 条")
    else:
        issues.append("缺少 _private/feishu_map.json（请从旧电脑复制 _private/ 文件夹，切勿重复 init）")
        print("[ACTION] 缺少 _private/feishu_map.json -> 请从旧电脑把 _private/ 文件夹复制过来以无缝复用原飞书库")

    # 5. Obsidian 插件与 Vault 挂载
    if a.setup_obsidian:
        newly = install_missing_obsidian_plugins(gh_bin)
        if newly:
            print(f"[PASS] 已自动补齐 Obsidian 插件：{', '.join(newly)}")
        reg_msg = register_obsidian_vault()
        print(f"[PASS] Obsidian Vault 注册状态：{reg_msg}")

    missing_plg = [pid for pid, _ in OBSIDIAN_PLUGINS if not (ROOT / ".obsidian" / "plugins" / pid / "main.js").exists()]
    if missing_plg:
        issues.append(f"缺少 Obsidian 插件二进制：{', '.join(missing_plg)}（加 --setup-obsidian 可一键下载）")
        print(f"[ACTION] 缺少 Obsidian 插件：{', '.join(missing_plg)} -> 可运行 --setup-obsidian 自动下载")
    else:
        print(f"[PASS] Obsidian 4 大社区插件就位（{len(OBSIDIAN_PLUGINS)}/{len(OBSIDIAN_PLUGINS)}）")

    cfg_path = obsidian_config_path()
    if cfg_path and cfg_path.exists():
        norm_root = os.path.normcase(os.path.normpath(str(ROOT)))
        vaults = json.loads(cfg_path.read_text(encoding="utf-8")).get("vaults") or {}
        registered = any(os.path.normcase(os.path.normpath(str(v.get("path", "")))) == norm_root for v in vaults.values())
        if registered:
            print("[PASS] 本目录已注册到本机 Obsidian Vault 列表")
        else:
            issues.append("本目录尚未注册到本机 Obsidian（运行 --setup-obsidian 可一键注册）")
            print("[ACTION] 本目录尚未在 Obsidian 注册 -> 运行 --setup-obsidian 可一键挂载")

    # 6. 运行构建与 6 项门禁自检
    rc_b, out_b, err_b = run_cmd([sys.executable, str(SCRIPTS / "build.py")])
    rc_c, out_c, err_c = run_cmd([sys.executable, str(SCRIPTS / "check.py")])
    if rc_b == 0 and rc_c == 0:
        print(f"[PASS] 本地构建与 6 项门禁通过：{out_b} | {out_c.splitlines()[-1] if out_c else 'ok'}")
    else:
        issues.append(f"构建或校验失败：build={rc_b}, check={rc_c}")
        print(f"[FAIL] build({rc_b}): {err_b or out_b}\n       check({rc_c}): {err_c or out_c}")

    print("\n=== 体检结论 ===")
    if not issues:
        print("READY · 本电脑已 100% 对齐《族群》专项工程标准，可直接继续创作与四端同步！")
        sys.exit(0)
    print(f"ACTION_NEEDED · 尚有 {len(issues)} 项待处理：")
    for idx, msg in enumerate(issues, 1):
        print(f"  {idx}. {msg}")
    sys.exit(0 if rc_b == 0 and rc_c == 0 else 1)


if __name__ == "__main__":
    main()
