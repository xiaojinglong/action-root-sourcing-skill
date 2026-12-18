#!/usr/bin/env python3
"""Mechanical breadth check for cross-industry / cross-context coverage drafts.

This checks declared structure, labels, floors and request coverage only. It does
not verify cultural claims, local terms, sources, demand, or market data.
"""
from __future__ import annotations

import json
import sys


SECTOR_NAMES = {
    "A": "农林牧渔",
    "B": "采矿采石",
    "C": "制造",
    "D": "电热气",
    "E": "供水、污水与废物",
    "F": "建筑",
    "G": "批发零售与维修",
    "H": "运输仓储",
    "I": "住宿餐饮",
    "J": "信息通信",
    "K": "金融保险",
    "L": "房地产",
    "M": "专业科技与法律服务",
    "N": "行政支持",
    "O": "公共管理与国防",
    "P": "教育",
    "Q": "卫生与社会工作",
    "R": "文化娱乐体育",
    "S": "其他服务",
    "T": "住户雇主",
    "U": "国际组织/域外",
    "X": "非正式/无偿/宗教/社区活动",
}
SECTOR_GROUPS = {
    **{code: "primary" for code in "AB"},
    **{code: "secondary" for code in "CDEF"},
    **{code: "services" for code in "GHILNSTX"},
    **{code: "knowledge_public" for code in "JKMOPQRU"},
}
SECTOR_ALIASES = {
    "农林牧渔": "A", "农业": "A", "agriculture": "A",
    "采矿": "B", "采石": "B", "mining": "B",
    "制造": "C", "制造业": "C", "manufacturing": "C",
    "电热气": "D", "能源": "D", "electricity": "D",
    "供水": "E", "污水": "E", "废物": "E", "water": "E",
    "建筑": "F", "建筑业": "F", "construction": "F",
    "批发零售": "G", "零售": "G", "维修": "G", "retail": "G",
    "运输": "H", "仓储": "H", "交通": "H", "transport": "H",
    "住宿": "I", "餐饮": "I", "food_service": "I",
    "信息通信": "J", "信息技术": "J", "information": "J",
    "金融": "K", "保险": "K", "finance": "K",
    "房地产": "L", "real_estate": "L",
    "专业科技与法律服务": "M", "法律服务": "M", "法律": "M", "professional": "M",
    "行政支持": "N", "administrative": "N",
    "公共管理": "O", "国防": "O", "public_administration": "O",
    "教育": "P", "education": "P",
    "卫生": "Q", "医疗健康": "Q", "卫生与社会工作": "Q", "health": "Q",
    "文化娱乐体育": "R", "图书馆": "R", "档案": "R", "arts": "R",
    "其他服务": "S", "other_services": "S",
    "住户雇主": "T", "家政": "T", "households": "T",
    "国际组织": "U", "域外": "U", "international": "U",
    "非正式": "X", "无偿": "X", "社区": "X", "宗教": "X", "informal": "X",
}

DISCIPLINES = {
    # humanities
    "哲学/伦理学": "humanities",
    "宗教研究": "humanities",
    "历史学": "humanities",
    "文学/比较文学": "humanities",
    "语言学/翻译": "humanities",
    "艺术史/视觉文化": "humanities",
    "音乐学": "humanities",
    "戏剧/表演研究": "humanities",
    "考古学/文化遗产": "humanities",
    # social sciences
    "人类学/民族志": "social_sciences",
    "社会学": "social_sciences",
    "社会工作/社会福利": "social_sciences",
    "经济学": "social_sciences",
    "政治学/公共管理": "social_sciences",
    "法学/法社会学": "social_sciences",
    "国际关系/全球研究": "social_sciences",
    "心理学/认知科学": "social_sciences",
    "教育学": "social_sciences",
    "传播学/媒体研究": "social_sciences",
    "地理学/人口学": "social_sciences",
    "文化研究/性别研究": "social_sciences",
    "图书情报/档案/博物馆学": "social_sciences",
    "管理学/组织研究": "social_sciences",
    # interdisciplinary
    "数字人文": "interdisciplinary",
    "环境人文": "interdisciplinary",
    "医学人文": "interdisciplinary",
    "残障研究": "interdisciplinary",
    "原住民研究": "interdisciplinary",
    "冲突与和平研究": "interdisciplinary",
    "区域研究/国别研究": "interdisciplinary",
    "发展研究": "interdisciplinary",
}

