---
name: rss-for-no-feed-sites
description: 给没有原生 RSS 的网站自动生成 RSS，用一个不公开的固定链接订阅。架构：私有 GitHub 仓库放抓取脚本 gen.py 和工作流，GitHub Actions 每 6 小时抓网页生成 feed.xml，经 PAT（仅 gist 权限）覆盖写入 secret gist，订阅地址用不带版本号的 raw 链接。免费、不在公开主页显示。当用户发来一个网站链接说「这个站没有 RSS，我要订阅」「帮我把这个博客做成 RSS」「生成一个 RSS 链接给我订」时使用。
triggers:
  - 这个网站没有 RSS，帮我生成一个订阅链接
  - 把这个博客做成 RSS 我要订
  - 有没有办法给这个站返回一个 RSS 链接
---

> 前置检查实例：某作者站本身无 RSS，但文章实际发在 Substack，原生 feed 现成可用，无需自建。先查原生源。

# 无 RSS 站点生成 RSS（私有仓库 + Secret Gist）

目标：给一个没有原生 RSS 的网站（例：Hexo 博客 vampireachao.github.io）自动生成 RSS，并用一个不公开的固定链接订阅。要求：免费、不在公开主页显示。

## 硬规则（违反即返工）

1. **先查原生源，都没有才自建**：动手前先查三处——① 站点页面里的 feed 声明（`<link rel="alternate" type="application/rss+xml">`）；② 常见路径 `/feed`、`/rss`、`/feed.xml`、`/rss.xml`、`/atom.xml`、`/index.xml`；③ 作者在其他平台的原生源（Substack、Medium、公众号转 RSS 服务等，如 georgemack.com 的文章实际在 Substack essays.highagency.com，`/feed` 现成）。任一处有可用原生源就直接给链接，不自建。
2. **令牌只放 Actions Secrets**：PAT 只勾 `gist` 权限，只填仓库 Settings → Secrets and variables → Actions 的 `GIST_TOKEN`；绝不写进代码、gist 或日志，也不要用户在聊天里发令牌原文。
3. **仓库保持私有，gist 保持 secret**。
4. **推送前先给用户看本地运行结果**（条目数、标题、日期），确认后再 push。
5. **secret gist 是「不列出」不是加密**：知道 raw 链接的人都能看，订阅链接本质是 bearer 链接。只用于公开内容的 RSS，绝不拿它装私密内容；交付时向用户说明这一点。
6. **多站点并行时用仓库变量区分 Gist ID**：单站点可自动找含 `feed.xml` 的 secret gist；一旦有多个此类 gist，自动查找会抓到第一个、写错源。此时把 Gist ID 写进仓库变量（如 `GIST_ID`，Settings → Secrets and variables → Actions → Variables），工作流直接用变量，不再自动查找。

## 选型：本方案 vs 公开仓 + Pages

- **本方案（私有仓 + secret gist）**：只自己订、不想在公开主页显示时用。免费、隐蔽，代价是要维护一个 PAT（classic 可选 No expiration 永久有效，见下）。
- **公开仓 + GitHub Pages**（如播客替代源这类公开内容）：内容本身公开、要多设备/多客户端抓取、不在意公开时用。无令牌维护，但仓库和 feed 链接全公开。
- 为什么本方案不用 Pages：私有仓库的 Pages 需要付费，公开仓库又会出现在主页。Secret gist 免费且不列出。

## 架构

1. **私有 GitHub 仓库**：放抓取脚本 `gen.py` 和工作流 `.github/workflows/feed.yml`。
2. **GitHub Actions**：每 6 小时运行一次（也可手动触发），抓网页→生成 `feed.xml`。
3. **Secret Gist**：用 GitHub API 把 `feed.xml` 覆盖写入一个 secret gist。
4. **订阅地址**：用不带版本号的 raw 链接，始终指向最新版：
   `https://gist.githubusercontent.com/<用户名>/<GIST_ID>/raw/feed.xml`

## 一次性准备（用户做）

1. 建私有仓库，如 `<用户名>/<站点>-rss`。
2. 在 gist.github.com 建一个 **secret** gist，文件名必须是 `feed.xml`，内容随便写一行占位。
3. 生成 Personal Access Token（classic），只勾 `gist` 权限；Expiration 可选 **No expiration** 永久有效（只有 gist 权限，泄露风险小），介意可选一年、到期重填 Secrets。
4. 在仓库 Settings → Secrets and variables → Actions 新建密钥 `GIST_TOKEN`，填入该 PAT。令牌只放这里，不写进代码或 gist。
5. （多站点并行时）同页 Variables 新建 `GIST_ID`，填该站对应 gist 的 ID（见硬规则 6）。

注意：某些 GitHub App 集成没有建仓与 workflows 权限，建仓和 workflow 文件可能需用户在浏览器里操作或授权；脚本文件可由 Agent 推送。

## 步骤一：写抓取脚本 gen.py

先在浏览器或 curl 里看目标站 HTML，找出每篇文章的标题、链接、时间、摘要所在的元素。只用 Python 标准库，就不用装依赖。示例（Hexo Butterfly 主题）：

