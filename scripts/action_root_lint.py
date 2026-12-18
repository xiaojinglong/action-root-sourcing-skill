#!/usr/bin/env python3
"""Mechanical checks for structured action-root / product-keyword drafts.

This validates structure, controlled-root membership and references only. It does
not verify whether an action happened, whether a source is true, or whether a
product keyword has market demand.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_VOCABULARY = ROOT / "references" / "action-root-vocabulary.md"

SCHEMA_VERSION = "0.1"
SCENE_TYPES = {"person", "object", "event", "place_system", "life", "mixed"}
MODES = {"scene_probe", "full_sourcing", "fragment", "coverage_scan", "store_plan"}
EVIDENCE_VALUES = {"observed", "prompt", "simulated", "inferred"}
PATH_VALUES = {"physical", "software", "service", "process", "non_purchase", "unknown"}
ENTITY_ORIGINS = {"explicit", "inferred"}

ACTION_TEXT_FIELDS = (
    "stage",
    "actor",
    "trigger",
    "verb",
    "object",
    "current_method",
    "constraint",
    "goal",
    "source",
)
ROOT_TEXT_FIELDS = ("canonical", "entity", "entity_origin", "path")


def _nonempty_str(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def load_vocabulary(path: str | Path | None = None) -> set[str]:
    """Read canonical roots from the controlled vocabulary table."""
    vocabulary_path = Path(path) if path is not None else DEFAULT_VOCABULARY
    text = vocabulary_path.read_text(encoding="utf-8")
    section = text.split("## 受控表", 1)[1].split("## 同义簇的固定标准根", 1)[0]
    roots: set[str] = set()
    for line in section.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 5 or cells[1] in {"标准词根", "---"}:
            continue
        if cells[1]:
            roots.add(cells[1])
    return roots


def _check_branch_ref(
    reference: object, where: str, branch_ids: set[str], errors: list[str]
) -> None:
    if reference == "all":
        return
    if isinstance(reference, str):
        if reference not in branch_ids:
            errors.append(
                f"{where}.branch '{reference}' is not declared in scene.branches"
            )
        return
    if isinstance(reference, list):
        if not reference:
            errors.append(f"{where}.branch must not be an empty list")
            return
        for item in reference:
            if not _nonempty_str(item):
                errors.append(f"{where}.branch contains an invalid branch id")
            elif item not in branch_ids:
                errors.append(
                    f"{where}.branch '{item}' is not declared in scene.branches"
                )
        return
    errors.append(f"{where}.branch must be 'all' or a list of branch ids")


def _check_nonempty_strings(
    value: object, where: str, errors: list[str]
) -> None:
    if not isinstance(value, list):
        errors.append(f"{where} must be a list")
        return
    for index, item in enumerate(value):
        if not _nonempty_str(item):
            errors.append(f"{where}[{index}] must be a non-empty string")


def validate_action_root(
    document: object, vocabulary: set[str] | None = None
) -> list[str]:
    """Return validation errors; an empty list means the draft is well-formed."""
    errors: list[str] = []
    if vocabulary is None:
        vocabulary = load_vocabulary()
    if not isinstance(document, dict):
        return ["document must be a JSON object"]

    if document.get("schema_version") != SCHEMA_VERSION:
        errors.append(f"schema_version must be '{SCHEMA_VERSION}'")

    scene = document.get("scene")
    branch_ids: set[str] = set()
    if not isinstance(scene, dict):
        errors.append("scene must be an object")
        scene = {}
    else:
        if not _nonempty_str(scene.get("title")):
            errors.append("scene.title must be a non-empty string")
        if scene.get("type") not in SCENE_TYPES:
            errors.append(
                "scene.type must be one of " + ", ".join(sorted(SCENE_TYPES))
            )
        if "mode" in scene and scene.get("mode") not in MODES:
            errors.append("scene.mode is not a recognized mode")
        if not isinstance(scene.get("wide"), bool):
            errors.append("scene.wide must be true or false")
        branches = scene.get("branches")
        if not isinstance(branches, list):
            errors.append("scene.branches must be a list")
            branches = []
        for index, branch in enumerate(branches):
            if not isinstance(branch, dict):
                errors.append(f"scene.branches[{index}] must be an object")
                continue
            branch_id = branch.get("id")
            if not _nonempty_str(branch_id):
                errors.append(f"scene.branches[{index}].id must be a non-empty string")
            elif branch_id in branch_ids:
                errors.append(f"duplicate branch id: {branch_id}")
            else:
                branch_ids.add(branch_id)
            if not _nonempty_str(branch.get("trigger")):
                errors.append(f"scene.branches[{index}].trigger must be non-empty")

    actions = document.get("actions")
    if not isinstance(actions, list):
        errors.append("actions must be a list")
        actions = []
    action_ids: set[str] = set()
    stages: set[str] = set()
    for index, action in enumerate(actions):
        where = f"actions[{index}]"
        if not isinstance(action, dict):
            errors.append(f"{where} must be an object")
            continue
        action_id = action.get("id")
        if not _nonempty_str(action_id):
            errors.append(f"{where}.id must be a non-empty string")
        elif action_id in action_ids:
            errors.append(f"duplicate action id: {action_id}")
        else:
            action_ids.add(action_id)
        for field in ACTION_TEXT_FIELDS:
            if not _nonempty_str(action.get(field)):
                errors.append(f"{where}.{field} must be a non-empty string")
        if _nonempty_str(action.get("stage")):
            stages.add(action["stage"])
        if not isinstance(action.get("branch"), (str, list)):
            errors.append(f"{where}.branch must be 'all' or a list of branch ids")
        else:
            _check_branch_ref(action.get("branch"), where, branch_ids, errors)
        evidence = action.get("evidence")
        if evidence not in EVIDENCE_VALUES:
            errors.append(
                f"{where}.evidence must be one of "
                + ", ".join(sorted(EVIDENCE_VALUES))
            )

    roots = document.get("roots")
    if not isinstance(roots, list):
        errors.append("roots must be a list")
        roots = []
    root_ids: set[str] = set()
    root_actions: dict[str, set[str]] = {}
    for index, root in enumerate(roots):
        where = f"roots[{index}]"
        if not isinstance(root, dict):
            errors.append(f"{where} must be an object")
            continue
        root_id = root.get("id")
        if not _nonempty_str(root_id):
            errors.append(f"{where}.id must be a non-empty string")
        elif root_id in root_ids:
            errors.append(f"duplicate root id: {root_id}")
        else:
            root_ids.add(root_id)
        for field in ROOT_TEXT_FIELDS:
            if not _nonempty_str(root.get(field)):
                errors.append(f"{where}.{field} must be a non-empty string")
        if root.get("entity_origin") not in ENTITY_ORIGINS:
            errors.append(
                f"{where}.entity_origin must be one of "
                + ", ".join(sorted(ENTITY_ORIGINS))
            )
        if root.get("path") not in PATH_VALUES:
            errors.append(
                f"{where}.path must be one of " + ", ".join(sorted(PATH_VALUES))
            )
        if "synonyms" in root:
            _check_nonempty_strings(root.get("synonyms"), f"{where}.synonyms", errors)
        action_refs = root.get("action_ids")
        if not isinstance(action_refs, list) or not action_refs:
            errors.append(f"{where}.action_ids must contain at least one action id")
            action_refs = []
        for action_ref in action_refs:
            if action_ref not in action_ids:
                errors.append(
                    f"{where}.action_ids references missing action '{action_ref}'"
                )
        if _nonempty_str(root_id):
            root_actions[root_id] = {
                action_ref for action_ref in action_refs if action_ref in action_ids
            }
        if isinstance(root.get("branch"), (str, list)):
            _check_branch_ref(root.get("branch"), where, branch_ids, errors)
        else:
            errors.append(f"{where}.branch must be 'all' or a list of branch ids")

        canonical = root.get("canonical")
        if _nonempty_str(canonical):
            new_root = root.get("new_root")
            if canonical in vocabulary:
                if new_root is not None:
                    errors.append(
                        f"{where}.canonical '{canonical}' is already in vocabulary; "
                        "remove stale new_root metadata"
                    )
            else:
                if not isinstance(new_root, dict):
                    errors.append(
                        f"{where}.canonical '{canonical}' is not in vocabulary and "
                        "has no new_root metadata"
                    )
                else:
                    if not _nonempty_str(new_root.get("definition")):
                        errors.append(f"{where}.new_root.definition must be non-empty")
                    if not _nonempty_str(new_root.get("reason")):
                        errors.append(f"{where}.new_root.reason must be non-empty")
                    if new_root.get("review_status") != "pending_review":
                        errors.append(
                            f"{where}.new_root.review_status must be 'pending_review'"
                        )

    keywords = document.get("product_keywords")
    if not isinstance(keywords, list):
        errors.append("product_keywords must be a list")
        keywords = []
    keyword_ids: set[str] = set()
    for index, keyword in enumerate(keywords):
        where = f"product_keywords[{index}]"
        if not isinstance(keyword, dict):
            errors.append(f"{where} must be an object")
            continue
        keyword_id = keyword.get("id")
        if not _nonempty_str(keyword_id):
            errors.append(f"{where}.id must be a non-empty string")
        elif keyword_id in keyword_ids:
            errors.append(f"duplicate product keyword id: {keyword_id}")
        else:
            keyword_ids.add(keyword_id)
        path = keyword.get("path")
        if path not in PATH_VALUES:
            errors.append(
                f"{where}.path must be one of " + ", ".join(sorted(PATH_VALUES))
            )
        if not _nonempty_str(keyword.get("term")) and path != "non_purchase":
            errors.append(f"{where}.term must be non-empty")
        if not _nonempty_str(keyword.get("form")) and path != "non_purchase":
            errors.append(f"{where}.form must be non-empty")
        if not _nonempty_str(keyword.get("entity")):
            errors.append(f"{where}.entity must be a non-empty string")
        if not _nonempty_str(keyword.get("status")):
            errors.append(f"{where}.status must be a non-empty string")
        root_id = keyword.get("root_id")
        if root_id not in root_ids:
            errors.append(f"{where}.root_id references missing root '{root_id}'")
        secondary_ids = keyword.get("secondary_root_ids", [])
        if secondary_ids is None:
            secondary_ids = []
        if not isinstance(secondary_ids, list):
            errors.append(f"{where}.secondary_root_ids must be a list")
            secondary_ids = []
        composite = keyword.get("composite", False)
        if not isinstance(composite, bool):
            errors.append(f"{where}.composite must be true or false")
            composite = False
        for secondary_id in secondary_ids:
            if secondary_id not in root_ids:
                errors.append(
                    f"{where}.secondary_root_ids references missing root '{secondary_id}'"
                )
        if composite and not secondary_ids:
            errors.append(
                f"{where}.composite is true but secondary_root_ids is empty"
            )
        if secondary_ids and not composite:
            errors.append(
                f"{where}.secondary_root_ids is non-empty; composite must be true"
            )
        action_refs = keyword.get("action_ids")
        if not isinstance(action_refs, list) or not action_refs:
            errors.append(f"{where}.action_ids must contain at least one action id")
            action_refs = []
        for action_ref in action_refs:
            if action_ref not in action_ids:
                errors.append(f"{where}.action_ids references missing action '{action_ref}'")
        allowed_actions: set[str] = set()
        if root_id in root_actions:
            allowed_actions |= root_actions[root_id]
        for secondary_id in secondary_ids:
            if secondary_id in root_actions:
                allowed_actions |= root_actions[secondary_id]
        if allowed_actions:
            for action_ref in action_refs:
                if action_ref in action_ids and action_ref not in allowed_actions:
                    errors.append(
                        f"{where}.action_ids must be actions of its root(s)"
                    )
        if isinstance(keyword.get("branch"), (str, list)):
            _check_branch_ref(keyword.get("branch"), where, branch_ids, errors)
        else:
            errors.append(f"{where}.branch must be 'all' or a list of branch ids")

    discarded = document.get("discarded")
    if discarded is not None:
        if not isinstance(discarded, list):
            errors.append("discarded must be a list")
        else:
            for index, item in enumerate(discarded):
                if not isinstance(item, dict):
                    errors.append(f"discarded[{index}] must be an object")
                    continue
                if not _nonempty_str(item.get("text")):
                    errors.append(f"discarded[{index}].text must be non-empty")
                if not _nonempty_str(item.get("reason")):
                    errors.append(f"discarded[{index}].reason must be non-empty")

    if scene.get("wide") is True:
        branch_count = len(scene.get("branches", [])) if isinstance(scene.get("branches"), list) else 0
        if len(actions) < 21 or len(stages) < 5 or branch_count < 3:
            errors.append(
                "wide scene requires at least 21 actions, 5 stages, and 3 branches "
                f"(found {len(actions)} actions, {len(stages)} stages, {branch_count} branches)"
            )

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate a structured action-root / product-keyword draft."
    )
    parser.add_argument("path", help="Path to a JSON draft")
    args = parser.parse_args(argv)
    try:
        document = json.loads(Path(args.path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: could not read JSON: {exc}", file=sys.stderr)
        return 1
    errors = validate_action_root(document)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(
        "OK: "
        f"{len(document.get('actions', []))} actions, "
        f"{len(document.get('roots', []))} roots, "
        f"{len(document.get('product_keywords', []))} product keywords"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