REGIONS = {
    "非洲": "非洲",
    "亚洲": "亚洲",
    "欧洲": "欧洲",
    "拉丁美洲和加勒比": "拉丁美洲和加勒比",
    "北美": "北美",
    "大洋洲": "大洋洲",
    "南极洲": "南极洲",
    "跨区域/跨国": "跨区域/跨国",
    "全球/在线": "全球/在线",
}
REGION_ALIASES = {
    "africa": "非洲",
    "asia": "亚洲",
    "europe": "欧洲",
    "latin america and the caribbean": "拉丁美洲和加勒比",
    "latin america": "拉丁美洲和加勒比",
    "拉美": "拉丁美洲和加勒比",
    "northern america": "北美",
    "north america": "北美",
    "oceania": "大洋洲",
    "antarctica": "南极洲",
    "cross-regional/transnational": "跨区域/跨国",
    "global/online": "全球/在线",
}

EVIDENCE = {"observed", "prompt", "simulated", "inferred"}
CONTEXT_BASIS = {"prompt", "source", "assumption", "unknown"}
COMMERCIAL_PATHS = {"physical", "software", "service", "process", "non_purchase", "unknown"}
REQUIRED_ACTION_FIELDS = (
    "id", "sector", "discipline", "actor", "trigger", "verb", "object",
    "constraint", "goal", "country", "region", "subnational_community",
    "language", "evidence", "context_basis", "local_verify",
    "why_context_matters", "alternative_explanation", "commercial_path",
)
BROAD_MIN_ACTIONS = 12
BROAD_MIN_SECTORS = 5
BROAD_MIN_COUNTRIES = 5
BROAD_MIN_REGIONS = 3
BROAD_MIN_DISCIPLINES = 5
REQUIRED_SECTOR_GROUPS = ("primary", "secondary", "services", "knowledge_public")


