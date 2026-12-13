"""一键运行全部分析（无需安装本项目）。

    python main.py            # 使用 data/ 下的真实数据
    python main.py --demo     # 使用模拟数据演示
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from dfocp.cli import main  # noqa: E402

if __name__ == "__main__":
    main()
