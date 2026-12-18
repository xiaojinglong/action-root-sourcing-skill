# Output contract

## Default

Unless the user asks otherwise, deliver in this order:

1. A short summary of the scene and its **biggest limitation**.
2. Scene card: type, country/context, actors, place/time, goals, hard facts,
   assumptions, unknowns, branches, evidence state.
3. Branch table and sub-scenes if the scene is wide.
4. Full action long table (wide scenes: at least 21 deduplicated actions across
   at least 5 stages; at least 3 action-changing branches).
5. Canonical action root table (root, Chinese/gloss, entity, entity source,
   source action IDs, branch/condition, path).
6. Candidate product keyword mapping (root × entity × form/use); mark reference
   words separately from derived candidates.
7. Discard list with reasons and where the discarded context is retained.
8. Evidence and local-verification list.
9. Adversarial review record, including unresolved items.

Default format is readable Markdown. Do not make HTML the default unless the
user asks for a visual report.

## Optional formats

- **HTML**: when the user asks for an HTML page, a report, or a visual/file
  deliverable. Use a self-contained page; keep the same numbers and labels as
  the Markdown version.
- **JSON**: when structural linting is needed. Follow
  `references/action-root-output-schema.md` and run
  `scripts/action_root_lint.py`.
- **Action-only / fragment**: obey an explicit request to omit product keywords
  or expand only one step. Do not pad it into a full scene.

## “One most relevant product word per root”

When the user explicitly asks for this:

- give every root one **primary candidate**;
- mark its type: physical, software, service, process/form, or no-purchase;
- a process or service candidate is allowed — do not invent a physical product
  just to fill the row;
- keep direct prompt objects (reference words) separate from inferred
  candidates;
- say that candidates are unvalidated search/concept terms.

This mode is optional; it is not a claim that every action must yield a
purchasable physical object.

## Evidence labels

Use explicit states: `observed`, `prompt`, `source`, `simulated`, `inferred`.
Do not write simulated material as observed or as a user's real habit.

## Language and local claims

Use the language requested by the user. Target-language search terms must be
checked against a local source; machine-translated words are not automatically
local terms. Keep source language separate from the target market's local
language.
