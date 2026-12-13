"""用模拟数据对整套流程做端到端冒烟测试。"""
import numpy as np
import pandas as pd
import pytest

from dfocp.config import Paths
from dfocp.data import build_dataset
from dfocp.pipeline import run
from dfocp.synthetic import make_synthetic, write_synthetic


@pytest.fixture(scope="module")
def paths(tmp_path_factory):
    root = tmp_path_factory.mktemp("dfocp")
    write_synthetic(root / "data", n=198, seed=7)
    return Paths(data_dir=root / "data", output_dir=root / "output")


def test_synthetic_schema():
    df, survey = make_synthetic(n=50, seed=1)
    for col in ["id", "gender", "grade", "major", "city", "origin", "single", "le",
                "pay_share", "creditpay", "credit_freq", "invest",
                *[f"y{k}" for k in range(1, 6)], *[f"ofl{k}" for k in range(1, 5)]]:
        assert col in df.columns
    assert df[[f"y{k}" for k in range(1, 6)]].isin(range(1, 6)).all().all()
    assert survey.shape[1] >= 18


def test_variable_construction(paths):
    df = build_dataset(paths)
    for z in ["ZOP", "ZDFU", "ZFL", "ZSFL", "ZOFL"]:
        assert df[z].mean() == pytest.approx(0, abs=1e-10)
        assert df[z].std() == pytest.approx(1)
    assert df["DFU"].between(0, 1).all()
    assert df["OPsum"].between(5, 25).all()
    np.testing.assert_allclose(df["OP"], df["OPsum"] / 5)


def test_full_pipeline(paths):
    tables = run(paths)
    assert len(tables) == 16
    assert paths.pdf_file.stat().st_size > 0
    assert len(list(paths.fig_dir.glob("*.png"))) == 5
    sheets = pd.read_excel(paths.xlsx_file, sheet_name=None)
    assert len(sheets) == 16
    # 模拟数据中植入了正向效应，基准回归应能识别出来
    base = sheets["表6-2"]
    assert base.iloc[0, 0] == "ZDFU"
    assert all(str(v).endswith("***") for v in base.iloc[0, 1:])


def test_missing_data_message(tmp_path):
    with pytest.raises(FileNotFoundError, match="--demo"):
        build_dataset(Paths(data_dir=tmp_path, output_dir=tmp_path / "out"))
