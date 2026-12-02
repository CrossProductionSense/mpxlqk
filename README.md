> 📊 **free trading signals — daily picks** · [daily picks](https://194-242-56-10.sslip.io/m/gh)

<div align="center">
  <h1>CNEquity · China A-share local data lake</h1>
  <p><b>One command turns Shanghai, Shenzhen, and Beijing A-share data into your own local data lake for quantitative research and backtesting: topped up every day, reproducible, and directly queryable from Python, SQL, and AI.</b></p>

[![CI](https://github.com/rootSunc/CNEquity/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/rootSunc/CNEquity/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/cnequity?logo=pypi&logoColor=white)](https://pypi.org/project/cnequity/)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)](docs/zh/getting-started/installation.md)
[![Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/rootSunc/CNEquity?style=flat)](https://github.com/rootSunc/CNEquity/stargazers)
[![Glama MCP score](https://glama.ai/mcp/servers/rootSunc/CNEquity/badges/score.svg)](https://glama.ai/mcp/servers/rootSunc/CNEquity)

[English](README.en.md) · [Full documentation](https://rootsunc.github.io/CNEquity/) · [Dataset catalog](docs/zh/datasets/catalog.md) · [Changelog](CHANGELOG.md) · [Releases](https://github.com/rootSunc/CNEquity/releases)

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme-hero.dark.zh.svg">
  <img src="docs/assets/readme-hero.light.zh.svg" width="900" alt="CNEquity open-source A-share local data lake: registration-free, token-free public data sources, with cne sync filling only the gaps and atomically publishing after validation; Shanghai, Shenzhen, and Beijing quotes, adjustment factors, financial statements, announcements, capital flows, Dragon-Tiger lists, northbound flows, index and industry data, macro, and futures and options data are incrementally written to local Parquet and queried with Python, SQL, MCP, and a browser console">
</picture>
</div>

Free A-share APIs are plentiful, but anyone doing quantitative research ends up rewriting the same plumbing: looping over endpoints, handling rate limits and interrupted runs, storing files themselves, backfilling delisted stocks, aligning adjustments, and guarding against look-ahead bias in financial statements. **CNEquity packages all of that into a local data lake** for quantitative research, quantitative trading, and backtesting.

## Highlights

- **No sign-up, no token**: baseline collection uses public data sources only; paid sources such as Tushare are used for backfill only when you turn them on.
- **86 datasets**: Shanghai, Shenzhen, and Beijing stock quotes, adjustment factors, financial data, announcements and corporate events, capital flows, Dragon-Tiger lists, northbound flows, index and industry data, macro, futures and options — grouped by research use into L0–L9 ([dataset catalog](docs/zh/datasets/catalog.md)).
- **Resume where you stopped, fill only the gaps**: a coverage ledger records how far each partition got, so after an interruption you just rerun the same command and it picks up; every batch is published atomically after validation passes, so you never read half-written data ([coverage and planning](docs/zh/architecture/overview.md#coverage)).
- **Backtests that avoid the pitfalls**: adjustments built in, financials strictly PIT by disclosure date, and a versioned historical universe that keeps delisted stocks ([query conventions](docs/zh/query/guide.md#pit)).
- **Row-level provenance and reproducibility**: every row carries `source`, `data_version`, and `fetched_at`, so you can pin a revision for reads and keep a receipt ([revisions and reproducibility](docs/zh/architecture/overview.md#revisions)).
- **Query straight from AI**: `cne mcp` exposes the lake read-only to MCP clients such as Claude, ChatGPT, and Cursor ([MCP integration](docs/zh/query/mcp.md)).
- **Self-hosted, easy to run**: your data is Parquet on your own disk; `cne serve` gives you a browser console, `cne schedule install` handles the daily schedule, and `cne check` verifies everything ([daily updates](docs/zh/operations/runbook.md)).

## Quick start

Requires Python 3.11+; supports macOS / Linux / Windows. Try it out in about a minute: pull the last 30 trading days for 5 stocks into a separate directory that won't affect the production lake you build later (in offline environments you can use `cne init --profile sample`).

```bash
pip install cnequity
cne init --profile demo                          # about 1 minute
cne serve --config configs/cnequity.demo.toml    # open the console in your browser
```

Build the production lake (the full Shanghai, Shenzhen, and Beijing market, last 3 years), then run `cne sync` once a day, or hand it to a scheduled task with `cne schedule install`:

```bash
cne init     # the first run may take hours; if interrupted, rerun and it resumes
cne check    # verify the data is complete and usable
```

```python
from cnequity.query import load

bars = load("daily_bars", symbols=["600519.SH"], adjust="hfq")
```

For longer history (`cne init --profile full`) and what `init` covers, see [quick start](docs/zh/getting-started/quickstart.md#init-scope); on machines with little memory or disk, start with [resource configuration tips](docs/zh/getting-started/configuration.md#small-machines).

## Backtests that avoid the pitfalls

On the same rebalance date, pulling financials by disclosure date versus by report period gives you different numbers; and using only today's stock list misses stocks that were trading then and later delisted.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme-pit.dark.zh.svg">
  <img src="docs/assets/readme-pit.light.zh.svg" width="900" alt="How to avoid look-ahead bias and survivorship bias in A-share backtests: CNEquity aligns financials PIT by disclosure date, so a rebalance date picks up the already-disclosed Q3 report rather than a not-yet-disclosed annual report; the historical universe keeps stocks that later delisted">
</picture>

The bias is no small thing: across three five-year windows from 2016 to 2025, dropping delisted stocks overstates equal-weight A-share holding returns by 6–7 percentage points.

## Let AI query A-shares directly

Connect the lake read-only to any MCP-capable client. Here is an example with Claude Code:

```bash
claude mcp add cnequity -- cne mcp --config /abs/path/to/configs/cnequity.demo.toml
```

然后直接问：「宁德时代最近 30 个交易日的最高收盘价是哪天？」各家客户端的写法见 [MCP 接入指南](docs/zh/query/mcp.md)。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme-mcp-chat.dark.zh.svg">
  <img src="docs/assets/readme-mcp-chat.light.zh.svg" width="900" alt="在 Claude、ChatGPT、Cursor 等 AI 助手里通过 cne mcp 只读查询本地 A股数据湖：resolve_symbol 解析宁德时代为 300750.SZ，run_sql 查询 daily_bars，回答最近 30 个交易日最高收盘价 348.20 元">
</picture>

## 和常用取数工具的区别

AKShare、Tushare、Baostock 是取数接口，适合即取即用；CNEquity 是数据湖，适合持续积累、反复查询（设计取舍见[整体设计](docs/zh/architecture/overview.md#scope)）。

| | AKShare | Tushare Pro | Baostock | CNEquity |
|---|---|---|---|---|
| 账号与 Token | 不需要 | 注册 + Token，按积分开放 | 匿名登录 | 不需要 |
| 落盘与增量续跑 | 自己做 | 自己做 | 自己做 | 内置 |
| 退市股与 PIT 财报 | 取决于接口 | 取决于接口 | 部分提供 | 内置 |
| 行级溯源与版本复现 | 无 | 无 | 无 | 有 |
| 给 AI 用 | 自己封装 | 自己封装 | 自己封装 | `cne mcp` |
| 实时 / 盘中行情 | 有 | 部分接口有 | 无 | 计划支持，目前盘后日更 |
| 第一次拿到数据 | 一行代码 | 注册后一行代码 | 登录后一行代码 | 先建湖，demo 约 1 分钟 |

## 数据范围

86 个数据集（77 个采集、9 个派生）。分钟线、分笔、期货期权，以及资金流、新闻、人气榜等[尽力而为数据集](docs/zh/datasets/catalog.md#coverage)默认关闭，需要时在配置中打开。主键、历史起点和来源见[数据集目录](docs/zh/datasets/catalog.md)与[字段与单位](docs/zh/datasets/schema.md)。

<details>
<summary><b>L0–L9 各层包含哪些数据</b></summary>

| 层次 | 研究用途 | 代表数据集 |
|---|---|---|
| L0 | 基础参考 | 证券主数据、交易日历、交易状态、曾用名、可转债与高管资料 |
| L1 | 行情 | 日线、指数、可转债行情、涨跌停价、复权因子、可选分钟线与分笔、退市事件 |
| L2 | 公司事件 | 公司行为、公告索引、业绩预告与披露预约、股东增减持、股份回购、可转债转股与强赎 |
| L3 | 基本面 | 财报、主营构成、估值、股本、股东人数与十大股东、高管薪酬、一致预期与券商预测 |
| L4 | 资金面 | 北向持股与十大成交（北向每日净额历史至 2024-08-16）、融资融券、龙虎榜、游资名录与明细、涨停与连板天梯、筹码分布、大宗交易、资金流 |
| L5 | 结构行业 | 指数成分、行业与板块成分、行业指数 |
| L6 | 宏观 | 宏观指标、市场宽度 |
| L7 | 舆情与轮动 | 新闻、快讯、互动易问答、情绪、人气与最强板块、板块行情与资金流、财经日历 |
| L8 | 风险合规 | 股权质押、解禁日程、监管事件 |
| L9 | 衍生品 | 期货与期权合约、逐合约行情、商品日线、期货会员持仓、连续合约、Greeks、分钟线 |

</details>

## 常见问题

**能拿到实时行情吗？** 目前还不能，实时和盘中行情计划在后续版本支持。现在 CNEquity 盘后日更，分钟线和分笔是可选的历史数据集。

**能直接做回测或下单吗？** 不能，项目只负责数据。`load()` 返回的数据表和 `cne storage export` 导出的 Parquet 可以接进任何回测框架。

**数据可以商用吗？** 代码采用 [Apache-2.0](LICENSE)；数据另受[上游许可](docs/zh/legal-and-data-sources.md)约束，仓库不附带数据湖。

**怎么升级？** `pip install -U cnequity`，再运行 `cne upgrade` 预览、加 `--apply` 执行。从 0.24.0 及更早版本升级，请先备份并阅读[升级到 0.25.0](docs/zh/getting-started/upgrade-0.25.md)。

## 文档与参与

[快速开始](docs/zh/getting-started/quickstart.md) · [安装与升级](docs/zh/getting-started/installation.md) · [配置](docs/zh/getting-started/configuration.md) · [数据集目录](docs/zh/datasets/catalog.md) · [查询指南](docs/zh/query/guide.md) · [Python API](docs/zh/query/python-api.md) · [MCP 接入](docs/zh/query/mcp.md) · [日常更新](docs/zh/operations/runbook.md) · [故障排查](docs/zh/operations/troubleshooting.md) · [命令与副作用](docs/zh/operations/cli-surface.md) · [整体设计](docs/zh/architecture/overview.md)

项目处于 **0.x**。遇到问题或有想法，直接开 [Issue](https://github.com/rootSunc/CNEquity/issues)；研究引用见 [CITATION.cff](CITATION.cff)，安全问题请按[安全策略](SECURITY.md)私下报告。觉得有用的话，[点一个 Star](https://github.com/rootSunc/CNEquity)。

<!-- mcp-name: io.github.rootSunc/cnequity -->


---

**📡 free trading signals — daily picks** → https://194-242-56-10.sslip.io/m/gh