def _text(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _norm(value) -> str:
    return value.strip().casefold()


def normalize_sector(value):
    if not _text(value):
        return None
    raw = value.strip()
    if raw.upper() in SECTOR_NAMES:
        return raw.upper()
    key = raw.casefold()
    if key in SECTOR_ALIASES:
        return SECTOR_ALIASES[key]
    return SECTOR_ALIASES.get(raw)


def normalize_region(value):
    if not _text(value):
        return None
    raw = value.strip()
    if raw in REGIONS:
        return REGIONS[raw]
    return REGION_ALIASES.get(raw.casefold())


def _discipline_matches(request, actual):
    if request == actual:
        return True
    if request in actual:
        return True
    parts = [part.strip() for part in actual.split("/") if part.strip()]
    if any(request in part or part in request for part in parts):
        return True
    key = request.casefold()
    if key in {"humanities", "人文", "人文科学"}:
        return DISCIPLINES.get(actual) == "humanities"
    if key in {"social_sciences", "social sciences", "社科", "社会科学"}:
        return DISCIPLINES.get(actual) == "social_sciences"
    if key in {"interdisciplinary", "跨学科"}:
        return DISCIPLINES.get(actual) == "interdisciplinary"
    return False


def validate_coverage(data: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["根节点必须是对象"]
    scope = data.get("scope")
    if not isinstance(scope, dict):
        return ["缺少 scope 对象"]
    mode = scope.get("mode")
    if mode not in {"broad", "targeted"}:
        errors.append("scope.mode 必须是 broad 或 targeted")

    requested = scope.get("requested") or {}
    if not isinstance(requested, dict):
        errors.append("scope.requested 必须是对象")
        requested = {}
    lists = {}
    for key in ("sectors", "countries", "regions", "disciplines"):
        value = requested.get(key, [])
        if not isinstance(value, list):
            errors.append(f"scope.requested.{key} 必须是数组")
            value = []
        lists[key] = value

    if mode == "broad" and not _text(scope.get("sampling_basis")):
        errors.append("broad 模式需要 non-empty scope.sampling_basis")
    gaps = scope.get("gaps", [])
    if not isinstance(gaps, list):
        errors.append("scope.gaps 必须是数组")
        gaps = []
    if mode == "broad":
        if not gaps or not any(_text(gap) for gap in gaps):
            errors.append("broad 模式必须声明 scope.gaps，不能把抽样写成全部")

    actions = data.get("actions")
    if not isinstance(actions, list):
        return errors + ["actions 必须是数组"]
    if not actions:
        errors.append("actions 不能为空")

    ids = set()
    seen_keys = set()
    sectors = set()
    groups = set()
    countries = set()
    regions = set()
    disciplines = set()
    discipline_groups = set()
    commercial_paths = set()

    for index, row in enumerate(actions, start=1):
        if not isinstance(row, dict):
            errors.append(f"第 {index} 条动作不是对象")
            continue
        rid = row.get("id") or f"#{index}"
        for field in REQUIRED_ACTION_FIELDS:
            if not _text(row.get(field)):
                errors.append(f"动作 {rid} 缺少 {field}")
        raw_id = row.get("id")
        if _text(raw_id):
            if raw_id in ids:
                errors.append(f"动作编号重复：{raw_id}")
            ids.add(raw_id)

        sector = row.get("sector")
        if _text(sector):
            normalized = normalize_sector(sector)
            if normalized is None:
                errors.append(f"动作 {rid} 的行业 sector 无效：{sector!r}")
            else:
                sectors.add(normalized)
                groups.add(SECTOR_GROUPS[normalized])
        discipline = row.get("discipline")
        if _text(discipline):
            if discipline not in DISCIPLINES:
                errors.append(f"动作 {rid} 的学科 discipline 无效：{discipline!r}")
            else:
                disciplines.add(discipline)
                discipline_groups.add(DISCIPLINES[discipline])
        region = row.get("region")
        if _text(region):
            normalized = normalize_region(region)
            if normalized is None:
                errors.append(f"动作 {rid} 的区域 region 无效：{region!r}")
            else:
                regions.add(normalized)
        country = row.get("country")
        if _text(country):
            countries.add(_norm(country))
        evidence = row.get("evidence")
        if _text(evidence) and evidence not in EVIDENCE:
            errors.append(f"动作 {rid} 的证据 evidence 无效：{evidence!r}")
        basis = row.get("context_basis")
        if _text(basis) and basis not in CONTEXT_BASIS:
            errors.append(f"动作 {rid} 的 context_basis 无效：{basis!r}")
        path = row.get("commercial_path")
        if _text(path):
            if path not in COMMERCIAL_PATHS:
                errors.append(f"动作 {rid} 的 commercial_path 无效：{path!r}")
            else:
                commercial_paths.add(path)

        source_ref = row.get("source_ref")
        if evidence == "observed" and not _text(source_ref):
            errors.append(f"动作 {rid} 的证据为 observed 时需要 source_ref")
        if basis == "source" and not _text(source_ref):
            errors.append(f"动作 {rid} 的 context_basis 为 source 时需要 source_ref")

        key = tuple(row.get(k, "") for k in (
            "sector", "country", "subnational_community", "actor", "trigger",
            "verb", "object", "constraint", "goal",
        ))
        if all(_text(x) for x in key):
            if key in seen_keys:
                errors.append(
                    f"动作 {rid} 与其他动作按行业/国家/地方/行动者/触发/动作/约束/目标重复"
                )
            seen_keys.add(key)

    if mode == "broad":
        if len(actions) < BROAD_MIN_ACTIONS:
            errors.append(f"broad 模式的覆盖动作少于 {BROAD_MIN_ACTIONS} 条")
        if len(sectors) < BROAD_MIN_SECTORS:
            errors.append(f"broad 模式至少 {BROAD_MIN_SECTORS} 个不同行业扇区")
        for group in REQUIRED_SECTOR_GROUPS:
            if group not in groups:
                errors.append(f"broad 模式缺少 {group} 组行业")
        if len(countries) < BROAD_MIN_COUNTRIES:
            errors.append(f"broad 模式至少 {BROAD_MIN_COUNTRIES} 个不同国家")
        if len(regions) < BROAD_MIN_REGIONS:
            errors.append(f"broad 模式至少 {BROAD_MIN_REGIONS} 个不同世界区域")
        if len(disciplines) < BROAD_MIN_DISCIPLINES:
            errors.append(f"broad 模式至少 {BROAD_MIN_DISCIPLINES} 个不同学科")
        if "humanities" not in discipline_groups:
            errors.append("broad 模式缺少 humanities（人文）视角")
        if "social_sciences" not in discipline_groups:
            errors.append("broad 模式缺少 social_sciences（社科）视角")
        if "non_purchase" not in commercial_paths:
            errors.append("broad 模式至少要有一条 non_purchase（无购买）路径")

    # Coverage of explicitly requested scope. Missing items are announced rather
    # than silently replaced by a convenient sample.
    for required in lists["sectors"]:
        normalized = normalize_sector(required)
        if normalized is None:
            errors.append(f"scope.requested.sectors 含无效行业：{required!r}")
        elif normalized not in sectors:
            errors.append(f"请求行业未覆盖：{required}")
    for required in lists["countries"]:
        if not _text(required):
            errors.append("scope.requested.countries 含空项")
        elif _norm(required) not in countries:
            errors.append(f"请求国家未覆盖：{required}")
    for required in lists["regions"]:
        normalized = normalize_region(required)
        if normalized is None:
            errors.append(f"scope.requested.regions 含无效区域：{required!r}")
        elif normalized not in regions:
            errors.append(f"请求区域未覆盖：{required}")
    for required in lists["disciplines"]:
        if not _text(required):
            errors.append("scope.requested.disciplines 含空项")
        elif not any(_discipline_matches(required.strip(), d) for d in disciplines):
            errors.append(f"请求学科未覆盖：{required}")

    return errors


def _summary(data: dict) -> str:
    actions = [row for row in data.get("actions", []) if isinstance(row, dict)]
    sectors = {normalize_sector(row.get("sector")) for row in actions} - {None}
    groups = {SECTOR_GROUPS[code] for code in sectors}
    countries = {_norm(row.get("country")) for row in actions if _text(row.get("country"))}
    regions = {normalize_region(row.get("region")) for row in actions} - {None}
    disciplines = {row.get("discipline") for row in actions if row.get("discipline") in DISCIPLINES}
    groups_seen = {DISCIPLINES[d] for d in disciplines}
    non_purchase = sum(1 for row in actions if row.get("commercial_path") == "non_purchase")
    return (
        f"行业 {len(sectors)} 个/{len(groups)} 组；"
        f"国家 {len(countries)} 个；区域 {len(regions)} 个；"
        f"学科 {len(disciplines)} 个"
        f"（人文 {int('humanities' in groups_seen)}，"
        f"社科 {int('social_sciences' in groups_seen)}，"
        f"跨学科 {int('interdisciplinary' in groups_seen)}）；"
        f"动作 {len(actions)} 条；无购买 {non_purchase} 条"
    )


def main() -> int:
    if len(sys.argv) != 2:
        print("用法：coverage_lint.py <覆盖草稿.json>", file=sys.stderr)
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"无法读取草稿：{exc}", file=sys.stderr)
        return 2
    errors = validate_coverage(data)
    if errors:
        print("\n".join(f"FAIL {item}" for item in errors))
        return 1
    print(f"PASS 覆盖草稿结构通过（{_summary(data)}）")
    print("结构校验不代表真实需求、本地来源核实或市场证据。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
