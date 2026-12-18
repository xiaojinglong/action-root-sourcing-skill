# Maintainer development notes

This is the maintainer-facing development guide. The public skill pack contains
the method, docs, scripts, examples, and evals; the full maintainer repository
also contains the internal regression/corpus assets.

In an authoring environment, the source directory may be linked into an agent's
skills directory (for example `~/.agents/skills/action-root-sourcing`). On
Windows this can be a directory junction, so edits in the source directory are
visible to the skill loader.

## Layout

- `SKILL.md` — agent entrypoint, modules and boundaries.
- `references/` — method references, vocabulary, schema, coverage, SOP,
  adversarial review, regression evidence, market corpus and market evidence.
- `scripts/` — scenario/coverage/action-root linters and report renderer.
- `assets/` — sourcing-report, coverage-report and programmer-day templates.
- `examples/` — public HTML examples.
- `tests/` — regression tests (maintainer repo).

## Local verification

```powershell
python -m unittest discover -s tests -v
```

The original individual commands remain useful for diagnosis:

```powershell
python tests/test_skill_docs.py
python tests/test_content_architecture.py
python tests/test_action_root_spec.py
python tests/test_action_root_lint.py
python tests/test_p0_action_root_cases.py
python tests/test_p0_scene_library.py
python tests/test_country_regions.py
python tests/test_market_corpus.py
python tests/test_coverage_lint.py
python tests/test_coverage_report.py
python tests/test_scenario_lint.py
python references/market-corpus/validate_market_data.py
python references/market-corpus/test_market_data.py
python scripts/coverage_lint.py references/regression/coverage/candidate-coverage.json
python scripts/coverage_lint.py references/regression/coverage/natural-broad-coverage.json
python scripts/render_coverage_report.py references/regression/coverage/natural-broad-coverage.json --out references/regression/coverage/natural-broad-report.html --title "跨行业 × 国家/地区 × 人文社科广度探针" --date 2026-12-16
node references/regression/validate-corpus.cjs 1001
node references/regression/validate-audit.cjs
python scripts/build_public_release.py --out dist
```

## Change rules

- After changing skill rules, check `SKILL.md`, `references/`, `tests/`, and
  docs for consistency.
- Do not copy `选品Skill回归/10000场景` or `5000场景` raw directories into the
  repository; see `references/benchmarks.md`.
- Regression records are for evaluation and traceability, not a product
  recommendation library.
- Do not treat a city/market pilot as a national sample, and do not invent
  sales, ratings, or supplier data.
- Put new rules in the appropriate layer (scene/root/keyword/data/review); do
  not pile content back into `SKILL.md`.
