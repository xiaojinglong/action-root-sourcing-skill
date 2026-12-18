# Notice: third-party content and data scope

Original code, scripts, templates, and documentation in this repository are
licensed under the Apache License, Version 2.0 (see `LICENSE`), except components with their
own notices.

## Third-party components included in the public skill pack

- **`references/country-regions.tsv`**
  - English names, ISO 3166-1 codes, and UN M49 fields adapted from
    [lukes/ISO-3166-Countries-with-Regional-Codes](https://github.com/lukes/ISO-3166-Countries-with-Regional-Codes),
    commit `145f1ad3caff212ed25f42b0ee2c8b92a75af895`, licensed
    **CC BY-SA 4.0**.
  - Chinese names from
    [umpirsky/country-list](https://github.com/umpirsky/country-list),
    commit `bd490a163ae4709bbe4b54c4f638f24e032828d2`, licensed **MIT**.
  - The adapted table is distributed as **CC BY-SA 4.0**, with the MIT notice
    for the Chinese-name fields. Full attribution, modification notes, and
    license text are in [`references/country-data-NOTICE.md`](references/country-data-NOTICE.md).

## Maintainer-only material not included in the public skill pack

- **27-market corpus excerpts** under `references/market-corpus/`: these consist
  of source excerpts and metadata collected from third-party websites. They
  are not covered by this project's Apache license and are not shipped in the
  public pack. Reuse or redistribution requires source-by-source rights
  verification. The per-market `.meta` files in the maintainer repository
  record source URLs, dates, and scope.
- **P0 regression fixtures and review records** under `references/regression/`:
  these are internal validation/audit material and are not part of the public
  pack.
- **External benchmark directories** referenced in `references/benchmarks.md`:
  not copied into this repository.

## Citations and examples

The HTML examples cite their public sources with URLs. Those sources remain the
property of their respective owners. Example scenes, actions, and product
candidates are simulations unless explicitly labelled otherwise.

This notice is not legal advice. Before redistributing data or excerpts, check
the original source terms.
