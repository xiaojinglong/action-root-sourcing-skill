# Installation

## What you need

- An agent or harness that loads folder-based skills containing `SKILL.md`.
- Optional: Python 3.11+ if you want to run `scripts/action_root_lint.py` or
  the other local validators. The public skill package itself has no external
  Python/npm dependencies.
- Optional: web access if you want the agent to verify public background
  sources. The skill still runs as a scene/action analysis without it.

## Install from the public release pack

1. Unzip the release and locate the `action-root-sourcing/` folder. Its root
   must contain `SKILL.md`.
2. Copy that folder into your agent's skills directory. Common paths:

   ```text
   ~/.agents/skills/action-root-sourcing
   ~/.claude/skills/action-root-sourcing
   ```

   On Windows, these are usually:

   ```text
   %USERPROFILE%\.agents\skills\action-root-sourcing
   %USERPROFILE%\.claude\skills\action-root-sourcing
   ```

3. Reload or restart the agent so it rescans installed skills.

If your agent exposes a skill manager or marketplace import, use that instead;
the folder layout is the same.

DeepSeek Harness-style environments may use their own configured skills root
(this repository's authoring environment uses an `.agents/skills` directory).
Use the skills directory configured by your harness.

## Verify it loaded

Ask for a concrete scene, for example:

```text
一个马来西亚装卸工的一天
```

You should get a scene card, branches/sub-scenes, an action long table, action
roots, candidate product keywords, a discard list, evidence/local verification,
and an adversarial record. If you only get a short story or a generic product
list, the skill was not loaded or was overridden by a different instruction.

## Don't install the maintainer data by accident

The public release pack intentionally omits the 27-market raw corpus, the
85-scene source library, the P0 regression fixtures/audit records, and external
benchmark directories. Installing those is not required. See
[PUBLIC_SCOPE.md](PUBLIC_SCOPE.md).

## Troubleshooting

- **Skill not listed:** confirm `SKILL.md` is directly inside the installed
  folder, the folder name uses hyphens (`action-root-sourcing`), and reload the
  agent.
- **Wrong install path:** different harnesses use different directories; check
  your agent's skill documentation.
- **Output is generic:** make sure the skill was selected, and give a concrete
  scene rather than only a category name (e.g. “一个马来西亚装卸工的一天”
  rather than “选品”).
- **A file path does not exist:** you may have copied a subset without
  `references/` or `scripts/`; install the whole public pack.
