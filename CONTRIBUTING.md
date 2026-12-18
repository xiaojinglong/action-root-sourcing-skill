# Contributing

Thanks for improving Action-Root Sourcing. This project values traceability and
honest boundaries more than output volume.

## Good first contributions

- Add a new **example scene probe** (with sources, assumptions, action table,
  roots, candidate keywords, discard list, local-verification list, and
  adversarial review).
- Propose a new `new_root` with a definition, source actions, and a reason the
  existing controlled vocabulary is insufficient.
- Improve the controlled vocabulary, synonym clusters, trigger examples, or
  linter tests.
- Report unclear, unsupported, or culturally insensitive wording.

## Rules

1. **Do not invent sources, local terms, prices, demand, sales, laws, or
   cultural facts.** Mark simulated/inferred content.
2. **Do not force a physical product** where the action only supports a
   software, service, process, or no-purchase path.
3. Keep direct prompt objects (reference words) separate from derived
   candidates.
4. For scenes involving culture, religion, death, children, personal data, or
   vulnerable groups, follow [docs/ETHICS.md](docs/ETHICS.md).
5. Do not add third-party raw text or datasets unless their license and
   attribution allow redistribution. See [NOTICE.md](NOTICE.md) and
   [docs/PUBLIC_SCOPE.md](docs/PUBLIC_SCOPE.md).
6. New or changed rules need tests. If you add a `new_root`, mark it pending
   vocabulary review until the vocabulary is updated.

## Local checks

In the maintainer source repository (not shipped in the public skill pack):

```powershell
python -m unittest discover -s tests -v
```

For release packaging:

```powershell
python scripts/build_public_release.py --out dist
```

Node-based audit/corpus validation scripts are optional maintainer checks in the
source repository. The public skill pack does not include the full test suite,
the market corpus, or the release-builder script.

## Pull requests

Describe what changed, which layer it belongs to (scene/action/root/keyword/
data/review/output), and what evidence or tests you ran. Do not mix unrelated
method changes with bulk vocabulary edits.
