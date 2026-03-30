# VEROQ Chat

[![License](https://img.shields.io/badge/license-MIT-2EE89A)](LICENSE)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-2EE89A)](https://typescriptlang.org)
[![VEROQ](https://img.shields.io/badge/powered%20by-VEROQ-2EE89A)](https://veroq.ai)

Interactive chat interface for financial intelligence. Ask questions, get streaming answers with evidence and trade signals.

## Quick Start

```bash
pip install veroq
export VEROQ_API_KEY=vq_live_xxx
python chat.py
```

## Example Output

```
VEROQ Chat — ask anything about markets
Type 'quit' to exit

You: How is NVDA doing?

VEROQ: NVDA is trading at $167.46, down 2.21%. RSI at 35.84 signals
oversold conditions. The 20-day SMA sits at $179.43, placing the stock
6.7% below trend. Sentiment has shifted bullish with a 1-day streak.
  Signal: HOLD (50/100)
  Try: NVDA competitors | NVDA earnings | Bull vs bear NVDA

You: verify NVIDIA beat Q4 earnings

VEROQ: SUPPORTED (85% confidence)
  Multiple sources confirm NVIDIA reported record Q4 revenue...
  Evidence: 5 sources
    [supports] Reuters
    [supports] Bloomberg
    [supports] CNBC
```

## Features

- Interactive REPL with streaming responses
- Automatic `/verify` detection for fact-checking
- Trade signals on every ticker query
- Follow-up suggestions
- Evidence chains on verification

## Links

- [VEROQ](https://veroq.ai) | [Python SDK](https://github.com/Veroq-api/veroq-python) | [Cookbook](https://github.com/Veroq-api/veroq-cookbook)