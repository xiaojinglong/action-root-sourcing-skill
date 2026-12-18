#!/usr/bin/env python3
"""Render a validated coverage draft into the compact coverage-report HTML.

The renderer never verifies facts or local sources; it formats the coverage draft
and keeps the evidence/assumption labels visible.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from collections import Counter
from html import escape
from pathlib import Path

try:
    import coverage_lint
except ImportError:  # pragma: no cover - direct script execution fallback
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import coverage_lint


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TEMPLATE = ROOT / "assets" / "coverage-report.html"
SECTOR_GROUPS_ORDER = ("primary", "secondary", "services", "knowledge_public")
SECTOR_GROUP_LABELS = {
    "primary": "第一产业",
    "secondary": "第二产业",
    "services": "市场服务",
    "knowledge_public": "知识/公共机构",
}
DISCIPLINE_GROUPS_ORDER = ("humanities", "social_sciences", "interdisciplinary")
DISCIPLINE_GROUP_LABELS = {
    "humanities": "人文",
    "social_sciences": "社科",
    "interdisciplinary": "跨学科",
}
REGION_ORDER = ["非洲", "亚洲", "欧洲", "拉丁美洲和加勒比", "北美", "大洋洲", "南极洲", "跨区域/跨国", "全球/在线"]


def e(value) -> str:
    return escape("" if value is None else str(value), quote=True)


def _items(values) -> str:
    return "、".join(e(v) for v in values)


def _requested_html(scope: dict) -> str:
    requested = scope.get("requested") or {}
    lines = []
    if requested.get("sectors"):
        sectors = []
        for raw in requested["sectors"]:
            code = coverage_lint.normalize_sector(raw)
            if code:
                sectors.append(f"{code} {coverage_lint.SECTOR_NAMES[code]}")
            else:
                sectors.append(str(raw))
        lines.append("行业：" + "、".join(e(item) for item in sectors))
    if requested.get("countries"):
        lines.append("国家/地区：" + _items(requested["countries"]))
    if requested.get("regions"):
        regions = [coverage_lint.normalize_region(item) or item for item in requested["regions"]]
        lines.append("世界区域：" + _items(regions))
    if requested.get("disciplines"):
        lines.append("规范学科：" + _items(requested["disciplines"]))
    if not lines:
        return "未点名具体行业/国家/区域/学科；按下述抽样依据开展。"
    return "<br>".join(lines)


def _counts(actions: list[dict]) -> dict:
    evidence = Counter(row.get("evidence") for row in actions)
    context = Counter(row.get("context_basis") for row in actions)
    paths = Counter(row.get("commercial_path") for row in actions)
    return {"evidence": evidence, "context": context, "paths": paths}


def _summary(counter: Counter, order: list[str]) -> str:
    parts = [f"{key} {counter.get(key, 0)}" for key in order]
    return "；".join(parts)


def _evidence_summary(actions: list[dict]) -> str:
    counts = _counts(actions)
    return (
        "<b>动作证据：</b>" + _summary(counts["evidence"], ["observed", "prompt", "simulated", "inferred"])
        + "<br><b>语境依据：</b>" + _summary(counts["context"], ["prompt", "source", "assumption", "unknown"])
        + "<br><b>商业化路径：</b>" + _summary(
            counts["paths"], ["physical", "software", "service", "process", "non_purchase", "unknown"]
        )
    )


def _sector_rows(actions: list[dict]) -> tuple[str, int]:
    counts = Counter()
    for row in actions:
        code = coverage_lint.normalize_sector(row.get("sector"))
        if code:
            counts[code] += 1
    ordered = sorted(
        counts,
        key=lambda code: (
            SECTOR_GROUPS_ORDER.index(coverage_lint.SECTOR_GROUPS[code])
            if coverage_lint.SECTOR_GROUPS[code] in SECTOR_GROUPS_ORDER else 99,
            code,
        ),
    )
    rows = []
    for code in ordered:
        group = coverage_lint.SECTOR_GROUPS[code]
        rows.append(
            f'<tr data-sector="{e(code)}"><td><b>{e(code)}</b></td>'
            f"<td>{e(coverage_lint.SECTOR_NAMES[code])}</td>"
            f"<td>{e(SECTOR_GROUP_LABELS.get(group, group))}</td>"
            f'<td class="c">{counts[code]}</td></tr>'
        )
    return "".join(rows), len(counts)


def _country_rows(actions: list[dict]) -> tuple[str, int, int]:
    grouped = {}
    region_set = set()
    for row in actions:
        country = (row.get("country") or "").strip()
        region = coverage_lint.normalize_region(row.get("region")) or (row.get("region") or "")
        if not country:
            continue
        key = (country.casefold(), region)
        bucket = grouped.setdefault(key, {
            "country": country, "region": region,
            "communities": set(), "languages": set(), "count": 0,
        })
        bucket["count"] += 1
        if row.get("subnational_community"):
            bucket["communities"].add(row["subnational_community"].strip())
        if row.get("language"):
            bucket["languages"].add(row["language"].strip())
        region_set.add(region)
    sorted_items = sorted(
        grouped.values(),
        key=lambda item: (
            REGION_ORDER.index(item["region"]) if item["region"] in REGION_ORDER else 99,
            item["country"].casefold(),
        ),
    )
    rows = []
    for item in sorted_items:
        communities = "、".join(sorted(item["communities"])) or "—"
        languages = "、".join(sorted(item["languages"])) or "—"
        rows.append(
            f'<tr data-country="{e(item["country"])}"><td><b>{e(item["country"])}</b></td>'
            f"<td>{e(item['region'])}</td><td>{e(communities)}</td><td>{e(languages)}</td>"
            f'<td class="c">{item["count"]}</td></tr>'
        )
    return "".join(rows), len({k[0] for k in grouped}), len(region_set)


def _discipline_rows(actions: list[dict]) -> tuple[str, int]:
    counts = Counter(row.get("discipline") for row in actions if row.get("discipline"))
    ordered = sorted(
        counts,
        key=lambda name: (
            DISCIPLINE_GROUPS_ORDER.index(coverage_lint.DISCIPLINES[name])
            if coverage_lint.DISCIPLINES.get(name) in DISCIPLINE_GROUPS_ORDER else 99,
            name,
        ),
    )
    rows = []
    for name in ordered:
        group = coverage_lint.DISCIPLINES.get(name, "unknown")
        rows.append(
            f'<tr data-discipline="{e(name)}"><td><b>{e(name)}</b></td>'
            f"<td>{e(DISCIPLINE_GROUP_LABELS.get(group, group))}</td>"
            f'<td class="c">{counts[name]}</td></tr>'
        )
    return "".join(rows), len(counts)


def _action_rows(actions: list[dict]) -> str:
    rows = []
    for row in actions:
        code = coverage_lint.normalize_sector(row.get("sector")) or row.get("sector")
        sector = f"{code} {coverage_lint.SECTOR_NAMES.get(code, '')}".strip()
        place = f"{row.get('country', '')} · {row.get('region', '')} · {row.get('subnational_community', '')}（{row.get('language', '')}）"
        why = (
            e(row.get("why_context_matters", ""))
            + '<div class="subline">竞争解释：' + e(row.get("alternative_explanation", "")) + "</div>"
        )
        rows.append(
            f'<tr data-action-id="{e(row.get("id"))}">'
            f"<td><b>{e(row.get('id'))}</b></td>"
            f"<td>{e(sector)}</td>"
            f"<td>{e(place)}</td>"
            f"<td>{e(row.get('discipline'))}</td>"
            f"<td>{e(row.get('actor'))} · {e(row.get('trigger'))}</td>"
            f"<td>{e(row.get('verb'))} {e(row.get('object'))}</td>"
            f"<td>{e(row.get('constraint'))}</td>"
            f"<td>{e(row.get('goal'))}</td>"
            f"<td>{why}</td>"
            f"<td>{e(row.get('local_verify'))}</td>"
            f"<td>{e(row.get('evidence'))} · {e(row.get('context_basis'))} · {e(row.get('commercial_path'))}</td>"
            "</tr>"
        )
    return "".join(rows)


def _local_rows(actions: list[dict]) -> str:
    rows = []
    for row in actions:
        source = row.get("source_ref") or "待回填 / 待核实"
        rows.append(
            f'<tr data-local-id="{e(row.get("id"))}"><td><b>{e(row.get("id"))}</b></td>'
            f"<td>{e(row.get('local_verify'))}</td><td>{e(source)}</td></tr>"
        )
    return "".join(rows)


def _gaps(scope: dict) -> str:
    gaps = scope.get("gaps") or []
    if not gaps:
        return "<li>未声明缺口（targeted 模式仍需说明未核实范围）</li>"
    return "".join(f"<li>{e(gap)}</li>" for gap in gaps)


def render(data: dict, template: str, *, title: str, subtitle: str, date: str) -> str:
    errors = coverage_lint.validate_coverage(data)
    if errors:
        raise ValueError("\n".join(errors))
    scope = data["scope"]
    actions = data["actions"]
    sector_rows, sector_count = _sector_rows(actions)
    country_rows, country_count, region_count = _country_rows(actions)
    discipline_rows, discipline_count = _discipline_rows(actions)
    mode = scope.get("mode")
    mode_label = (
        "broad · 广度探针" if mode == "broad"
        else "targeted · 单点/单社区深挖" if mode == "targeted"
        else str(mode)
    )
    evidence_note = (
        _evidence_summary(actions)
        + "<br>本报告为结构化的覆盖探针/深挖草稿；没有本地来源、访谈或观察时，语境字段只是假设。"
        "覆盖范围、缺口和证据状态不能被产品词、评分或选品结论替代。"
    )
    replacements = {
        "TITLE": e(title),
        "SUBTITLE": e(subtitle),
        "DATE": e(date),
        "SECTOR_COUNT": str(sector_count),
        "COUNTRY_COUNT": str(country_count),
        "REGION_COUNT": str(region_count),
        "DISCIPLINE_COUNT": str(discipline_count),
        "ACTION_COUNT": str(len(actions)),
        "NONPURCHASE_COUNT": str(sum(1 for row in actions if row.get("commercial_path") == "non_purchase")),
        "MODE": e(mode_label),
        "REQUESTED": _requested_html(scope),
        "SAMPLING_BASIS": e(scope.get("sampling_basis") or "未填写抽样依据"),
        "EVIDENCE_SUMMARY": _evidence_summary(actions),
        "GAPS": _gaps(scope),
        "SECTOR_ROWS": sector_rows,
        "COUNTRY_ROWS": country_rows,
        "DISCIPLINE_ROWS": discipline_rows,
        "ACTION_ROWS": _action_rows(actions),
        "LOCAL_ROWS": _local_rows(actions),
        "EVIDENCE_NOTE": evidence_note,
    }
    rendered = template
    for key, value in replacements.items():
        rendered = rendered.replace("{{" + key + "}}", value)
    if re.search(r"\{\{[A-Z_]+\}\}", rendered):
        raise ValueError("模板仍有未替换的占位符")
    return rendered


def main() -> int:
    parser = argparse.ArgumentParser(description="从覆盖草稿 JSON 渲染覆盖探针 HTML")
    parser.add_argument("draft", help="通过 coverage_lint 的覆盖草稿 JSON")
    parser.add_argument("--template", default=str(DEFAULT_TEMPLATE))
    parser.add_argument("--out", help="输出 HTML 文件；省略或 - 则写到 stdout")
    parser.add_argument("--title", default="跨行业 × 国家/地区 × 人文社科覆盖探针")
    parser.add_argument("--subtitle", default="行业 × 国家/地区 × 人文社科")
    parser.add_argument("--date", default=dt.date.today().isoformat())
    args = parser.parse_args()
    try:
        with open(args.draft, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"无法读取草稿：{exc}", file=sys.stderr)
        return 2
    try:
        template = Path(args.template).read_text(encoding="utf-8")
        html = render(data, template, title=args.title, subtitle=args.subtitle, date=args.date)
    except (OSError, ValueError) as exc:
        print(f"无法渲染：{exc}", file=sys.stderr)
        return 1
    if not args.out or args.out == "-":
        sys.stdout.write(html)
    else:
        Path(args.out).write_text(html, encoding="utf-8")
        print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
