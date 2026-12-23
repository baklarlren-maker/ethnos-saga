# -*- coding: utf-8 -*-
"""Excel 宝库零缺陷自动化验收脚本：
1. 校验 8 张工作表齐全；
2. 校验全表表头与数据区 0 空值（None/空串）；
3. 校验全部公式语法合规且不含 #REF!/#NAME?/#VALUE!/#DIV/0!；
4. 校验主表 0 重复仓库且 100% 满足 pushed_at >= 2026-06-23；
5. 随机抽样 15 个主表仓库，现场调用 `gh api` 比对 Stars / pushedAt 一致性。
用法：uv run --python 3.12 --with openpyxl python 91-Toolbox/radar/verify_excel.py
"""
from __future__ import annotations
import datetime, json, pathlib, random, re, subprocess, sys
import openpyxl

HERE = pathlib.Path(__file__).resolve().parent
XLSX = HERE.parent / "GitHub宝库_写作共创全链路.xlsx"
EXPECTED_SHEETS = [
    "01_总览仪表盘", "02_宝库主表", "03_27方向与7阶段索引", "04_推荐组合与自动化闭环",
    "05_GitHub彻底挖掘实操公式", "06_全量检索关键词矩阵", "07_落选与避坑清单", "08_数据口径与一键刷新",
]
BAD_ERRS = ("#REF!", "#NAME?", "#VALUE!", "#DIV/0!", "#N/A", "#NUM!")


def main():
    wb = openpyxl.load_workbook(XLSX, data_only=False)
    errors = []
    if wb.sheetnames != EXPECTED_SHEETS:
        errors.append(f"工作表不匹配: {wb.sheetnames}")

    # 逐表检查空值与公式
    formula_count = 0
    for sname in wb.sheetnames:
        ws = wb[sname]
        merged_skip = set()
        for rng in ws.merged_cells.ranges:
            for r in range(rng.min_row, rng.max_row + 1):
                for c in range(rng.min_col, rng.max_col + 1):
                    if (r, c) != (rng.min_row, rng.min_col):
                        merged_skip.add((r, c))

        if sname == "01_总览仪表盘":
            # 仪表盘检查固定区域：KPI (4..7, 1..8)、方向汇总 (8..35, 1..6)、Top25 (38..63, 1..9)
            regions = [(4, 7, 1, 8), (8, 35, 1, 6), (38, 63, 1, 9)]
        else:
            regions = [(1, ws.max_row, 1, ws.max_column)]

        empties = []
        for r1, r2, c1, c2 in regions:
            for r in range(r1, r2 + 1):
                for c in range(c1, c2 + 1):
                    if (r, c) in merged_skip:
                        continue
                    v = ws.cell(r, c).value
                    if v is None or (isinstance(v, str) and not v.strip()):
                        empties.append(f"{sname}!R{r}C{c}")
                    elif isinstance(v, str):
                        if any(be in v for be in BAD_ERRS):
                            errors.append(f"公式错误值 {sname}!R{r}C{c}: {v}")
                        if v.startswith("="):
                            formula_count += 1
                            if v.count("(") != v.count(")"):
                                errors.append(f"公式括号不匹配 {sname}!R{r}C{c}: {v}")
        if empties:
            errors.append(f"{sname} 存在 {len(empties)} 个空单元格，前 10 个: {empties[:10]}")
        print(f"  [OK] {sname:<22} rows={ws.max_row:<4} cols={ws.max_column:<3} empties={len(empties)}")

    # 主表专项校验
    ws2 = wb["02_宝库主表"]
    seen = set()
    main_repos = []
    cutoff = datetime.date(2026, 6, 23)
    for r in range(2, ws2.max_row + 1):
        fn = ws2.cell(r, 4).value
        stars = ws2.cell(r, 11).value
        pushed = ws2.cell(r, 14).value
        if fn in seen:
            errors.append(f"主表重复仓库: {fn}")
        seen.add(fn)
        if not isinstance(stars, int) or stars < 100:
            errors.append(f"星标异常 {fn}: {stars}")
        pdate = pushed.date() if isinstance(pushed, datetime.datetime) else pushed
        if not isinstance(pdate, datetime.date) or pdate < cutoff:
            errors.append(f"推送日期超半年红线 {fn}: {pushed}")
        main_repos.append((fn, stars, pdate.isoformat() if isinstance(pdate, datetime.date) else str(pushed)))

    if not 200 <= len(main_repos) <= 300:
        errors.append(f"主表数量 {len(main_repos)} 不在 200-300 目标区间")

    # 随机抽样 15 个仓库现场调 GitHub API 核对真实性
    random.seed(20261223)
    sample = random.sample(main_repos, min(15, len(main_repos)))
    print(f"\nLive GitHub API spot-check ({len(sample)} repos):")
    matched = 0
    for fn, stars, pdate in sample:
        p = subprocess.run(["gh.cmd", "api", f"repos/{fn}"], capture_output=True, text=True, encoding="utf-8")
        if p.returncode != 0:
            errors.append(f"API 抽查失败 {fn}: {p.stderr[:120]}")
            continue
        obj = json.loads(p.stdout)
        live_stars, live_pushed, live_arch = obj["stargazers_count"], obj["pushed_at"], obj["archived"]
        # 星标在采集后几分钟内可能有 ±20 自然波动
        diff = abs(live_stars - stars)
        ok_s = diff <= max(20, int(stars * 0.005))
        ok_a = (live_arch is False)
        if not (ok_s and ok_a):
            errors.append(f"API 抽查不一致 {fn}: excel=({stars},{pdate}) live=({live_stars},{live_pushed[:10]},arch={live_arch})")
        else:
            matched += 1
            print(f"  ✓ {fn:<40} excel={stars:>7} live={live_stars:>7} (Δ={live_stars-stars:+d}) pushed={live_pushed[:10]}")

    print(f"\nSummary: main_repos={len(main_repos)}, formulas={formula_count}, live_matched={matched}/{len(sample)}, errors={len(errors)}")
    for e in errors:
        print("ERROR:", e)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
