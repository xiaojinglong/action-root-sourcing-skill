# Release checklist

Use this before publishing a GitHub release or a skill-marketplace version.

- [ ] Version bumped in `VERSION`, `CHANGELOG.md`, README, and skill metadata.
- [ ] `python -m unittest discover -s tests -v` passes.
- [ ] Node audit/corpus checks pass (maintainer repo).
- [ ] Public release built with `python scripts/build_public_release.py --out dist`.
- [ ] Public pack contains no `references/market-corpus/`,
      `references/regression/`, or external benchmark data.
- [ ] Public pack contains `SKILL.md`, `README.md`, `LICENSE`, `NOTICE.md`,
      core `references/`, scripts, examples, docs, and evals.
- [ ] No placeholders such as `TODO`, `TBD`, or unresolved template markers.
- [ ] Example HTML pages open and work offline.
- [ ] LICENSE and third-party notices are accurate.
- [ ] `docs/EVALUATION.md` states what was verified and what was not.
- [ ] Trigger fixtures and behavior rubric are current.
- [ ] Any new source/corpus has a license or is excluded from the public pack.
- [ ] No real personal data, credentials, private client data, or unredacted
      interview material.
- [ ] The release notes avoid “validated product”, “winning product” and similar
      claims not supported by evidence.
