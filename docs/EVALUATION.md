# Evaluation and known limits

This page states what the v0.1.0 public preview does and does not establish.
It is deliberately narrower than “the skill works for all scenes”.

## What has been run and checked

- **P0 action-root expansion**
  - Source selection: 37 scenes across 19 domains from the 85-scene source
    library; 1,951 source actions were selected for the expansion.
  - Mapped: 32 scene fixtures.
  - Accepted by the internal red-team/arbiter process: 30.
  - Mapped but not accepted: 2.
  - Selected but not mapped: 5.
  - The 30 accepted items are action-layer/source-row regression samples
    (`mode=fragment`, not full scene probes). They are not a representative
    national/cultural sample.
- **Structural checks**
  - Action-root fixtures passed `python scripts/action_root_lint.py`.
  - The controlled vocabulary, output schema, coverage linter, scenario
    linter, market-corpus metadata tests, and regression documentation tests
    are present in the maintainer repository.
  - The maintainer source repository (not shipped in the public skill pack) has
    a Python unittest suite and Node audit/corpus validation commands; its CI
    workflow runs the maintainer checks.
  - On 2026-12-18, in that source repository, `python -m unittest discover -s
    tests -v` passed **216 tests** (including public-pack contract tests). The
    Node audit reported 1,136 raw / 1,136 audited / 1,108 admitted records; the
    standalone market-corpus test reported 32 tests passing.
- **Review process**
  - Scene/fixture proposals went through an internal red-team then a separate
    arbiter pass where recorded.
  - Reviews are AI-agent review artifacts in this repository, not an external
    human peer review or a representative user study.

## What is not validated

- Real market demand, price, supply, MOQ, sales, search volume, competition,
  seasonality, or conversion.
- Local-language search terms or local product names.
- Whether any particular real worker/family/community performs the simulated
  actions in this way.
- The 85-scene library and 4,169-action library are not fully covered by this
  preview; the 27-market corpus is a set of city-focused pilot scenes, not
  national samples.
- Cross-model stability, latency/cost, and human usability have not been
  evaluated as a public benchmark.
- Triggering and multi-model obedience have a protocol in
  [evals/README.md](../evals/README.md); treat any result from that packet as a
  new evaluation record, not as completed validation.

## Known failures and open gaps

- Two batch-13 v2 fixtures (moving-house and traffic-accident) remained
  **NOT ACCEPTED** by the arbiter because of unresolved cross-file root/phrase
  inconsistency (B13-CH-02 in the existing review record).
- Five selected scenes were left unmapped when the expansion target was closed
  at 30 accepted scenes.
- Some action entities are inferred from simulated rows; switching inference
  off would remove those roots. They are documented as `inferred`, not
  observed.
- The public release pack excludes source corpora whose redistribution rights
  have not been confirmed. A user with private market data must supply it and
  keep its provenance explicit.

## How to strengthen the evidence

1. Run the trigger/behavior packet in `evals/` across at least two models and
   record raw outputs.
2. Have external humans score a small sample for action validity and keyword
   usefulness.
3. Re-run a fixed set of scenes after rule changes and compare normalized root
   and keyword sets.
4. For any “market” claim, add actual sourced prices/supply/demand data and a
   dated verification record.

Do not present candidate keywords as validated products. The public output is a
top-of-funnel research artifact; later validation is a separate step.
