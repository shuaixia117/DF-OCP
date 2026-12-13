"""绘图字体与样式。"""
import matplotlib
from matplotlib import font_manager

from .config import FONTS


def setup():
    """使用无界面后端，并选用已安装的第一个中文字体。"""
    matplotlib.use("Agg")
    installed = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in FONTS if f in installed), "sans-serif")
    matplotlib.rcParams.update({
        "font.family": font,
        "axes.unicode_minus": False,
        "pdf.fonttype": 42,
        "axes.spines.top": False,
    })
    return font
