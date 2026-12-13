"""读取分析数据并构造变量。"""
import pandas as pd

from .config import SURVEY_COLUMNS, Paths


def zscore(s):
    """Z-score 标准化（样本标准差）。"""
    return (s - s.mean()) / s.std()


def check_inputs(paths):
    """确认数据文件存在，否则给出明确提示。"""
    missing = [f for f in (paths.data_file, paths.survey_file) if not f.exists()]
    if missing:
        names = "\n  ".join(str(f) for f in missing)
        raise FileNotFoundError(
            f"找不到数据文件：\n  {names}\n"
            "真实问卷数据未随仓库公开。可运行 `python main.py --demo` 使用模拟数据演示整套流程。")


def load_data(paths=Paths()):
    check_inputs(paths)
    df = pd.read_excel(paths.data_file, sheet_name="数据")
    survey = pd.read_excel(paths.survey_file).iloc[:, list(SURVEY_COLUMNS)]
    survey.columns = list(SURVEY_COLUMNS.values())
    return df.merge(survey, on="id", how="left").sort_values("id").reset_index(drop=True)


def build_dataset(paths=Paths()):
    df = load_data(paths)
    items = ["y1", "y2", "y3", "y4", "y5"]

    # 被解释变量：过度消费倾向
    df["OP"] = df[items].mean(axis=1)
    df["ZOP"] = zscore(df["OP"])
    df["OPsum"] = df[items].sum(axis=1)
    for i, y in enumerate(items, 1):
        df[f"zy{i}"] = zscore(df[y])

    # 核心解释变量：数字金融使用指数（四维度等权平均）
    df["pay_norm"] = (df["pay_share"] - 1) / 3
    df["creditfreq_norm"] = df["credit_freq"] / 2
    dims = ["pay_norm", "creditpay", "creditfreq_norm", "invest"]
    df["DFU"] = df[dims].mean(axis=1)
    df["ZDFU"] = zscore(df["DFU"])
    for new, old in zip(["zpay", "zcredit", "zfreq", "zinvest"], dims):
        df[new] = zscore(df[old])

    # 机制变量：金融素养
    df["SFL"] = df[["sfl_stock", "sfl_funds", "sfl_bonds", "sfl_credits"]].mean(axis=1)
    df["OFL"] = df[["ofl1", "ofl2", "ofl3", "ofl4"]].mean(axis=1)
    df["ZSFL"] = zscore(df["SFL"])
    df["ZOFL"] = zscore(df["OFL"])
    df["FL"] = (df["ZSFL"] + df["ZOFL"]) / 2
    df["ZFL"] = zscore(df["FL"])

    # 父母平均受教育程度（数值越大学历越低）
    df["parentedu"] = df[["fatheredu", "motheredu"]].mean(axis=1)

    # 异质性分组变量
    df["econmajor"] = (df["major"] == 2).astype(int)
    df["urbanorigin"] = df["origin"].isin([1, 2]).astype(int)
    df["highcity"] = df["city"].isin([1, 2]).astype(int)
    df["highpedu"] = (df["parentedu"] <= df["parentedu"].mean()).astype(int)
    df["highle"] = df["le"].isin([3, 4]).astype(int)
    return df
