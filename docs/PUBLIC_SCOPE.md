# Public scope and data handling

## Public v0.1 release contents

The public skill package is generated from the maintainer repository. It
contains:

- `SKILL.md` (public edition; same core method, without references to excluded
  internal datasets).
- `references/`: the core method documents plus the country/region index and
  its notices.
- `scripts/`: the action-root, scenario, and coverage linters plus the
  coverage report renderer.
- `assets/`: HTML report templates.
- `examples/`: two complete self-contained HTML scene-probe examples and their
  generator sources.
- `docs/`: installation, output contract, evaluation boundary, ethics, public
  scope, maintenance guide, release checklist.
- `evals/`: trigger/behavior evaluation cases, rubric, and running protocol.
- `README.md`, `README.en.md`, `LICENSE`, `NOTICE.md`, `VERSION`,
  `CHANGELOG.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`.

## Maintainer-only

These stay in the maintainer repository and are not part of the public pack:

- `references/market-corpus/` — source excerpts and structured pilot data for
  27 markets.
- `references/regression/` — P0 expansion fixtures, adversarial reports,
  arbiters, audit/dashboard data, and other internal QA material.
- `references/data-plan.md`, `references/market-evidence.md`,
  `references/benchmarks.md`, `references/AUDIT.md`.
- The full test suite and CI/config files that depend on these assets.
- External benchmark directories (`5000场景`, `10000场景`) which are not in
  the repository.

## Why

- **Source rights:** raw third-party excerpts need source-by-source clearance.
- **Honesty:** shipping the regression data would invite “all 85 scenes are
  validated” claims the project does not make.
- **Scope:** the public v0.1 is a method/skill preview, not the maintainer data
  package.

If the owner later clears rights for any corpus, add it as a versioned data
asset with its own notice and do not silently fold it into the Apache-licensed
code.

The maintainer repository also uses a Windows directory junction for local
development in the author's environment. Public installation must not depend on
that local path; use the generic instructions in
[INSTALL.md](INSTALL.md).

**Do not publish the maintainer repository as-is.** It also contains the
excluded material listed above. Publish the generated public pack (or a
separate public branch/repository that contains only that pack).
