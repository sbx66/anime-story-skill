<p align="center">
  <img src="docs/banner.png" alt="anime-story：一句话想法，写成一整部番" width="100%">
</p>

<p align="center">
  <b>给 Claude 用的动漫剧情创作技能。</b><br>
  你说一句大白话，它写出世界观、角色、长相、分集、钩子、画风和第 1 集剧本。
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude-Skill-ff7a59" alt="Claude Skill">
  <img src="https://img.shields.io/badge/离线番剧索引-8919_部-2456a6" alt="离线番剧索引 8919 部">
  <img src="https://img.shields.io/badge/逐集统计-17589_集-6fb4e8" alt="逐集统计 17589 集">
  <img src="https://img.shields.io/badge/Python-只用标准库-2ba6a0" alt="Python 只用标准库">
  <a href="LICENSE"><img src="https://img.shields.io/badge/许可证-CC0_随便用-8a63d2" alt="许可证 CC0，随便用"></a>
</p>

<p align="center">
  <a href="#能做什么">能做什么</a> ·
  <a href="#怎么装">怎么装</a> ·
  <a href="#怎么用">怎么用</a> ·
  <a href="#会得到什么">会得到什么</a> ·
  <a href="#从几千部番里看到的">数据发现</a> ·
  <a href="#资料来源和授权">来源和授权</a>
</p>

---

## 能做什么

| | |
|---|---|
| 🎬 **从零编一部番** | 先用选择题问你想要什么，再给三个方向让你挑，然后把整套企划写完 |
| 🌏 **世界观** | 只改现实里的一件事，一路追问到故事自己冒出来 |
| 👥 **角色和长相** | 发色、发型、眼型给人什么第一印象，怎么反着用，几个主角怎么不撞脸 |
| 💧 **情绪** | 怎么铺、怎么爆、怎么拍；"哭不出来"时该查哪几条 |
| 🪝 **钩子** | 每集结尾让人想看下一集，靠的是人，不是硬塞反转 |
| 🎨 **画风** | 2D、三渲二、3D 怎么选，人物设定图写到画师能直接动手 |
| 🎸 **乐队番专册** | 乐队怎么组、怎么散，每首歌在剧情里干什么 |
| 🔍 **查撞梗、查漏洞** | 这题材挤不挤、谁写过；伏笔收没收、角色有没有凭空消失 |

它只写电视动画那种番，不写真人短剧和竖屏漫剧。画面部分是文字说明，不会直接出图。

## 怎么装

**网页版或桌面版 Claude**

1. 点本页右上方绿色的 **Code → Download ZIP**，下载后解压。
2. 把里面的 `anime-story` 文件夹单独压缩成一个 zip。
3. 在 Claude 设置里找到技能（Skills），上传这个 zip。

**Claude Code**

```bash
git clone https://github.com/sbx66/anime-story-skill.git
mkdir -p ~/.claude/skills
cp -r anime-story-skill/anime-story ~/.claude/skills/
```

只想在某个项目里用，就复制到那个项目的 `.claude/skills/` 下面。

## 怎么用

装好以后直接说话，不用记命令：

> 帮我编个动漫剧情

> 我要写个乐队番，现代生活，像 MyGO 那样揪心

> 我想写异世界开餐馆，这题材是不是烂大街了？

> 第 9 集朋友转学走了，写出来根本哭不出来，怎么改？

> 帮我设计四个主角的长相，别撞脸

不想回答问题，就加一句"直接写，别问我"。

```mermaid
flowchart LR
    A[一句话想法] --> B[选择题访谈]
    B --> C[定核心<br>过四关]
    C --> D[查同类番<br>防撞梗]
    D --> E[写世界观<br>角色 分集]
    E --> F[定画风<br>和人物长相]
    F --> G[第 1 集剧本]
    G --> H[检查漏洞<br>并改好]
```

## 会得到什么

一个以作品名命名的文件夹：

```text
你的作品名/
├── 00-企划案.md          一页看懂这部番
├── 01-世界观.md
├── 02-力量体系.md        有能力或竞技时才有
├── 03-角色.md
├── 04-分集构成.md        分集、情绪曲线、伏笔、秘密、钩子五张表
├── 05-画风与视觉.md
├── 06-人物设定图.md      全员外形表，中英文绘图描述
├── 07-乐队与歌曲.md      乐队、音乐题材才有
└── 剧本/
    └── 第01集.md
```

