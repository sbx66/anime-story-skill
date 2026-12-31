#!/usr/bin/env python3
"""离线查：这个题材、这种组合挤不挤，前人写得怎么样。不用联网，只用标准库。

  trend.py 异世界 美食            同时带这两个标签的番有多少、近几年多不多、评价如何
  trend.py 乐队 --without 偶像    排除某个标签
  trend.py --name 孤独摇滚        按作品名找

数据是 Bangumi 番组计划 2026-12-29 导出的动画条目（50 人以上评分），以 CC BY-SA 协议提供。
只有名称、年月、集数、评分、标签，没有剧情简介。要看剧情用 bgm_lookup.py。
"""
import argparse
import collections
import gzip
import statistics
import sys
from pathlib import Path

# 同一个意思、网友常用的不同标签
ALIAS = {"机甲": ["机甲", "机战", "萝卜"], "机战": ["机战", "萝卜"], "美食": ["美食", "料理"], "推理": ["推理", "侦探"], "转生": ["转生", "穿越"]}
CUTOFF = 2026  # 数据导出的年份，少数预告中的作品日期更晚
DATA = Path(__file__).resolve().parent / "anime_index.tsv.gz"


def load():
    try:
        with gzip.open(DATA, "rt", encoding="utf-8") as f:
            head = next(f).rstrip("\n").split("\t")
            rows = [dict(zip(head, line.rstrip("\n").split("\t"))) for line in f]
    except (OSError, StopIteration, EOFError) as e:
        sys.exit(f"读不了离线数据 {DATA.name}（{e}）。改用 bgm_lookup.py 或联网搜索。")
    for r in rows:
        r["年"], r["分"], r["人数"] = int(r["年月"][:4]), float(r["评分"]), int(r["评分人数"])
        r["签"] = r["标签"].split(",") if r["标签"] else []
        r["题"] = r["中文名"] or r["原名"]
    return rows


def hit(row, word):
    """两个字以上允许包含：查「乐队」也算上「乐队题材」。"""
    return any(w == t or (len(w) > 1 and w in t) for w in ALIAS.get(word, [word]) for t in row["签"])


def line(r):
    eps = f"{r['集数']}集" if r["集数"] else "集数不详"
    return f"  [{r['id']}] {r['题']}  {r['年']}  {r['形式']}  {eps}  {r['评分']}分/{r['人数']}人  {'、'.join(r['签'][:7])}"


def main():
    p = argparse.ArgumentParser(description="离线查题材挤不挤")
    p.add_argument("tags", nargs="*", help="标签，写几个就要同时满足几个")
    p.add_argument("--without", action="append", default=[], help="排除的标签")
    p.add_argument("--name", help="按作品名找")
    p.add_argument("--all", action="store_true", help="连剧场版、网络动画、OVA 一起算，默认只算电视番")
    p.add_argument("--limit", type=int, default=6, help="每组列几部，默认 6")
    a = p.parse_args()
    if not a.tags and not a.name:
        p.error("给一两个标签，或 --name 作品名")
    rows = load()
    last = CUTOFF
    if a.name:
        k = a.name.lower()
        found = [r for r in rows if k in r["中文名"].lower() or k in r["原名"].lower()]
        print("\n".join(line(r) for r in found[: a.limit]) or "没找到。换个更短的词或日文原名。")
        return

    pool = rows if a.all else [r for r in rows if r["形式"] == "TV"]
    got = [r for r in pool if all(hit(r, t) for t in a.tags) and not any(hit(r, t) for t in a.without)]
    title = " + ".join(a.tags) + "".join(f" − {t}" for t in a.without)
    if not got:
        print(f"「{title}」：一部都没查到。可能真的少有人写，也可能标签叫法不同，先换个说法再查。")
        return
    year = collections.defaultdict(list)
    for r in pool:
        year[r["年"]].append(r["分"])
    diff = statistics.mean(r["分"] - statistics.mean(year[r["年"]]) for r in got)
    recent = [r for r in got if r["年"] > last - 5]
    n = len(recent)
    level = "很挤，得有一眼看得出的不同" if n >= 40 else "常见，要说清哪里不一样" if n >= 12 else "有人写过，空间不小" if n >= 3 else "近几年少见"
    print(f"「{title}」共 {len(got)} 部，最近五年（{last - 4}–{last}）{n} 部 → {level}")
    print(f"评分比同年平均{'高' if diff >= 0 else '低'} {abs(diff):.2f} 分；7.5 分以上占 {sum(r['分'] >= 7.5 for r in got) / len(got):.0%}"
          + ("（样本少，只当参考）" if len(got) < 20 else ""))
    print("\n看的人最多：")
    print("\n".join(line(r) for r in sorted(got, key=lambda r: -r["人数"])[: a.limit]))
    good = [r for r in got if r["人数"] >= 300] or got
    print("\n评分最高：")
    print("\n".join(line(r) for r in sorted(good, key=lambda r: -r["分"])[: a.limit]))
    if n:
        print("\n最近五年的（最容易撞的就是这些）：")
        print("\n".join(line(r) for r in sorted(recent, key=lambda r: -r["人数"])[: a.limit]))
    print("\n评分高不等于题材好，也可能只是好团队爱做。用它看挤不挤，别用它选题。")


if __name__ == "__main__":
    try:
        main()
        sys.stdout.flush()
    except BrokenPipeError:  # 输出被 head 之类截断
        sys.stderr.close()
