"""串联全部分析步骤，汇总为 结果.pdf 与 全部结果表格.xlsx。"""
from . import report
from .analysis import baseline, correlation, descriptive, heterogeneity, mechanism, robustness, scale
from .config import NOTE, Paths
from .data import build_dataset
from .plotting import setup

BASE_NOTE = NOTE + "变量名称后括号中的类别为相应分类变量的基准组。"
CTRL_NOTE = NOTE + "控制变量包括性别、年级、专业、学校城市层级、生源地、独生子女、父母平均受教育程度和月均生活费。"
STAR_NOTE = "注：***、**、*分别表示在1%、5%、10%水平上显著。"


def run_analyses(df, paths):
    """依次运行各章节分析，返回 {章节: 结果字典}。"""
    base = baseline.run(df)
    return {
        "desc": descriptive.run(df, paths.fig_dir),
        "scale": scale.run(df),
        "corr": correlation.run(df, paths.fig_dir),
        "base": base,
        "robust": robustness.run(df, base["m4"]),
        "mech": mechanism.run(df),
        "het": heterogeneity.run(df),
    }


def collect(r):
    """把各章节结果整理为 (表格清单, 图形清单)，顺序即 PDF 中的顺序。"""
    desc, scale_, corr, base = r["desc"], r["scale"], r["corr"], r["base"]
    robust, mech, het = r["robust"], r["mech"], r["het"]
    tables = [
        ("表4-1 Cronbach's α系数表", scale_["alpha"], ""),
        ("表4-2 结构效度检验结果", scale_["kmo"], ""),
        ("表4-3 标准化因子载荷结果", scale_["loading"], "注：采用主成分法提取公因子。"),
        ("表5-1 核心变量描述性统计表", desc["core"], "注：ZOP、ZDFU、ZFL、ZSFL和ZOFL均为Z-score标准化变量；"
                                              "ParentEdu数值越大表示父母平均受教育程度越低。"),
        ("表5-2 分类控制变量频数分布", desc["freq"], ""),
        ("表6-1 Pearson相关系数表", corr["corr"], STAR_NOTE),
        ("表6-2 基本回归结果", base["table"], BASE_NOTE),
        ("表6-2附 模型(4)控制变量联合显著性检验", base["tests"], "注：基于稳健协方差矩阵的Wald F检验。"),
        ("表6-3 模型替换稳健性检验", robust["ologit"], CTRL_NOTE + "Ordered Logit被解释变量为五个题项总分（5—25）。"),
        ("表6-4 维度拆分稳健性检验", robust["dims"], CTRL_NOTE + "各维度变量均已标准化。"),
        ("表6-5 替换被解释变量检验", robust["items"], CTRL_NOTE + "各分项被解释变量均已标准化。"),
        ("表6-6 多重共线性检验（VIF）", robust["vif"], "注：基于模型(4)的解释变量计算。"),
        ("表7-1 机制分析回归结果", mech["table"], BASE_NOTE),
        ("表7-2 异质性检验表(1)", het["group1"], NOTE + "各组回归均剔除对应的分组变量。"),
        ("表7-3 异质性检验表(2)", het["group2"], NOTE + "父母平均教育水平按样本均值分组。"),
        ("表7-4 异质性交互项检验", het["interaction"], NOTE + "边际效应为ZDFU对ZOP的边际影响；"
                                                   "交互项p值用于判断组间差异是否显著。"),
    ]
    figures = [
        ("图5-1 样本人口学特征", desc["figs"][0]),
        ("图5-2 生活费来源分布", desc["figs"][1]),
        ("图5-3 数字金融服务使用情况", desc["figs"][2]),
        ("图5-4 数字信贷主要用途", desc["figs"][3]),
        ("图6-1 核心变量Pearson相关性热力图", corr["fig"]),
    ]
    return tables, figures


def run(paths=Paths()):
    """完整流程：读取数据 → 构造变量 → 各章节分析 → 输出 PDF 与 Excel。"""
    setup()
    paths.make_dirs()
    df = build_dataset(paths)
    tables, figures = collect(run_analyses(df, paths))
    report.build(tables, figures, paths)
    return tables
