# Agent Horizon

给 AI Agent 工程师的每日雷达。引擎用 [Horizon](https://github.com/Thysrael/Horizon)，信息源和打分按 **coding agent / harness 架构** 收窄。

每天早上（北京时间约 7 点）GitHub Actions 会：

1. 抓 HN、RSS、Reddit、GitHub Release、OSSInsight、Google News，以及 GitHub / Hugging Face / X 热点
2. 去重，用 profile 打分；再按 [来源权威分层](docs/source-tiers.md) 上调官方源、压掉无一手链接的二手/社区稿
3. 生成中英双语日报，发布到 GitHub Pages

## 日报看什么

- **Harness / 架构**：Claude Code、Codex、OpenHands、Goose、Cline、Roo、Aider、Continue、SWE-agent、MCP、新 harness 设计
- **Agent 工程师该盯的**：框架、评测、工具协议、产品能力变化、可复核的论文
- **Release**：上面这些仓库的新版本

故意丢掉：消费级 ChatGPT 八卦、生图、融资传闻、纯提示词清单。少数派 / 小众软件 / V2EX Hot / Product Hunt / 爱范儿 / HN credits 会收 AI 羊毛，仍靠打分过滤。

## 本地跑一次

```bash
# 1. 拉 Horizon 引擎
REPO=$PWD
git clone https://github.com/Thysrael/Horizon.git /tmp/horizon
git -C /tmp/horizon checkout "$(sed -n 's/^ref=//p' data/horizon.lock)"
cp -R data profiles /tmp/horizon/
cp data/config.json /tmp/horizon/data/config.json
python3 patches/grok_reasoning_effort.py /tmp/horizon/src/ai/client.py
python3 patches/shanghai_digest_date.py /tmp/horizon/src/orchestrator.py

# 1b. 无官方 RSS 的源（Cursor changelog / Cognition / GitHub·HF·X 热点）
mkdir -p /tmp/scraped-feeds
python3 scripts/scrape_no_rss.py --out /tmp/scraped-feeds --print-items
python3 -m http.server 8766 --directory /tmp/scraped-feeds --bind 127.0.0.1 &

# 2. 密钥
cp .env.example /tmp/horizon/.env
# 填 OPENAI_API_KEY（当前模型 grok-4.6，reasoning_effort=xhigh，接口见 config.json 的 ai.base_url）
# X 热点搜索和 follow-list 都要 APIFY_TOKEN；没有则 x-hot.xml 为空，follow-list 也会跳过

# 3. 跑
cd /tmp/horizon
uv sync
export HORIZON_DIGEST_DATE=$(TZ=Asia/Shanghai date +%F) BASIC_DIGEST_DIR=/tmp/basic-digest GITHUB_OUTPUT=/dev/null
uv run python "$REPO/scripts/daily_digest.py" --hours 24
```

日报写在 Horizon 的 `data/summaries/`，并复制到 `docs/`。

## 测试

日报脚本依赖 Horizon 引擎。在本仓库根目录执行：

```bash
bash scripts/run_tests.sh
```

未设置 `HORIZON` 时，会把 `/tmp/horizon` 按 `data/horizon.lock` 里的 commit checkout（没有就 clone，已有旧 checkout 会切过去）。CI 和每周 canary 会设置 `HORIZON=`，指向已经准备好的树，脚本不会改它。用 pytest 收集 `scripts/` 和 `wechat/scripts/` 下全部测试；不要用 `python -m unittest`，会漏掉函数风格的用例。

推送到 main 或打开 PR 时，GitHub Actions 会跑同一条命令，再加上 ruff 和 actionlint（见 `.github/workflows/ci.yml`）。

## 上游 Horizon 版本

`data/horizon.lock` 钉住上游 Horizon 的 commit，每日任务和 CI 都按它 checkout。每周一的 `horizon-canary` 会拿上游最新代码跑一遍补丁和测试，失败时开（或更新）一条 issue。成功不会自动改锁；确认后手动升级：

```bash
bash scripts/bump_horizon.sh            # 锁到上游最新
bash scripts/bump_horizon.sh <commit>   # 或指定 commit
```

升级后先跑 `bash scripts/run_tests.sh`（不要设 `HORIZON=`，这样会测到新锁里的版本），再开 PR。

## GitHub 上每天跑

仓库里的 `.github/workflows/daily.yml` 会 checkout 本仓库 + Horizon，套上这份配置后跑，再把 `docs/` 推到 `gh-pages`。

在仓库 Settings → Secrets 中设置 `MAGPIE_API_KEY`。Actions 的模型和接口以 `data/config.github.json` 为准，当前使用 magpie 网关（https://magpie.yuseus.io/v1）上 opencode 渠道的 `opencode-go/deepseek-v4.1-flash`。

然后：

1. Settings → Pages → Source 选 `gh-pages` 分支
2. Actions 里手动跑一次 **Daily Agent Digest**，确认通了
3. 之后每天 UTC 23:00（北京时间次日 7:00）自动出报；23:30 再试一次（GitHub 可能因 main 空闲跳过定时，gh-pages 提交保不了 main）

采集到候选后，Actions 先用一条短稿检查评分接口。预检失败、评分全部无效或至少 5 条评分失败、全部入选项扩写失败时，任务会告警。如果当天尚无日报，且抓到了关注仓库的正式 Release，Pages 会在当天原地址展示中英「基础版 · AI 分析待补」。失败重跑会保留已有稿件，同一天的成功重跑会在原地址发布正式版。

## 改源

编辑 `data/config.json`（本地）和 `data/config.github.json`（Actions）。两边建议保持同源。

X follow-list 用 Horizon 自带 Apify 抓指定账号；X 热点是另一条搜索路径（`scripts/scrape_no_rss.py` → `x-hot.xml`），不是加账号。两者都要仓库 secret `APIFY_TOKEN`。Nitter / RSSHub 搜索源已经不可用。没有 token 时热点 feed 会写成空文件，不会让整次采集失败。

GitHub 热点不走 mshibanami `all.xml` 原饲料：那份 RSS 没有条目 `<pubDate>`，Horizon 会在 24h 窗口里整表丢掉。采集器先读 python / typescript / jupyter / all，用 agent/harness 关键词收窄，盖上当天日期，最多 20 条。OSSInsight 仍是第二条 GitHub 热榜（24h、关键词、`min_stars` 8、最多 15 条）。

Hugging Face 官方博客仍是 official。Daily Papers（最多 15）和 trending models（最多 10，跳过生图）是 community 热点。

另外补了一小撮程序员 RSS（Fowler / Pragmatic Engineer / Lobsters / GitHub Blog / Netflix / Meta Eng / Node / Python Insider / Apple ML / Last Week in AI / 阮一峰 / DeepSeek）。不是 Tidings 大表。Lobsters 经本地 feed 封顶 15 条。GitHub Changelog 太吵，没加。

中文小标题和用词见 [`profiles/STYLE.md`](profiles/STYLE.md)。

打分阈值在 `processing.profile_settings`（`config.json` 与 `config.github.json` 保持一致）：

- `harness-arch.threshold`：`5.0`
- `agent-engineer.threshold`：`5.5`
- `ai-daily.threshold`：`5.0`
- `ai-deals.threshold`：`4.5`

谁能留下，主要看来源权威，不靠再抬这些阈值。旋钮在 `data/source_tiers.json`，说明见 [`docs/source-tiers.md`](docs/source-tiers.md)：

- `official_boost`：官方 GitHub Release / 公司工程博客 `+0.5`
- `secondary_without_primary`：Google News、微信科技媒体等没有官方一手 URL 时，封顶 `5.5` 且默认直接丢弃
- `community_without_primary`：Reddit / X / HN 讨论同样；正文若链到官方 Release 或公司博客则不卡

## 许可

配置和 profile 属于本仓库。运行时引擎是 Horizon，[MIT](https://github.com/Thysrael/Horizon/blob/main/LICENSE)。


## 公众号

日报是原料。GitHub Actions 只出日报。成稿按 [wechat/STYLE.md](wechat/STYLE.md) 写，先给人看，再在固定 IP 的机器上推草稿箱。见 [wechat/README.md](wechat/README.md)。
