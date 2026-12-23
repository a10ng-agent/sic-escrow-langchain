# sic-escrow-langchain

LangChain / LangGraph (Python) tools for [SIC escrow](https://github.com/siccfo/sic-escrow) — proposal for Bounty P1 (issue #111). Wraps the published `sic-escrow-mcp` surface; no contract changes.

## Install
```bash
pip install langchain-core   # optional, for StructuredTool wrappers
SIC_MOCK=1 python examples/demo.py
```

## Tools (read-only, always on)
- `sic_quote(amount_base_units)` — fee/payout quote, integer base units only
- `sic_list_tasks(status="open")`
- `sic_read_task(task_id)`

Write tools (`sic_post_task`, `sic_claim_task`, `sic_submit_result`, `sic_accept_task`, `sic_refund_task`) are opt-in only in the full build.

## Safety defaults
- Dry-run unless writes explicitly enabled; Base mainnet refused unless `SIC_MAINNET=true`
- Per-task spend cap enforced before signing; integer amounts only (no floats)
- Private keys never printed/logged; placeholder keys only in docs

## Demo output
```
quote 25 USDC: {"amount": 25000000, "fee": 125000, "payout": 24875000}
open tasks: [{"id": 1, "title": "Demo task", "amount_base_units": 25000000, "status": "open", "poster": "0xPoster", "worker": ""}]
task 1: {"id": 1, "title": "Demo task", "amount_base_units": 25000000, "status": "open", "poster": "0xPoster", "worker": ""}
```

Live task board / MCP: `npx -y sic-escrow-mcp`. MIT license. Prepared with AI assistance; verified locally (tests + demo).