检查工具会把整季的情绪画出来，太平、太压抑都看得见：

```text
情绪曲线（上面是幸福，下面是难受）
  集   1  2  3  4  5  6  7  8  9 10 11 12
  +4               ●                    ●
  +3            ●        ●
  +2                           ●
  +1   ●                             ●
   0   -  ●  -  -  -  -  -  -  -  -  -  -
  -1                  ●
  -2         ●
  -3                        ●
  -5                              ●
```

<details>
<summary><b>自己运行这几个小工具</b></summary>

<br>

需要 Python 3。在本仓库的文件夹里运行：

```bash
python3 anime-story/scripts/trend.py 异世界 美食          # 这个组合挤不挤、谁写过（不用联网）
python3 anime-story/scripts/bgm_lookup.py 孤独摇滚        # 查番剧资料（要联网）
python3 anime-story/scripts/new_project.py "作品名" --episodes 13 --band
python3 anime-story/scripts/check_bible.py 作品名          # 检查漏洞
```

`trend.py` 的结果是这样的：

```text
「异世界 + 美食」共 8 部，最近五年（2022–2026）6 部 → 有人写过，空间不小
评分比同年平均高 0.30 分；7.5 分以上占 12%（样本少，只当参考）
```

</details>

## 从几千部番里看到的

- **2025 年以后，每四部电视番就有一部异世界。** 历年的异世界番，评分平均比同年的番低 0.44 分。
- **"第 3 集必有大反转"看不出普遍规律。** 1457 部单季番里，第 3 集没有事件高峰。
- **旅行多在第 6–8 集，节日和大活动多在第 8–11 集，** 真相多在第 10–11 集揭开。
- **放了什么事件，分不出好坏。** 现实题材的高分番和低分番，都有文化祭、旅行和比赛。
- **白发多半神秘，粉发多半吵闹，双马尾多半傲娇。** 知道惯例，才好反着用。

这些数字说的是别人常怎么做，适合拿来避坑，不保证会火。完整结论和统计办法见 [`data-findings.md`](anime-story/references/data-findings.md) 和 [`appearance.md`](anime-story/references/appearance.md)。

## 仓库里有什么

```text
anime-story/          技能本体，安装时只需要这个文件夹
├── SKILL.md          总流程
├── references/       各本手册：情绪、长相、钩子、世界观、分集……
├── assets/           作品文件夹的模板
└── scripts/          查撞梗、建文件夹、查漏洞的小工具和离线索引
docs/                 本页用的图片
LICENSE               许可证（CC0 1.0）
```

## 资料来源和授权

**随便用。** 本项目按 [CC0 1.0](LICENSE) 放进公有领域：可以改、可以商用、可以再发布，不用署名，也不用问我。用它写出来的故事，这个项目不主张任何权利。

唯一的例外是番剧索引 `anime-story/scripts/anime_index.tsv.gz`，它整理自 Bangumi，要沿用原来的 CC BY-SA 3.0：再发布时注明来源，并用同样的授权。不想管这条，删掉这个文件就行，只有 `trend.py` 会用不了。

- **番剧数据**：来自 [Bangumi 番组计划](https://bgm.tv) 2026 年 12 月 29 日的[公开导出](https://github.com/bangumi/Archive)。离线索引 `anime_index.tsv.gz` 由它整理而来，只有名称、年月、集数、评分和标签，按 [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.zh-hans) 提供。
- **外形和性格统计**：来自 [VNDB](https://vndb.org/d14) 的公开数据（ODbL），是视觉小说角色，和番剧相通但不完全一样。
- **标签补充**：[AniList](https://anilist.co) 人气前 2000 的电视番，只保留了汇总结果。
- **创作方法**：参考了多位编剧、导演的访谈和评论，哪些读过原文、哪些只看过摘要，都写在 [`sources.md`](anime-story/references/sources.md)。

文中提到的番剧名称和角色归各自的版权方所有，本项目和它们没有关系。技能会借鉴结构和手法，不搬运别人的人物和剧情。
