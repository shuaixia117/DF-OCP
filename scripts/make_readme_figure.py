"""根据 output/tables/全部结果表格.xlsx 绘制 README 中的核心结果森林图。

    python scripts/make_readme_figure.py

只读取已导出的结果表格，不需要原始数据。输出浅色 / 深色两个版本到 docs/assets/。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402

from dfocp.plotting import setup  # noqa: E402

XLSX = ROOT / "output" / "tables" / "全部结果表格.xlsx"
OUT = ROOT / "docs" / "assets"
Z = 1.96

THEMES = {
    "light": dict(surface="#ffffff", text="#191919", muted="#666666", grid="#e7e7e7", mark="#257de0"),
    "dark": dict(surface="#0d1117", text="#efefef", muted="#9c9c9c", grid="#303030", mark="#338ced"),
}


def parse(coef, se):
    """'0.387***', '(0.067)' → (0.387, 0.067, '***')"""
    m = re.match(r"(-?[\d.]+)(\**)", str(coef))
    return float(m.group(1)), float(str(se).strip("()")), m.group(2)


def main_effects(t):
    rows = []
    base = t["表6-2"]
    for i, col in enumerate(base.columns[1:], 1):
        rows.append(("基准回归", f"模型({i})", *parse(base.iloc[0][col], base.iloc[1][col])))
    dims = t["表6-4"]
    for k, col in enumerate(["支付维度", "信贷维度", "理财维度", "强度维度"]):
        rows.append(("DFU 分维度", col, *parse(dims.iloc[2 * k][col], dims.iloc[2 * k + 1][col])))
    items = t["表6-5"]
    for col in items.columns[2:]:
        rows.append(("替换被解释变量", col.split(" ")[1], *parse(items.iloc[0][col], items.iloc[1][col])))
    mech = t["表7-1"]
    for col, lab in zip(mech.columns[1:], ["综合金融素养", "主观金融素养", "客观金融素养"]):
        rows.append(("机制：DFU → 金融素养", lab, *parse(mech.iloc[0][col], mech.iloc[1][col])))
    return rows


def heterogeneity(t):
    rows = []
    for sheet in ["表7-2", "表7-3"]:
        h = t[sheet]
        for col in h.columns[1:]:
            dim, grp = col.split("\n")
            rows.append((dim, grp, *parse(h.iloc[0][col], h.iloc[1][col])))
    return rows


def forest(ax, rows, title, c):
    y, ticks, labels, group_pos = 0, [], [], []
    last = None
    for group, lab, b, se, st in rows:
        if group != last:
            y += 0.6 if last else 0
            group_pos.append((y, group))
            y += 1
            last = group
        sig = bool(st)
        ax.plot([b - Z * se, b + Z * se], [y, y], color=c["mark"], lw=2, solid_capstyle="round", zorder=2)
        ax.scatter(b, y, s=70, zorder=3, linewidths=2, edgecolors=c["mark"],
                   facecolors=c["mark"] if sig else c["surface"])
        ax.annotate(f"{b:.3f}{st}", (1.0, y), xycoords=("axes fraction", "data"), xytext=(6, 0),
                    textcoords="offset points", va="center", fontsize=9, color=c["text"])
        ticks.append(y)
        labels.append(lab)
        y += 1
    for gy, g in group_pos:
        ax.text(-0.02, gy, g, transform=ax.get_yaxis_transform(), ha="right", va="center",
                fontsize=10, weight="bold", color=c["text"])
    ax.set_yticks(ticks, labels)
    ax.set_ylim(y - 0.3, -0.7)
    ax.axvline(0, color=c["muted"], lw=1, ls=(0, (4, 3)), zorder=1)
    ax.set_title(title, loc="left", fontsize=12, weight="bold", color=c["text"], pad=12)
    ax.grid(axis="x", color=c["grid"], lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(colors=c["muted"], length=0)
    for lab in ax.get_yticklabels():
        lab.set_color(c["text"])
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(c["muted"])
    ax.set_facecolor(c["surface"])


def draw(theme):
    c = THEMES[theme]
    t = pd.read_excel(XLSX, sheet_name=None)
    fig, axes = plt.subplots(1, 2, figsize=(13, 8.2), facecolor=c["surface"])
    forest(axes[0], main_effects(t), "主效应、稳健性与机制", c)
    forest(axes[1], heterogeneity(t), "异质性：分组回归中的 ZDFU 系数", c)
    for ax in axes:
        ax.set_xlabel("ZDFU 系数（点 = 估计值，线 = 95% 置信区间）", color=c["muted"], fontsize=9.5)
    fig.text(0.01, 0.015, "实心点：至少在 10% 水平上显著；空心点：不显著。***、**、* 分别表示 1%、5%、10% 显著性。"
             "标准误为 HC1 稳健标准误；N = 198。", fontsize=8.5, color=c["muted"])
    fig.subplots_adjust(left=0.2, right=0.93, wspace=0.62, top=0.93, bottom=0.1)
    OUT.mkdir(parents=True, exist_ok=True)
    suffix = "" if theme == "light" else "_dark"
    fig.savefig(OUT / f"key_results{suffix}.png", dpi=200, facecolor=c["surface"])
    plt.close(fig)


if __name__ == "__main__":
    setup()
    for theme in THEMES:
        draw(theme)
    print(f"已输出：{OUT}")
