"""机制分析：数字金融使用与金融素养。"""
from ..config import CATS_M4
from ..stats_utils import full_table, ols


def run(df):
    models = {y: ols(df, y, ["ZDFU", "parentedu"], CATS_M4) for y in ["ZFL", "ZSFL", "ZOFL"]}
    return {"table": full_table(models, ["ZDFU"])}
