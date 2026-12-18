# Action-Root Sourcing

[中文 README](README.md)

> Turn a concrete scene—its real actions, objects, and constraints—into an auditable action table, canonical action roots, and candidate product keywords.
> **v0.1.0 Research Preview**. Candidates are not validated products, and this is not market validation.

## What it does

Instead of starting from product names or trend lists, this skill starts from what people actually do:

**scene → sub-scenes/branches → action table → canonical action roots → candidate product keywords → discard list → evidence/local verification → adversarial review**

Use it to break down a person's workday, an event, an object lifecycle, a place/system, or a cross-industry/country/humanities coverage question into traceable action roots and candidate keywords.

## What it is not

- Not a “winning product” predictor. Candidate keywords are search/concept terms, not validated products, demand, or sales.
- Not market validation. Without data, prices, supply, demand, sales ranks, or competition are not invented.
- Not a cultural encyclopedia. It does not turn nationality into personality or invent local language, law, religion, or custom.
- No automatic listing, ordering, payment, or professional legal/safety advice.

## See it

- [A Malaysian loader's day](examples/malaysian-loader-day.html) — 33 actions, 30 roots, one primary candidate per root.
- [A Mexican family's night visit for Día de Muertos](examples/01-mexico-dia-de-muertos-grave.html) — 27 actions, 20 roots; direct prompt objects are separated from derived candidates.

Both pages are simulations, not observations of a real person or family.

## Quick start

After installation, give a concrete scene:

```text
一个马来西亚装卸工的一天
```

Or narrow the scope:

```text
只输出动作长表和动作词根，不要产品词：周末洗车
```

```text
给每个动作词根配一个最相关产品词；不能配实物的就标软件/流程/无实物，不要硬凑。
```

Missing platform, market, budget, or product name does not block the action layer.

## Install

Copy the `action-root-sourcing/` folder into your agent's skills directory, for example:

```text
~/.agents/skills/action-root-sourcing
~/.claude/skills/action-root-sourcing
```

Reload/restart the agent if it rescans skills on startup. See [docs/INSTALL.md](docs/INSTALL.md) for Windows paths, compatibility notes, and troubleshooting.

## Output

Default: compact, readable Markdown with the required action/root/evidence tables. Optional: self-contained HTML, JSON for structural linting, or action-only mode. If the user asks for “one product keyword per root,” every root gets one primary candidate—but it must be typed as physical, software, service, process, or no-purchase; physical products are never forced.

See [docs/OUTPUT_CONTRACT.md](docs/OUTPUT_CONTRACT.md) (Chinese).

## Validation status

- P0 action-root expansion: 37 selected scenes / 19 domains / 1,951 source actions; 32 mapped; **30 accepted by an internal independent AI arbiter**, 2 not accepted, 5 selected scenes unmapped.
- The 30 accepted items are action-layer/source-row regression samples, not full scene probes, and not proof for all 85 scenes or 4,169 source actions.
- Not validated: real market prices/supply/sales/search volume, local-language terms, real worker/family interviews, cross-model stability, external human review.

See [docs/EVALUATION.md](docs/EVALUATION.md), [docs/PUBLIC_SCOPE.md](docs/PUBLIC_SCOPE.md), and the [evaluation packet](evals/README.md).

## Ethics and license

See [docs/ETHICS.md](docs/ETHICS.md). Original code, scripts, templates, and documentation are licensed under the Apache License, Version 2.0; third-party data retains its own terms. See [LICENSE](LICENSE), [NOTICE.md](NOTICE.md), and [references/country-data-NOTICE.md](references/country-data-NOTICE.md).

Version **0.1.0** (2026-12-18).
