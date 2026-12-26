"""List the local catalog or draft matched, copyable prompts for the same scene."""
import argparse
import csv
from pathlib import Path


def load_catalog():
    path = Path(__file__).resolve().parents[1] / "references" / "styles.tsv"
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def key(s):
    return "".join(s.split()).casefold()


def main():
    cli = argparse.ArgumentParser(description="按《画风志》的编号、名称或简称写生图提示词初稿。")
    cli.add_argument("--list", action="store_true", help="显示画风和适合题材")
    cli.add_argument("scene", nargs="?", help="要画的主体、动作和构图")
    cli.add_argument("styles", nargs="*", help="例如 201 111 或 孔版撞色 剪纸拼贴")
    args = cli.parse_args()
    rows = load_catalog()
    if args.list:
        for row in rows:
            print(row["编号"], row["图鉴名称"], row["简称"].split("|")[0], row["适合题材"])
        return
    if not args.scene or not args.scene.strip() or not args.styles:
        cli.error("请提供场景和至少一种画风，可用 --list 查看。")
    lookup = {}
    for row in rows:
        for label in [row["编号"], row["图鉴名称"], *row["简称"].split("|")]:
            lookup[key(label)] = row
    unknown = [s for s in args.styles if key(s) not in lookup]
    if unknown:
        cli.error("未找到画风 " + "、".join(unknown) + "，请用 --list 核对。")
    scene = args.scene.strip().rstrip("。.")
    for style in args.styles:
        r = lookup[key(style)]
        print(r["编号"], r["图鉴名称"])
        print(scene + "。" + r["画面特征"] + "。\n")


if __name__ == "__main__":
    main()
