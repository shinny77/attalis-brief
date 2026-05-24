# Attalis Daily Brief

A self-updating finance briefing dashboard for Attalis Capital. Pulls real-time news from AFR, Bloomberg, Reuters, Capital Brief, WSJ, FT and more via Claude API with web search.

## Features

- **Daily & Weekly modes** — toggle between yesterday's stories and a full week digest
- **Click-to-expand stories** — headline + brief visible, full analysis on tap
- **Real article links** — every story links to the original source
- **Attalis Angle** — PE-relevant commentary on deals that matter
- **Market ticker** — ASX 200, S&P 500, AUD/USD, 10Y AGB, BTC, Iron Ore
- **Section filtering** — M&A, PE, Markets, IPO, Tech, Australia, People, Venture
- **Editorial design** — Bloomberg Terminal-inspired dark theme

## How it works

The page calls the Claude API (Sonnet) with web search on load. Claude searches real news sources, compiles stories into structured JSON, and the page renders them. Hit **Refresh** to pull the latest.
