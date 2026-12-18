# 动作词根受控词表

版本：v0.1（2026-12-16）。配合 `SKILL.md` 和 `references/action-root-extraction.md` 使用。

## 用法

- **标准词根**是 `lowercase English base verb`，用于统一动作语义和跨语言检索；中文是释义。
- 同义/表层词只用于理解与扩词，**不单独计为标准根**。例如 `fix / fasten / lock / tie down` 归 `secure`。
- 词表是开放受控表，不是每个场景的封闭字典。找不到合适根时用 `new_root: <verb>`，并写英文原形、中文、作用实体、来源动作和路径，标“待词表复审”；不要把新词硬塞进相近根。
- 类别是附加元信息，不是拆子场景、过滤或选根的依据。
- 工具名从根剥离；工具、配件、耗材可成为实体/形态/选品词线索。
- 词根表以**主动操作**为主。动作长表仍可保留感知、情绪、姿态、等待等，用于理解场景；它们不进入标准根/实物选品词层。
- 本表用于所有行业的实物/非实物候选路径；具体供给、价格、销量和本地语言词必须后续验证。

## 受控表

| 类别 | 标准词根 | 中文 | 同义/表层词 | 备注与歧义 |
|---|---|---|---|---|
| 搬运/携带 | carry | 携带、搬运 | bear、haul | 人工短距携带；长距离批量运输优先 transport |
| 搬运/携带 | transport | 运输 | convey、move | 车辆/批次/路线运输 |
| 搬运/携带 | lift | 抬起、提起 | raise | 垂直抬升；不等于固定或支撑 |
| 搬运/携带 | load | 装载、装入 | load into | 货物/车辆/容器装载；小件插入优先 insert |
| 搬运/携带 | unload | 卸载、卸下 | unload from | 与 load 相对 |
| 搬运/携带 | pull | 拉、拽 | drag | 施力移动；从容器取出优先 retrieve |
| 搬运/携带 | push | 推 | shove | 施力移动 |
| 搬运/携带 | throw | 投掷 | toss | 一般投掷；抛线/网/种子优先 cast |
| 移动/出行 | walk | 走、步行 | go on foot | 主动移动；不是纯姿态；27 市场语料中的“走/步行”归此 |
| 移动/出行 | ride | 乘坐、骑行 | travel by, ride | 出行/骑乘；与驾驶、换乘区分 |
| 移动/出行 | park | 停放 | leave a vehicle | 停车/停放；不是单纯“停/等” |
| 固定/支撑 | secure | 固定、锁紧 | fix、fasten、lock、tie down、mount | mount 用于固定到基座/墙面时归此；tie 用于拴住防脱时也归此 |
| 固定/支撑 | support | 支撑、托住 | hold、prop、brace | 托住/支撑重量或形状 |
| 固定/支撑 | suspend | 悬挂 | hang、hang up | 悬吊；与平放/托住区分 |
| 收纳/整理 | store | 收纳、存放 | keep、save、contain | 把对象放进容器/位置并保存 |
| 收纳/整理 | pack | 打包、装箱 | package | 包装成可携带/运输的整体 |
| 收纳/整理 | sort | 分类、分拣 | classify、organize | 按类型/用途分组 |
| 收纳/整理 | wrap | 包裹、缠绕 | wind | 包覆在外；不等于 protect 的防护效果 |
| 收纳/整理 | stack | 码放、堆叠 | pile | 多层堆放 |
| 收纳/整理 | fold | 折叠、折回 | fold back、crease | 沿折痕折回/收束；close 只是合拢，wrap 是包覆 |
| 防护/隔离 | protect | 防护、遮挡 | cover、shield、guard | 保护对象；不等于 abstract 的“安心” |
| 防护/隔离 | insulate | 保温、隔热、绝缘 | thermally insulate | 冷热/电/声等隔离；说明具体介质 |
| 防护/隔离 | cushion | 缓冲、防震 | pad、buffer | 减震/防碰 |
| 防护/隔离 | repel | 驱赶、防 | drive away、ward off | 虫/水/动物等；少用“防”泛指 protect |
| 防护/隔离 | block | 阻挡 | obstruct、stop | 挡住通行/视线/物体；不是纯隔离 |
| 防护/隔离 | isolate | 隔离 | separate、quarantine | 分隔对象/区域/人群；谨慎用于敏感语境 |
| 组装/搭建 | assemble | 组装 | put together、build | 把部件合成整体 |
| 组装/搭建 | setup | 架设、布置 | set up、rig | 布置设备/结构并准备使用 |
| 组装/搭建 | adjust | 调节、调整 | tune | 调松紧/高度/位置；不等于 assemble |
| 维护/修复 | repair | 维修、检修 | service、overhaul | 由人员恢复可用；可走 service 路径；fix 归 secure，不等于 repair |
| 维护/修复 | replace | 更换、替换 | swap、substitute | 用新件替换旧件并使就位；不要与 remove+insert 重复累计 |
| 维护/修复 | sew | 缝合、缝补 | stitch、mend | 针线连接；与 attach 贴挂、apply 施加区分 |
| 连接/绑定 | bind | 系、捆、扎 | tie、strap | tie 用于把两件系在一起时归此；strap 收紧固定时优先 secure |
| 连接/绑定 | attach | 连接、贴上、挂上 | affix、link | 泛用挂接；钩住优先 hook，悬挂优先 suspend |
| 连接/绑定 | connect | 接通、连接 | join、hook up | 管道/电路/系统连接；普通贴挂优先 attach |
| 投放/抛投/准备 | bait | 挂饵、投饵 | bait up | 动词；名词 `bait` 是实体，按词性区分 |
| 投放/抛投/准备 | cast | 抛投线/网/种子 | fling (line/net)、cast out | 不是通投；一般投掷用 throw |
| 投放/抛投/准备 | apply | 涂抹、施加 | rub、spread、put on | 药/涂层/防晒等；不等于 protect 的结果 |
| 投放/抛投/准备 | fill | 装填、灌装 | charge | 把容器/空间装满；区别于 load 的车辆批次 |
| 投放/抛投/准备 | pour | 倒出、倾倒 | pour out | 液体/颗粒从容器倒出 |
| 投放/抛投/准备 | mix | 混合、搅拌 | stir、blend | 把多种物料混匀 |
| 投放/抛投/准备 | dispense | 分发、挤出、定量取用 | dose、issue | 从容器/设备取定量；与 pour 的倾倒区分 |
| 抓取/捕获 | grab | 抓取 | seize、snatch | 用手快速抓取 |
| 抓取/捕获 | scoop | 捞取、舀取 | ladle | 用勺/网/铲等工具捞取 |
| 抓取/捕获 | catch | 捕获、接住 | capture | 动态捕获或接住；`hook` 是带钩的具体方式 |
| 抓取/捕获 | hook | 钩住、钩取 | gaff | 用钩钩住/钩取；钓鱼的 hook 动作归此，泛挂接用 attach |
| 抓取/捕获 | release | 放流、释放 | let go、set free | 把捕获物/被控制物放开归还；与 throw 抛出、remove 取下区分；可为无购买/流程路径 |
| 收放/卷绕 | reel | 收线、卷绕 | wind、spool | 从线/绳/带卷收；钓鱼收线归此；与 retrieve（从容器取出）区分 |
| 切割/修整/启闭 | cut | 切、割 | slice、saw | 工具/对象决定形态；不要笼统写“弄开” |
| 切割/修整/启闭 | trim | 修剪、修整 | clip、prune | 修边/剪除多余部分 |
| 切割/修整/启闭 | open | 打开、开启 | unseal、unlock | 打开容器/门/包装；不是 cut |
| 切割/修整/启闭 | close | 关闭 | shut | 关闭容器/门/设备 |
| 切割/修整/启闭 | seal | 密封、封口 | seal up | 封严防漏/防潮；不是单纯 close |
| 清洁/冲洗 | clean | 清洁 | cleanse | 通用清洁；wash/wipe/rinse 的具体方式单列 |
| 清洁/冲洗 | wash | 水洗 | scrub、launder | 用水/清洗剂洗；与 wipe 区分 |
| 清洁/冲洗 | wipe | 擦拭 | mop、dab | 用布/海绵擦拭表面 |
| 清洁/冲洗 | rinse | 冲洗 | flush | 用流体冲掉残留；区别于 wash 的清洗 |
| 清洁/冲洗 | dry | 擦干、干燥 | dry off、drain | 去除水分；不等于清洁本身 |
| 清洁/冲洗 | shake | 甩、抖 | shake off、flick | 抖动去除附着的水/物；不等于 dry 的静置晾干或 wipe 的擦拭 |
| 照明/信号 | illuminate | 照明 | light（照明义）、shine | `light` 指照明时归此；点火另走 new_root: ignite |
| 照明/信号 | signal | 发信号、示意 | gesture、wave | 发出可被看见/听到的信号 |
| 测量/标记/记录 | measure | 测量 | gauge | 取得尺寸/重量/温度等量值 |
| 测量/标记/记录 | mark | 标记、划线 | mark out | 在表面做记号 |
| 测量/标记/记录 | label | 贴标、标注 | tag | 加标签/标识信息 |
| 测量/标记/记录 | record | 记录 | log、note | 保存信息/数据 |
| 测量/标记/记录 | count | 计数 | tally | 数数量 |
| 测量/标记/记录 | check | 核对、检查 | verify | 对照标准/清单核验 |
| 组织/流程 | approve | 审批、批准 | authorize、sign off | 需要权限/资格；有责任的决定性操作，不是“觉得可以”；可为 process/service |
| 组织/流程 | notify | 通知、告知 | inform、alert | 主动发出信息；不是感知；公告/短信/系统等可作为形态 |
| 组织/流程 | train | 培训、训练 | instruct、drill | 对人/动物的培训；可为服务/流程/设备；不等同于“学习”本身 |
| 组织/流程 | handover | 交接、移交 | transfer、hand off | 责任/物品/信息交接；与 transport 实物运输区分 |
| 数据/系统 | backup | 备份、保存副本 | back up、duplicate | 数据/文件/物品副本；可为软件/存储 |
| 数据/系统 | migrate | 迁移、搬迁 | transfer、move | 数据/馆藏/系统迁移；与 transport 实物运输区分 |
| 数据/系统 | search | 检索、查找 | look up、query | 信息检索；不是纯感知；工具/数据库可辅助 |
| 取放/进出 | retrieve | 取出、拿取 | take out、extract、pick out | 从容器/位置拿出；与 pull 的施力移动区分 |
| 取放/进出 | place | 放置、放下 | put、set down | 放到某位置；与 store 的长期收纳区分 |
| 取放/进出 | insert | 插入、放入 | put in | 小件/插槽/开口；车辆装载用 load |
| 温度/保存 | heat | 加热 | warm、reheat | 升温；不等于 cook 的整个烹饪过程 |
| 温度/保存 | cool | 冷却、降温 | chill | 降温；冷藏保存优先 refrigerate |
| 温度/保存 | refrigerate | 冷藏 | keep cold、chill | 低温保存；需说明食物/药品等对象 |
| 穿戴/脱卸 | wear | 穿戴 | put on、don | 衣物/护具/装备穿戴；`carry` 是携带，不等于 wear |
| 穿戴/脱卸 | remove | 取下、脱下、移除 | take off、doff | 从身上/固定位置移除；从容器拿出用 retrieve |

## 同义簇的固定标准根

| 标准根 | 必须并入的同义表达（示例） |
|---|---|
| secure | fix、fasten、lock、tie down、mount |
| protect | cover、shield、guard |
| store | keep、save、contain |
| support | hold、prop、brace |
| illuminate | light（照明义）、shine |
| bind | tie（把两件系在一起时） |
| attach | hook up（泛挂接；电气/系统接通用 connect） |

同义簇用于扩词和一致性测试，**不是**把同义表达当成多个标准根重复计数。表中未列出的同义表达按语义就近归一；若是新功能，走 `new_root`，不要一义多根。

## 新增根记录

```json
{
  "new_root": "verb_in_base_form",
  "zh": "中文释义",
  "why_existing_roots_insufficient": "为什么现有标准根不够",
  "typical_entities": ["对象"],
  "source_action_ids": ["A01"],
  "status": "pending_vocabulary_review"
}
```

新增根必须先记录来源动作和实体；只有功能语义确实不能被现有根覆盖时才新增。无法判断是否新根时，保留原文并在备注写歧义，不强行选择。