```python
#!/usr/bin/env python3
import html, re, urllib.request
from datetime import datetime, timezone, timedelta
from email.utils import format_datetime
from xml.sax.saxutils import escape

BASE = "https://vampireachao.github.io"
CST = timezone(timedelta(hours=8))
PAGES = 2  # 首页 + /page/2/ ≈ 20 篇

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 rss-gen"})
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8")

items, seen = [], set()
for n in range(1, PAGES + 1):
    url = BASE + "/" if n == 1 else f"{BASE}/page/{n}/"
    try:
        h = fetch(url)
    except Exception:
        break
    for block in h.split('class="recent-post-item"')[1:]:
        m = re.search(r'class="article-title" href="([^"]+)" title="([^"]*)"', block)
        d = re.search(r'title="发表于 (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)"', block)
        c = re.search(r'<div class="content">(.*?)</div>', block, re.S)
        if not m or m.group(1) in seen:
            continue
        seen.add(m.group(1))
        link = BASE + m.group(1)
        dt = datetime.strptime(d.group(1), "%Y-%m-%d %H:%M:%S").replace(tzinfo=CST) if d else datetime.now(CST)
        desc = html.unescape(re.sub(r"<[^>]+>", "", c.group(1))).strip() if c else ""
        items.append((html.unescape(m.group(2)), link, dt, desc))

items.sort(key=lambda x: x[2], reverse=True)
out = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0"><channel>',
       '<title>阿超</title>', f'<link>{BASE}/</link>',
       '<description>非官方 RSS</description>', '<language>zh-CN</language>',
       f'<lastBuildDate>{format_datetime(datetime.now(timezone.utc))}</lastBuildDate>']
for t, l, dt, desc in items:
    out.append(f'<item><title>{escape(t)}</title><link>{escape(l)}</link>'
               f'<guid isPermaLink="true">{escape(l)}</guid>'
               f'<pubDate>{format_datetime(dt)}</pubDate>'
               f'<description>{escape(desc)}</description></item>')
out.append('</channel></rss>')
open("feed.xml", "w", encoding="utf-8").write("\n".join(out))
print(f"{len(items)} items")
```

要点：guid 用文章链接（阅读器靠它去重）；pubDate 用 RFC 822 格式并带时区；所有文本都要 XML 转义。本地先运行一次，确认条目数、标题、日期都对，给用户看过再推送（硬规则 4）。

## 步骤二：工作流 .github/workflows/feed.yml

单站点版：自动找到账号下含 `feed.xml` 的 secret gist 并覆盖，代码里不用写死 Gist ID：

```yaml
name: build-feed
on:
  schedule:
    - cron: "17 */6 * * *"   # 每 6 小时（UTC）
  workflow_dispatch:
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 gen.py
      - name: Update secret gist
        env:
          GH_TOKEN: ${{ secrets.GIST_TOKEN }}
        run: |
          python3 - <<'PY'
          import json, os, urllib.request
          H = {"Authorization": f"Bearer {os.environ['GH_TOKEN']}", "Accept": "application/vnd.github+json"}
          gists = json.load(urllib.request.urlopen(urllib.request.Request("https://api.github.com/gists?per_page=100", headers=H)))
          gid = next(g["id"] for g in gists if "feed.xml" in g["files"] and not g["public"])
          body = json.dumps({"files": {"feed.xml": {"content": open("feed.xml", encoding="utf-8").read()}}}).encode()
          urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/gists/{gid}", data=body, method="PATCH", headers=H))
          print("Subscribe URL: https://gist.githubusercontent.com/" + gists[0]["owner"]["login"] + f"/{gid}/raw/feed.xml")
          PY
```

多站点版（硬规则 6）：仓库变量里设 `GIST_ID`，把上面自动查找那行换成直接读变量：

```yaml
        env:
          GH_TOKEN: ${{ secrets.GIST_TOKEN }}
          GIST_ID: ${{ vars.GIST_ID }}
```
```python
          gid = os.environ["GIST_ID"]
```

cron 分钟数避开整点，减少 GitHub 排队延迟。

## 步骤三：上线与验证

1. 推送两个文件到私有仓库。
2. Actions 页面手动 Run workflow，确认成功，日志里会打印订阅地址。
3. 打开 raw 链接，确认是合法 XML、条目数正确。
4. 把 raw 链接加到 RSS 阅读器（如 Inoreader）。

## 已知局限

- 更新有最多约 6 小时延迟；raw 链接还有几分钟 CDN 缓存，阅读器看到新内容可能再晚一些。
- 摘要是首页上的截断文字，不是全文。
- 网站改主题/HTML 结构后正则会失效，脚本输出 0 items 时应检查。
- 60 天无活动停用定时任务的规则只针对**公开仓库**（GitHub 官方文档原文 "In a public repository..."）；本方案用私有仓，不受此规则影响，**不需要保活提交**。反之公开仓才适用；若它持续有新提交，活动不断，风险低。
- PAT 若选了过期时间，到期后更新 `GIST_TOKEN`；选 No expiration 则无此维护点。
- secret gist 不列出≠加密，链接泄露即可被看（硬规则 5）。
