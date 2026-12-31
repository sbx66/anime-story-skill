#!/usr/bin/env python3
"""按模板建好一部作品的文件夹。只用标准库。

  new_project.py "作品名" [--episodes 13] [--power] [--band] [--dir 放在哪]
"""
import argparse
import re
import sys
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"
BAD = re.compile(r'[<>:"/\\|?*\x00-\x1f]')  # Windows 不允许出现在文件名里的字符


def expand(text, n):
    """把分集表、情绪曲线、钩子表里示范用的第 1 集那一行，铺成 n 行。"""
    out = []
    heading = ""
    for line in text.splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
        if heading in ("分集表", "情绪曲线", "钩子表") and line.startswith("| 1 |"):
            cells = line.count("|") - 2
            out += [line] + [f"| {i} |" + " 【】 |" * cells for i in range(2, n + 1)]
        else:
            out.append(line)
    return "\n".join(out) + "\n"


def main():
    p = argparse.ArgumentParser(description="新建作品文件夹")
    p.add_argument("title", help="作品名")
    p.add_argument("--episodes", type=int, default=12, help="总集数，默认 12")
    p.add_argument("--power", action="store_true", help="有能力体系")
    p.add_argument("--band", action="store_true", help="乐队、音乐题材")
    p.add_argument("--dir", default=".", help="放在哪个文件夹里，默认当前文件夹")
    a = p.parse_args()

    title = a.title.strip().strip("《》")
    folder = BAD.sub("", title).strip(" .")
    if not folder:
        sys.exit("作品名里没有能当文件夹名的字。")
    if not 1 <= a.episodes <= 200:
        sys.exit("集数要在 1 到 200 之间。")
    root = Path(a.dir).expanduser() / folder
    if root.exists():
        sys.exit(f"{root} 已经存在，没有动它。换个名字，或直接改里面的文件。")

    (root / "剧本").mkdir(parents=True)
    for f in sorted(ASSETS.glob("*.md")):
        if f.name.startswith("02-") and not a.power or f.name.startswith("07-") and not a.band:
            continue
        text = f.read_text("utf-8").replace("【作品名】", title)
        if f.name.startswith("04-"):
            text = expand(text.replace("**总集数**：12", f"**总集数**：{a.episodes}"), a.episodes)
        out = root / "剧本" / "第01集.md" if f.name.startswith("剧本-") else root / f.name
        out.write_text(text, "utf-8")
    print(f"已建好，共 {len(list(root.rglob('*.md')))} 个文件：{root.resolve()}")
    for f in sorted(root.rglob("*.md")):
        print("  ", f.relative_to(root))


if __name__ == "__main__":
    main()
