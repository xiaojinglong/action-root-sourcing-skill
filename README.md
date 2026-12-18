# 动作词根选品 · Action-Root Sourcing

[English README](README.en.md)

> 从人、物、事真实发生的动作出发，得到可追溯的动作长表、标准动作词根和候选选品词。  
> **v0.1.0 Research Preview**：只生成候选方向与证据链，不保证爆款，也不是市场验证。

## 它解决什么

很多“选品”从商品名、品类或热点倒推。这个 skill 反过来走：

**具体场景 → 子场景/分支 → 动作长表 → 标准动作词根 → 候选产品关键词 → 丢弃清单 → 证据与本地核实 → 反证记录**

它适合：

- 把“一个马来西亚装卸工的一天”拆成可核对的动作和候选产品词；
- 分析一个事件、物品生命周期、节庆、办事流程或职业场景；
- 做跨行业/国家/人文社科的覆盖探针；
- 在行动层面寻找产品方向，再进入供给/价格/销量/测款验证。

## 它不是什么

- **不是“爆款推荐器”**：候选产品词不是已验证商品、真实搜索词、需求或市场结论。
- **不是市场验证**：没有价格、供给、销量、搜索量、竞争或用户访谈数据时，不编造这些。
- **不是文化百科**：不会把“某国人”当人格，也不编本地语言、法规、宗教或习俗。
- **不代替上架、下单、付费或专业法律/安全建议**。

## 60 秒演示

公开包附带两份完整的自包含 HTML 场景探针：

- [一个马来西亚装卸工的一天](examples/malaysian-loader-day.html)：职业/劳动场景，33 条动作、30 个动作词根，每个根都有主候选产品词。
- [墨西哥亡灵节：一家人夜间墓园之行](examples/01-mexico-dia-de-muertos-grave.html)：家庭/文化活动场景，27 条动作、20 个动作词根；明确区分题面参照词与推导候选。

生成源码在同目录的 `examples/` 下。所有详细动作都是模拟，不是对真实个人或家庭的观察。

## 快速开始

安装后直接给一个具体场景即可：

```text
一个马来西亚装卸工的一天
```

也可以收窄：

```text
只输出动作长表和动作词根，不要产品词：周末洗车
```

```text
给每个动作词根配一个最相关产品词；不能配实物的就标软件/流程/无实物，不要硬凑。
```

```text
做一个跨行业、跨国家的动作词根覆盖探针，列出缺口。
```

缺平台、市场、预算或商品名不会阻塞动作层；只阻塞后续验证。

## 安装

本 skill 是一个带 `SKILL.md` 的文件夹。把公开包的
`action-root-sourcing/` 文件夹放进你的 agent 的 skills 目录即可，例如：

```text
~/.agents/skills/action-root-sourcing    # Codex-style / 许多 agent harness
~/.claude/skills/action-root-sourcing    # Claude Code-style
```

Windows 下可用 `%USERPROFILE%\.agents\skills\action-root-sourcing`。如果 agent 提供 skill manager，按它的导入方式安装也可。安装后通常需要重载/重启 agent 才会重新扫描 skills。

更详细的安装说明、平台兼容性和排错见 [docs/INSTALL.md](docs/INSTALL.md)。

## 输出

默认交付是**可复读的 Markdown**：摘要 + 场景卡/分支 + 动作长表 + 动作词根 + 候选产品词 + 丢弃清单 + 证据/本地核实 + 反证记录。

按请求可以切换：

- **HTML**：自包含、可搜索/打印的报告页（见上面的例子）；
- **JSON**：便于 `scripts/action_root_lint.py` 做结构校验；
- **只要动作层**：用户说不要产品词时不强行扩层；
- **每根一个最相关产品词**：可选展示模式，但每根必须标清实物/软件/服务/流程/无购买路径，不得为了凑数硬配实物。

详细契约见 [docs/OUTPUT_CONTRACT.md](docs/OUTPUT_CONTRACT.md)。

## 当前验证状态

- P0 动作词根扩展：**37 个选样场景 / 19 个领域 / 1,951 条源动作**；32 个已映射，**30 个经内部独立 AI 裁判接受**，2 个未通过，5 个选样未映射。
- 30 个接受样本都是**动作层/源行映射回归样本**，不是完整 `scene_probe`，也不代表 85 场景全量或 4,169 条动作全量。
- 受控词根、linter、JSON 结构校验和回归测试都在维护者源仓库中；公开技能包不随附完整测试/CI。
- **尚未验证**：真实市场/价格/供给/销量/搜索量、当地语言词、真实家庭/工人访谈、跨模型稳定性和外部人类评审。

完整口径、失败与限制见 [docs/EVALUATION.md](docs/EVALUATION.md)；触发与行为评测用例/评分协议见 [evals/README.md](evals/README.md)。

## 公开范围

公开 v0.1 发布包含方法、`SKILL.md`、核心 references、校验脚本、模板、示例、评估/伦理文档和评测包。

**不包含**：27 个市场的完整原始语料、85 场景源库、P0 回归 fixtures/审计/仲裁记录、外部大 benchmark 原始目录，以及任何来源权利尚未确认的第三方摘录。详见 [docs/PUBLIC_SCOPE.md](docs/PUBLIC_SCOPE.md)。

## 使用边界与伦理

不要用来生成骚扰、歧视、隐私侵犯或对宗教/族群/弱势群体的刻板化内容；涉及文化、宗教、墓地、事故、儿童、个人数据等场景，必须保留本地核实、同意和访问边界。完整规则见 [docs/ETHICS.md](docs/ETHICS.md)。

## 许可证与署名

原创代码、脚本、模板和文档按 [Apache License 2.0](LICENSE) 提供。`references/country-regions.tsv` 等第三方数据保留其原有许可与署名，见 [NOTICE.md](NOTICE.md) 和 [references/country-data-NOTICE.md](references/country-data-NOTICE.md)。第三方 raw 语料不因本项目的 Apache 许可而被 relicensed。

## 参与贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。提交新词根、场景、来源或示例前，请先读 [docs/ETHICS.md](docs/ETHICS.md) 和 [docs/OUTPUT_CONTRACT.md](docs/OUTPUT_CONTRACT.md)；行为与社区规范见 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)，敏感问题报告见 [SECURITY.md](SECURITY.md)。

## 目录

| 路径 | 内容 |
|---|---|
| `SKILL.md` | agent 入口、模式、流水线、硬边界 |
| `references/` | 场景细化、动作词根、词表、覆盖、反证、选品 SOP 等方法文档（公开包只含方法层） |
| `scripts/` | 动作词根/覆盖/场景 linter 与报告渲染脚本 |
| `assets/` | HTML 报告模板 |
| `examples/` | 两个完整 HTML 场景探针及其生成源码 |
| `docs/` | 安装、输出契约、验证边界、伦理、公开范围、发布检查清单 |
| `evals/` | 触发与行为评测用例、评分规则和运行协议 |
| `tests/` | 维护者仓库的回归测试（公开 skill 包可不含） |
| `CHANGELOG.md`、`VERSION` | 版本与变更记录 |

版本：**0.1.0**（2026-12-18）。
