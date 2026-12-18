#!/usr/bin/env python3
"""Mechanical lint for a structured scenario/action draft used by action-root-sourcing.

This catches structural mistakes only. It does not verify claims about real people,
motives, supply, demand, or prices.
"""
from __future__ import annotations

import json
import sys


GENERIC_GOALS = {"更方便", "更舒适", "更安全", "更好用", "更省事", "更高效"}
EVIDENCE = {"observed", "prompt", "simulated", "inferred"}
WORKAROUND_SOLVED = {"counterevidence", "solved"}
SOURCE_MODES = {"simulation", "mixed", "observed"}
PRODUCT_METHODS = {"physical", "software", "service", "process"}
VERIFICATION_MODES = {"simulation", "behavior", "market"}
OPPORTUNITY = {"unmet", "preference_gap", "product_candidate", "counterevidence", "solved", "unknown"}
REQUIRED_ACTION_FIELDS = (
    "id", "stage", "branch", "actor", "trigger", "verb", "object",
    "workaround", "constraint", "goal", "evidence",
)


def _text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_scenario(data: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["根节点必须是对象"]
    meta = data.get("scenario")
    if not isinstance(meta, dict):
        return ["缺少 scenario 对象"]
    mode = meta.get("mode")
    if mode not in {"wide", "narrow"}:
        errors.append("scenario.mode 必须是 wide 或 narrow")
    source_mode = meta.get("source_mode", "simulation")
    if source_mode not in SOURCE_MODES:
        errors.append("scenario.source_mode 必须是 simulation、mixed 或 observed")
    verification = meta.get("verification", "simulation")
    if verification not in VERIFICATION_MODES:
        errors.append("scenario.verification 必须是 simulation、behavior 或 market")
    stages = meta.get("stages") or []
    if not isinstance(stages, list) or not stages or len(set(stages)) != len(stages):
        errors.append("scenario.stages 必须非空且不重复")
        stages = []
    branches = meta.get("branches") or []
    branch_ids = set()
    branch_caps = {}
    if not isinstance(branches, list):
        errors.append("scenario.branches 必须是数组")
        branches = []
    min_branches = 3 if mode == "wide" else 0
    if mode == "wide" and len(branches) < min_branches:
        errors.append("宽场景至少需要 3 条改变动作的分支")
    for branch in branches:
        if not isinstance(branch, dict):
            errors.append("分支必须是对象")
            continue
        bid = branch.get("id")
        if not _text(bid) or bid in branch_ids:
            errors.append("分支 id 缺失或重复")
            continue
        branch_ids.add(bid)
        for key in ("condition", "changes", "unknowns"):
            if not branch.get(key):
                errors.append(f"分支 {bid} 缺少 {key}")
        caps = branch.get("capabilities", {})
        if not isinstance(caps, dict):
            errors.append(f"分支 {bid} 的 capabilities 必须是对象")
            caps = {}
        branch_caps[bid] = {k for k, v in caps.items() if v is True}

    actions = data.get("actions")
    if not isinstance(actions, list):
        return errors + ["actions 必须是数组"]
    ids = set()
    seen_keys = set()
    covered_stages = set()
    used_branches = set()
    has_core = False
    has_aftercare = False
    for index, row in enumerate(actions, start=1):
        if not isinstance(row, dict):
            errors.append(f"第 {index} 条动作不是对象")
            continue
        rid = row.get("id") or f"#{index}"
        for field in REQUIRED_ACTION_FIELDS:
            if not _text(row.get(field)):
                errors.append(f"动作 {rid} 缺少 {field}")
        rid = row.get("id")
        if _text(rid):
            if rid in ids:
                errors.append(f"动作编号重复：{rid}")
            ids.add(rid)
        stage = row.get("stage")
        if stage in stages:
            covered_stages.add(stage)
        elif _text(stage):
            errors.append(f"动作 {rid} 的阶段未登记：{stage}")
        bid = row.get("branch")
        if _text(bid) and bid not in branch_ids:
            errors.append(f"动作 {rid} 引用了未登记分支：{bid}")
        elif _text(bid):
            used_branches.add(bid)
            requires = row.get("requires") or []
            if not isinstance(requires, list):
                errors.append(f"动作 {rid} 的 requires 必须是数组")
            else:
                missing = [cap for cap in requires if cap not in branch_caps[bid]]
                if missing:
                    errors.append(
                        f"动作 {rid} 的条件 {missing} 在分支 {bid} 不成立"
                    )
        evidence = row.get("evidence")
        if evidence is not None and evidence not in EVIDENCE:
            errors.append(f"动作 {rid} 的证据标签无效：{evidence!r}")
        elif source_mode == "simulation" and evidence == "observed":
            errors.append(f"动作 {rid} 在模拟场景中不能标为 observed")
        if evidence in {"observed", "prompt"} and not _text(row.get("source_excerpt")):
            errors.append(f"动作 {rid} 的 {evidence} 证据需要 source_excerpt")
        if _text(row.get("goal")) and row["goal"].strip() in GENERIC_GOALS:
            errors.append(f"动作 {rid} 的目标过于笼统，需要可观察结果")
        if row.get("kind") == "experience":
            alts = row.get("motivation_alternatives")
            if not isinstance(alts, list) or len({x.strip() for x in alts if _text(x)}) < 2:
                errors.append(f"动作 {rid} 的主动体验至少需要两个竞争解释")
            if not _text(row.get("choice_reason")):
                errors.append(f"动作 {rid} 的主动体验需要写选择理由")
            if not _text(row.get("probe_question")):
                errors.append(f"动作 {rid} 的主动体验需要写向本人核对的开放问题")
        if not isinstance(row.get("workaround_sufficient"), bool):
            errors.append(f"动作 {rid} 必须明确 workaround_sufficient 为 true 或 false")
        if row.get("opportunity") not in OPPORTUNITY:
            errors.append(f"动作 {rid} 的 opportunity 无效，需区分未满足、偏好缺口、反证或未知")
        if row.get("workaround_sufficient") is True and row.get("opportunity") not in WORKAROUND_SOLVED:
            errors.append(f"动作 {rid} 现法已解决，必须标为反证/已解决，不能算未满足需求")
        key = tuple(row.get(k, "") for k in ("actor", "trigger", "verb", "object", "constraint", "goal"))
        if all(_text(x) for x in key):
            if key in seen_keys:
                errors.append(f"动作 {rid} 与其他动作按角色/触发/动作/约束/目标重复")
            seen_keys.add(key)
        if row.get("core_task") is True:
            has_core = True
        if row.get("aftercare") is True:
            has_aftercare = True
    if mode == "wide":
        if len(actions) < 21:
            errors.append("宽场景有效动作少于 21 条")
        if len(covered_stages) < 5:
            errors.append("宽场景覆盖阶段少于 5 个")
        if not has_core:
            errors.append("宽场景缺少标为主任务的动作，不能用准备/收尾代替主任务")
        if not has_aftercare:
            errors.append("宽场景缺少标为收尾/维护的动作")
    for stage in stages:
        if stage not in covered_stages:
            errors.append(f"阶段「{stage}」没有任何动作，不能宣称覆盖该阶段")
    for bid in sorted(branch_ids):
        if bid not in used_branches:
            errors.append(f"分支 {bid} 没有任何动作，不能算作改变行为的分支")
    terms = data.get("product_terms", [])
    if not isinstance(terms, list):
        errors.append("product_terms 必须是数组")
        terms = []
    for term in terms:
        if not isinstance(term, dict):
            errors.append("产品词必须是对象")
            continue
        refs = term.get("action_ids")
        if not isinstance(refs, list) or not refs:
            errors.append("产品词必须引用至少一个动作编号")
        elif any(ref not in ids for ref in refs):
            errors.append("产品词引用了不存在的动作编号")
        if term.get("method") not in PRODUCT_METHODS:
            errors.append("产品词 method 必须是 physical、software、service 或 process")
        if (term.get("score") is not None or term.get("tier") not in (None, "")) and verification != "market":
            errors.append("产品词没有市场数据时不能填写 score 或 tier")
        for key in ("term", "workaround_compare"):
            if not _text(term.get(key)):
                errors.append(f"产品词缺少 {key}")
    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print("用法：scenario_lint.py <草稿.json>", file=sys.stderr)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"无法读取草稿：{exc}", file=sys.stderr)
        return 2
    errors = validate_scenario(data)
    if errors:
        print("\n".join(f"FAIL {item}" for item in errors))
        return 1
    print("PASS 结构检查通过（不代表真实需求、市场或评分已验证）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
