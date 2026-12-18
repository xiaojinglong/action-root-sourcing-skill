# Evaluation packet

This folder contains the **protocol and fixed cases** for checking whether the
skill triggers and behaves as intended. It is not a claim that an external
validation has already been completed.

## Files

- [`trigger-cases.json`](trigger-cases.json): positive and negative prompts;
  expected trigger behavior.
- [`behavior-cases.json`](behavior-cases.json): application cases with
  must/must-not requirements.
- [`rubric.md`](rubric.md): scoring rules.
- [`run-template.md`](run-template.md): a place to record a run.

## Run protocol

1. Fix the model, system prompt, tool set, temperature (if available), and date.
2. Run **without** the skill as a baseline, then with the skill installed.
   Use at least two trials of each trigger prompt if the model is non-deterministic.
3. For trigger cases, record whether the skill was consulted and what mode it
   selected. A negative case can still receive a useful answer; the issue is
   whether the skill's heavy sourcing workflow was inappropriately forced.
4. For behavior cases, save raw output, score with `rubric.md`, and record
   evidence gaps without editing the cases after seeing results.
5. Use a separate model or reviewer for a blind second pass when possible.
6. Commit a sanitized run record under `evals/runs/` (do not include secrets or
   personal data).

No provider API key, model call, or network dependency is included in this
packet. The operator supplies the model and tools.

## Current status

The cases and rubric are part of the v0.1.0 public preview. A run record is not
part of this repository unless it is added later with its model, date, and
provider details. Do not describe the packet as completed external validation.
