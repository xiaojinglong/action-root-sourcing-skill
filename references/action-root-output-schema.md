# 动作词根 / 产品关键词的结构化输出（可选）

这是给回归和机器检查用的 JSON 形态，不替代默认 Markdown 交付，也不是市场验证工具。

## 用途与边界

- 检查结构、字段、受控词根、动作/根/关键词引用、分支引用和宽场景最低量。
- **不检查**：来源真假、动作是否真的发生过、动作与实体是否语义合理、工具是否被当实体、关键词是否有市场、文化/本地事实、价格、销量或供给。
- 语义判断、证据核实和独立反证仍按 `SKILL.md`、`action-root-extraction.md` 和 `adversarial-review.md` 做。本检查通过不等于选品或需求验证。
- 本格式只录入根动作与需要追溯的动作；感知/等待/姿态等语境行可以留在 Markdown 报告中，不必写入这份 JSON。

## 字段

- 顶层：`schema_version`（必须为 `0.1`）、`scene`、`actions`、`roots`、`product_keywords`；`discarded` 可选。
- `scene`：`title`、`type`、`wide`、`branches` 必填；`mode`（若给出须为已知模式）、`country_context` 可选。`branches[]` 至少含 `id` 和 `trigger`，可带 `condition`、`unknown`。
- `actions[]`：`id`、`stage`、`branch`、`actor`、`trigger`、`verb`、`object`、`current_method`、`constraint`、`goal`、`evidence`、`source` 必填。
  - `evidence` 只能为 `observed`、`prompt`、`simulated`、`inferred`。
  - `branch` 可为 `"all"` 或分支 id 的列表，必须引用 `scene.branches` 中已声明的 id。
  - 宽场景：`wide=true` 时至少 21 条动作、5 个不同阶段、3 条分支。计数是跨分支候选并集，不表示同一趟全部发生。
- `roots[]`：`id`、`canonical`、`entity`、`entity_origin`、`action_ids`、`branch`、`path` 必填；`synonyms` 可选。
  - `path` 为 `physical`、`software`、`service`、`process`、`non_purchase` 或 `unknown`。
  - `canonical` 必须出现在 `action-root-vocabulary.md` 的受控表；否则必须带 `new_root`：`definition`、`reason`、`review_status: "pending_review"`。
  - 已在词表中的根不要再写 `new_root`；旧探针里过期的 `new_root` 标记会被检查出来。
  - `action_ids` 必须非空且指向存在的动作。
- `product_keywords[]`：`id`、`term`、`root_id`、`entity`、`form`、`action_ids`、`branch`、`path`、`status` 必填；`composite`、`secondary_root_ids` 可选。
  - 一个关键词必须引用一个主根 `root_id`；其 `action_ids` 必须属于该根（复合时属于主根或次根）。
  - 复合功能词须显式 `"composite": true` 并给出非空的 `secondary_root_ids`；有次根时不能省略 `composite`。
  - `path` 为 `non_purchase` 时 `term`/`form` 可留空；其余路径须非空。
- `discarded[]`（可选）：对象列表，每项含非空 `text` 和 `reason`。

## 示例

```json
{
  "schema_version": "0.1",
  "scene": {
    "mode": "scene_probe",
    "type": "object",
    "title": "折叠伞晾干",
    "wide": false,
    "branches": [
      {"id": "B1", "trigger": "有悬挂点"},
      {"id": "B2", "trigger": "无悬挂点"}
    ]
  },
  "actions": [
    {
      "id": "A01",
      "stage": "S1",
      "branch": "B1",
      "actor": "使用者",
      "trigger": "湿伞回家",
      "verb": "悬挂",
      "object": "折叠伞",
      "current_method": "未知",
      "constraint": "未知",
      "goal": "伞面展开",
      "evidence": "simulated",
      "source": "题面：雨季回家"
    },
    {
      "id": "A02",
      "stage": "S1",
      "branch": "B2",
      "actor": "使用者",
      "trigger": "湿伞回家",
      "verb": "放置",
      "object": "折叠伞",
      "current_method": "未知",
      "constraint": "未知",
      "goal": "伞面展开",
      "evidence": "simulated",
      "source": "题面：雨季回家"
    }
  ],
  "roots": [
    {
      "id": "R01",
      "canonical": "suspend",
      "synonyms": ["hang"],
      "entity": "折叠伞",
      "entity_origin": "explicit",
      "action_ids": ["A01"],
      "branch": "B1",
      "path": "physical"
    },
    {
      "id": "R02",
      "canonical": "place",
      "entity": "折叠伞",
      "entity_origin": "explicit",
      "action_ids": ["A02"],
      "branch": "B2",
      "path": "physical"
    }
  ],
  "product_keywords": [
    {
      "id": "P01",
      "term": "晾伞架",
      "root_id": "R01",
      "entity": "折叠伞",
      "form": "悬挂",
      "action_ids": ["A01"],
      "branch": "B1",
      "path": "physical",
      "status": "candidate"
    }
  ]
}
```

## 运行

在 skill 根目录运行：

```text
python scripts/action_root_lint.py path/to/draft.json
```

- 退出码 0：字段、标准根、引用和宽场景最低量通过；会输出动作/根/关键词数量。
- 退出码 1：有错误，按 `ERROR:` 列出。
- 本工具只做机械校验。真实动作、来源、文化语境、工具/实体关系和产品需求仍需按 skill 的规则与反证角色核实。
