"""命令行入口：python main.py [--demo] [--data-dir DIR] [--output-dir DIR]"""
import argparse
import sys
import warnings
from pathlib import Path

from .config import DEFAULT_DATA_DIR, DEFAULT_OUTPUT_DIR, ROOT, Paths

DEMO_DATA_DIR = ROOT / "demo" / "data"
DEMO_OUTPUT_DIR = ROOT / "demo" / "output"


def parse_args(argv=None):
    p = argparse.ArgumentParser(
        prog="dfocp", description="数字金融使用与大学生过度消费倾向：一键运行全部实证分析。")
    p.add_argument("--demo", action="store_true",
                   help="使用随机生成的模拟数据运行（结果写入 demo/output，不覆盖论文结果）")
    p.add_argument("--data-dir", type=Path, help=f"数据目录（默认 {DEFAULT_DATA_DIR.relative_to(ROOT)}/）")
    p.add_argument("--output-dir", type=Path, help=f"输出目录（默认 {DEFAULT_OUTPUT_DIR.relative_to(ROOT)}/）")
    p.add_argument("--seed", type=int, default=2024, help="模拟数据随机种子（仅 --demo 时有效）")
    return p.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.demo:
        from .synthetic import write_synthetic
        data_dir = write_synthetic(args.data_dir or DEMO_DATA_DIR, seed=args.seed)
        output_dir = args.output_dir or DEMO_OUTPUT_DIR
        print(f"[demo] 已生成模拟数据：{data_dir}")
    else:
        data_dir = args.data_dir or DEFAULT_DATA_DIR
        output_dir = args.output_dir or DEFAULT_OUTPUT_DIR
    paths = Paths(data_dir=data_dir, output_dir=output_dir)

    from .pipeline import run
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Glyph .* missing from font")
        try:
            tables = run(paths)
        except FileNotFoundError as e:
            sys.exit(f"错误：{e}")
    print(f"分析完成：共 {len(tables)} 张表格")
    print(f"  PDF   → {paths.pdf_file}")
    print(f"  Excel → {paths.xlsx_file}")
    print(f"  图形  → {paths.fig_dir}")


if __name__ == "__main__":
    main()
