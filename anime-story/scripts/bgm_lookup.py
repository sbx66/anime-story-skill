#!/usr/bin/env python3
"""在 Bangumi 番组计划的公开接口里查番剧，用来找参考和防撞梗。只用标准库。

  bgm_lookup.py 孤独摇滚               按作品名搜
  bgm_lookup.py --tag 魔法少女 --tag 致郁   按标签找（同时满足），看的人多的在前
  bgm_lookup.py --id 9717 --episodes   看一部作品和它的分集
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request

API = "https://api.bgm.tv"
STAFF = re.compile(r"\s*(脚本|シナリオ|絵コンテ|コンテ|分镜|演出|作画監督|作画监督)\s*[：:/／・].*", re.S)


def call(path, body=None):
    req = urllib.request.Request(
        API + path,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"User-Agent": "anime-story-skill/1.0", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            sys.exit("没有找到这个编号的作品。")
        sys.exit(f"Bangumi 拒绝了请求（{e.code}）。改用联网搜索。")
    except (urllib.error.URLError, TimeoutError, ValueError) as e:
        sys.exit(f"连不上 Bangumi（{e}）。先用 trend.py 查离线数据，再联网搜索；都不行就凭已有知识写，并注明未核对。")


def clean(text, limit):
    text = STAFF.sub("", text or "")
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit] + ("…" if len(text) > limit else "")


def show(s, limit):
    name = s.get("name_cn") or s.get("name")
    score = (s.get("rating") or {}).get("score") or "无"
    tags = "、".join(t["name"] for t in (s.get("tags") or [])[:10])
    print(f"\n[{s['id']}] {name}  {(s.get('date') or '日期不详')[:7]}  评分 {score}  {s.get('eps') or '?'} 集")
    print(f"  标签：{tags or '无'}")
    print(f"  简介：{clean(s.get('summary'), limit) or '无'}")


def main():
    p = argparse.ArgumentParser(description="查番剧，找参考、防撞梗")
    p.add_argument("keyword", nargs="*", help="作品名")
    p.add_argument("--tag", action="append", default=[], help="标签，可写多个")
    p.add_argument("--id", type=int, help="作品编号")
    p.add_argument("--episodes", action="store_true", help="同时列出分集")
    p.add_argument("--limit", type=int, default=6, help="最多几部，默认 6")
    a = p.parse_args()

    if a.id:
        items = [call(f"/v0/subjects/{a.id}")]
    elif a.keyword or a.tag:
        flt = {"type": [2]}
        if a.tag:
            flt["tag"] = a.tag
        items = call(
            f"/v0/search/subjects?limit={max(1, min(a.limit, 20))}",
            {"keyword": " ".join(a.keyword), "sort": "match" if a.keyword else "heat", "filter": flt},
        ).get("data") or []
    else:
        p.error("给一个关键词、--tag 或 --id")

    if not items:
        print("没有搜到。换个更短的词，或改用 --tag。没搜到不等于没人写过。")
    elif a.keyword and not a.tag:
        print("（按作品名匹配。想找同题材的，用 --tag 更准，例如 --tag 乐队）")
    for s in items:
        show(s, 600 if a.id else 160)
        if a.episodes:
            eps = call(f"/v0/episodes?subject_id={s['id']}&type=0&limit=100")
            for e in eps.get("data") or []:
                print(f"  第{e['sort']}集 {e.get('name_cn') or e.get('name')}  {clean(e.get('desc'), 160)}")
            if (eps.get("total") or 0) > 100:
                print(f"  （共 {eps['total']} 集，只列前 100 集）")


if __name__ == "__main__":
    main()
