"""生成与真实问卷结构一致的**模拟数据**，用于演示与自动化测试。

真实问卷数据涉及受访者隐私，不随仓库公开。本模块按 README 中的变量字典
随机生成两个文件，字段、取值范围和文件格式与真实数据完全一致，
使任何人都能在没有原始数据的情况下完整运行整套分析流程。

注意：模拟数据只用于检验代码能否跑通，其结果 **不代表** 论文结论。
"""
from pathlib import Path

import numpy as np
import pandas as pd

from .config import SURVEY_COLUMNS

SEP = "┋"  # 问卷平台导出多选题时使用的分隔符

INCOME_OPTIONS = ["家庭提供", "奖/助学金", "兼职/实习收入", "其他"]
SERVICE_OPTIONS = ["日常支付与生活缴费", "线上理财与投资", "信用消费与分期", "线上借贷"]
CREDIT_USE_OPTIONS = ["大额消费", "日常生活消费", "医疗/突发支出", "学习培训/考试", "其他"]


def _cat(rng, n, values, p):
    return rng.choice(values, size=n, p=p)


def _multi(rng, probs, options):
    """按每个选项的入选概率生成一条多选题答案（至少选一项）。"""
    picked = [o for o, p in zip(options, probs) if rng.random() < p]
    return SEP.join(picked or [options[0]])


def make_synthetic(n=198, seed=2024, effect=0.4):
    """返回 (分析数据, 问卷导出数据) 两个 DataFrame。

    effect 控制数字金融使用对过度消费倾向的模拟效应大小（标准差单位）。
    """
    rng = np.random.default_rng(seed)
    df = pd.DataFrame({"id": np.arange(1, n + 1)})

    # 人口学与家庭背景
    df["gender"] = _cat(rng, n, [1, 2], [0.42, 0.58])
    df["grade"] = _cat(rng, n, [1, 2, 3, 4, 5], [0.08, 0.12, 0.28, 0.32, 0.20])
    df["major"] = _cat(rng, n, [1, 2, 3, 4], [0.40, 0.32, 0.13, 0.15])
    df["city"] = _cat(rng, n, [1, 2, 3, 4], [0.30, 0.45, 0.15, 0.10])
    df["origin"] = _cat(rng, n, [1, 2, 3, 4], [0.32, 0.28, 0.22, 0.18])
    df["single"] = _cat(rng, n, [0, 1], [0.45, 0.55])
    df["fatheredu"] = _cat(rng, n, [1, 2, 3, 4, 5, 6], [0.10, 0.25, 0.15, 0.20, 0.15, 0.15])
    df["motheredu"] = np.clip(df["fatheredu"] + rng.integers(-1, 2, n), 1, 6)
    df["le"] = _cat(rng, n, [1, 2, 3, 4], [0.05, 0.33, 0.42, 0.20])

    # 数字金融使用四个维度
    df["pay_share"] = _cat(rng, n, [1, 2, 3, 4], [0.05, 0.10, 0.30, 0.55])
    df["creditpay"] = (rng.random(n) < 0.45).astype(int)
    df["credit_freq"] = np.where(df["creditpay"] == 1, _cat(rng, n, [0, 1, 2], [0.15, 0.60, 0.25]),
                                 _cat(rng, n, [0, 1, 2], [0.80, 0.18, 0.02]))
    df["invest"] = (rng.random(n) < 0.55).astype(int)

    dfu = ((df["pay_share"] - 1) / 3 + df["creditpay"] + df["credit_freq"] / 2 + df["invest"]) / 4
    zdfu = (dfu - dfu.mean()) / dfu.std()

    # 过度消费倾向五个 Likert 题项：共同潜变量 + 题项噪声
    latent = effect * zdfu + rng.normal(0, 0.9, n)
    for k in range(1, 6):
        raw = 3.1 + 1.1 * (latent + rng.normal(0, 0.55, n))
        df[f"y{k}"] = np.clip(np.rint(raw), 1, 5).astype(int)

    # 金融素养：主观自评与客观知识题
    sfl_latent = 0.25 * zdfu + 0.5 * (df["major"] == 2) + rng.normal(0, 1, n)
    for name in ["stock", "funds", "bonds", "credits"]:
        df[f"sfl_{name}"] = np.clip(np.rint(2.6 + 1.1 * sfl_latent + rng.normal(0, 0.7, n)), 0, 5).astype(int)
    for k in range(1, 5):
        df[f"ofl{k}"] = (rng.random(n) < 0.79).astype(int)

    # 问卷导出文件：仅第 10、11、17 列（多选题）会被读取，其余列用占位题目填充
    width = max(SURVEY_COLUMNS) + 1
    survey = pd.DataFrame({f"Q{c}": [""] * n for c in range(width)})
    survey.columns = [f"{c}、题目{c}" if c else "序号" for c in range(width)]
    cols = survey.columns
    survey[cols[0]] = df["id"]
    survey[cols[10]] = [_multi(rng, [0.98, 0.25, 0.30, 0.05], INCOME_OPTIONS) for _ in range(n)]
    survey[cols[11]] = [_multi(rng, [0.98, 0.55, 0.33, 0.04], SERVICE_OPTIONS) for _ in range(n)]
    survey[cols[17]] = [_multi(rng, [0.35, 0.80, 0.15, 0.20, 0.05], CREDIT_USE_OPTIONS) if c else np.nan
                        for c in df["creditpay"]]
    return df, survey


def write_synthetic(data_dir, n=198, seed=2024):
    """把模拟数据写入 data_dir，文件名与真实数据一致，返回 data_dir。"""
    data_dir = Path(data_dir)
    data_dir.mkdir(parents=True, exist_ok=True)
    df, survey = make_synthetic(n=n, seed=seed)
    df.to_excel(data_dir / "thesis_analysis_data.xlsx", sheet_name="数据", index=False)
    survey.to_excel(data_dir / "处理版.xlsx", index=False)
    return data_dir
