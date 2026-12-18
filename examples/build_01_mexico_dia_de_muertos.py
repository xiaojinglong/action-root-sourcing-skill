# -*- coding: utf-8 -*-
"""Build the Mexico Día de Muertos family night cemetery scene-probe HTML page."""
from pathlib import Path
import html
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_malaysian_loader_day import IFRAME_STYLE, table_markup, esc, path_badge

OUT = Path(__file__).with_name("01-mexico-dia-de-muertos-grave.html")

SCENE_CARD = [
    ("scene_type", "事/活动 × 人/家庭 × 物/祭品 × 场所/墓地"),
    ("title", "墨西哥亡灵节：一家人夜里到墓地扫墓、摆供、点烛、彩绘脸、吹奏小乐器"),
    ("country/context", "墨西哥（Día de Muertos 语境）；具体州/市/社区/墓地未指定；家庭的语言、族群、宗教、阶层、年龄和收入未指定，不作推断"),
    ("actors", "家庭成员（成年/未成年、人数与关系未定）；逝者（不在场）；墓园管理或保安（是否在场未知）；B1b/B2b 下可能有本地脸绘师或乐手"),
    ("object/event", "墓碑/墓位；万寿菊（cempasúchil）；蜡烛/电子蜡烛；逝者喜爱的食物；清洁工具；彩绘用品；小吹奏乐器"),
    ("place/time", "墓地夜间；Día de Muertos 期间；具体日期、地点、天气、夜间开放与规则未定"),
    ("goal/trigger", "一家人按自己的方式纪念逝者；题面给出的核心行为：清扫墓碑、摆万寿菊、点燃蜡烛、摆放逝者爱吃的食物、彩绘脸、吹奏小乐器"),
    ("hard_facts", "墨西哥亡灵节、一家人、夜里到墓地；清扫墓碑、摆万寿菊、点燃蜡烛、摆放逝者爱吃的食物、彩绘脸、吹奏小乐器"),
    ("assumptions", "家庭能进入墓园并在夜间停留；物品可带入；有基本照明；没有假定特定祈祷、通宵、饮酒、共餐或宗教仪式；如不允许明火则走 B3b"),
    ("unknowns", "具体州/社区/墓地、日期、家庭人数/年龄、逝者爱吃的食物、具体乐器与曲目、彩绘图案与由谁画、彩绘/音乐是否外包、墓园规则（夜间/明火/音乐/摄影）、语言、天气、花费"),
    ("evidence", "题面（prompt）＋公开来源线索（source）＋夜间过程细节（simulated）＋未核实条件/实体（inferred）；不是观察"),
]

SCENE_NOTE = (
    "Día de Muertos 不是一种全国统一、人人都一模一样的习俗：来源资料都强调地区、社区、城乡和家庭之间的差异。"
    "本页只写题面指定的这次“一家人夜间到墓地”的实践：不把夜晚进墓园、彩绘脸或吹奏乐器写成所有墨西哥家庭的默认行为，"
    "也不推断这家人是何种宗教、族群、阶层或语言身份。墓园是否允许夜间进入、明火、音乐或摄影都要另查。"
    "本页不涉及开棺、迁坟或遗骸处理；只做墓碑/墓位表面的清扫、摆放和离开。"
)

BRANCH_NOTE = (
    "B1/B2/B3 是三条条件轴：每对 a/b 在一次探访中互斥，不同轴可以组合（例如 B1a + B2a + B3a）。"
    "动作行、根表和产品词都标注适用条件，不能把 a/b 两条路线加在同一次夜间过程里。"
)

BRANCHES = [
    {
        "id": "B1a",
        "axis": "B1 脸绘路径",
        "trigger": "出门前完成彩绘；由自己或家人画；不想在墓地现场开画",
        "changes": "动作 A04 在 S1 执行；彩绘用品随行但不在墓地开画；减少现场的镜子和灯光需求",
        "arp": "A：家人（自己或互相）；R：脸彩、镜子、洁面湿巾、家中水/灯；P：先完成再出发",
        "unknown": "颜料是否皮肤适用、由谁画、图案未定",
    },
    {
        "id": "B1b",
        "axis": "B1 脸绘路径",
        "trigger": "到墓地现场画；由家人画，或请本地脸绘师",
        "changes": "S5 执行 A20/A21；需要便携镜、手机灯/头灯、湿巾；如请脸绘师，可能排队/付费",
        "arp": "A：家人或本地脸绘师；R：便携镜、头灯/手机灯、脸彩、湿巾、支付方式未知；P：在墓边完成",
        "unknown": "现场照明/天气、皮肤适用性、费用、场地是否允许",
    },
    {
        "id": "B2a",
        "axis": "B2 演奏者",
        "trigger": "家人自己吹奏",
        "changes": "S6 的 A22 由家人执行；不必然有演出费；需自带小乐器",
        "arp": "A：家人；R：自带小乐器；P：在墓边奏乐",
        "unknown": "乐器类型、演奏技能、墓园噪音/时段规则",
    },
    {
        "id": "B2b",
        "axis": "B2 演奏者",
        "trigger": "邀请或雇请本地乐手",
        "changes": "S6 由乐手演奏；家庭需联系/付费；乐器、交通和时段增加",
        "arp": "A：本地乐手；R：乐器、联系方式、费用/交通未知；P：在墓边奏乐",
        "unknown": "价格、曲目、许可、是否与家人合奏",
    },
    {
        "id": "B3a",
        "axis": "B3 烛火",
        "trigger": "墓园允许明火蜡烛",
        "changes": "A17 点燃、A19 检查、A24/A25 熄灭；需要点火器和防风/防火；不能无人看管",
        "arp": "A：家人；R：蜡烛、点火器、烛台/防火垫；P：点烛并安全收尾",
        "unknown": "明火规则、风、干草/纸花、儿童/宠物是否在场（不假定）、现场消防要求",
    },
    {
        "id": "B3b",
        "axis": "B3 烛火",
        "trigger": "禁明火，或家庭改用电子蜡烛",
        "changes": "不用 A17/A24/A25；A18 点亮电子蜡烛；A16 仍放蜡烛位；携带电池/开关；无火焰检查",
        "arp": "A：家人；R：LED 蜡烛、电池；P：无明火完成点烛意象",
        "unknown": "是否允许电子灯、亮度/便利、场地规则",
    },
]

SUBSCENES = [
    ("S1", "出门前准备", "家中/市场/门口；家人", "装食物、装万寿菊、装用品；B1a 彩绘；搬上车/门口", "从出门前准备到可以出发；交通方式和购买地点未知"),
    ("S2", "夜间到墓地", "晚间道路、墓园入口、墓位旁", "到达、照明找墓位、携带用品到墓位", "从到达入口到用品放在墓位旁；夜间开放/照明/地形未知"),
    ("S3", "清扫墓位", "墓碑前/墓位旁", "清除旧物、拔草、清扫、擦拭、装袋", "从开始清理到墓位表面无旧物和杂物；垃圾点未知"),
    ("S4", "摆供与点烛", "墓碑前", "摆万寿菊、摆食物、摆蜡烛；B3a 点燃或 B3b 点亮电子蜡烛；检查稳定", "从摆放花与食物到烛光就位并稳定；摆放布局未指定"),
    ("S5", "现场彩绘", "墓碑旁（B1b）；家人或脸绘师", "清洁脸部、涂抹彩绘", "从干净的脸到彩绘完成；B1a 时此步在 S1 已完成"),
    ("S6", "奏乐与停留", "墓碑旁；家人或乐手", "吹奏小乐器、停留/守候", "从演奏开始到家人停留；B2a/B2b 条件；通宵未假定"),
    ("S7", "收尾离开", "墓碑旁/墓园出口", "B3a 熄灭并确认、收拢用品、离开", "从收拢到离开墓园；带走/留下什么按家庭和场地规则"),
]

# id, phase, branch/condition, role, action, method/constraint, observable result, root, evidence
ACTIONS = [
    ("A01", "S1", "全", "家人", "把逝者爱吃的食物装入带盖容器", "食物种类未知；保温/防漏/携带时间未知", "食物装好待带", "R01", "sim"),
    ("A02", "S1", "全", "家人", "把万寿菊扎束、装进提篮或袋", "花束/品种/包装未知；避免压伤", "花束可携带", "R02", "sim"),
    ("A03", "S1", "全", "家人", "把蜡烛、点火器、彩绘用品、小乐器、清洁工具装入提篮/袋", "多件用品需分装；场地规则未知", "用品齐备", "R03", "sim"),
    ("A04", "S1", "B1a", "家人", "在出门前给需要的人完成脸部彩绘", "图案未定；皮肤适用性/谁画未知", "彩绘完成", "R04", "prompt+sim"),
    ("A05", "S1", "全", "家人", "把食物、花和用品搬到车上/门口", "夜间搬运；车辆/工具未知", "用品装载/集结", "R05", "sim"),
    ("A06", "S2", "全", "家人", "到达墓地入口", "开放时间、夜间权限、交通未知", "到达", "—", "sim"),
    ("A07", "S2", "全", "家人", "用手机/手电照明找到墓位与台阶", "黑暗、天气、地面未知", "找到墓位", "R06", "sim"),
    ("A08", "S2", "全", "家人", "把用品从入口/车上带到墓位", "距离、地形、负重未知", "物品到墓位", "R05", "sim"),
    ("A09", "S3", "全", "家人", "清除旧花、旧祭品等旧物", "旧物归属/处置规则未知", "旧物清除", "R07", "sim"),
    ("A10", "S3", "全", "家人", "拔除墓位附近的杂草", "杂草/工具/墓石保护未知", "杂草移除", "R08", "sim"),
    ("A11", "S3", "全", "家人", "清扫墓碑和墓位上的尘土、落叶", "清扫工具/水源未知", "表面清洁", "R09", "prompt+sim"),
    ("A12", "S3", "全", "家人", "用湿布擦拭墓碑表面", "材质/清洁剂未知", "墓碑擦拭", "R10", "sim"),
    ("A13", "S3", "全", "家人", "把杂草、旧物、尘土装袋", "垃圾点未知", "垃圾入袋", "R11", "sim"),
    ("A14", "S4", "全", "家人", "把万寿菊摆在墓碑前/墓位旁", "摆放布局未指定", "花已摆好", "R12", "prompt+sim"),
    ("A15", "S4", "全", "家人", "把食物摆到墓前", "具体食物、摆放位置、是否共餐未知", "食物已摆", "R13", "prompt+sim"),
    ("A16", "S4", "全", "家人", "把蜡烛摆在墓前", "烛台/位置/明火规则未知", "蜡烛就位", "R14", "prompt+sim"),
    ("A17", "S4", "B3a", "家人", "点燃蜡烛", "明火是否允许、风/易燃物未知", "蜡烛点燃", "R15", "prompt+sim"),
    ("A18", "S4", "B3b", "家人", "打开/点亮 LED 蜡烛", "电子蜡烛可用性未知", "LED 亮起", "R16", "sim"),
    ("A19", "S4", "B3a/B3b", "家人", "检查蜡烛稳定并避开纸花、干草", "风、位置、物质未知", "蜡烛稳定", "R17", "sim"),
    ("A20", "S5", "B1b", "家人", "用湿巾或清水清洁脸部", "皮肤状况/清洁用品未知", "脸部清洁", "R18", "sim"),
    ("A21", "S5", "B1b", "家人或脸绘师", "在脸上完成彩绘", "图案/由谁画/皮肤适用性未知", "彩绘完成", "R04", "prompt+sim"),
    ("A22", "S6", "B2a/B2b", "家人或乐手", "吹奏小乐器", "乐器类型/技能/音乐规则未知", "音乐响起", "R19", "prompt+sim"),
    ("A23", "S6", "全", "家人", "与家人在墓边停留/守候", "是否有座位、天气、通宵未定", "家人停留", "—", "sim"),
    ("A24", "S7", "B3a", "家人", "熄灭明火蜡烛", "火焰/风/余烬未知", "火焰熄灭", "R20", "sim"),
    ("A25", "S7", "B3a", "家人", "确认蜡烛/余烬已灭", "暗处/风力/场地规则未知", "无火焰/余烬", "R17", "sim"),
    ("A26", "S7", "全", "家人", "把可带回的容器、花束残余和用品收拢好", "哪些带走/留在现场未知", "用品收好", "R03", "sim"),
    ("A27", "S7", "全", "家人", "一家人离开墓地", "交通/夜间安全未知", "离开", "—", "sim"),
]

# id, canonical, zh, entity, actions, branch, path, keyword, type, alternate, pending
ROOTS = [
    ("R01", "pack", "打包、装入", "食物（及其容器）", "A01", "全", "physical", "带盖保温食盒", "实物", "备选：食篮/保温袋", False),
    ("R02", "pack", "打包、装入", "万寿菊（cempasúchil）", "A02", "全", "physical", "花束保护套", "实物", "备选：提篮/花束套袋", False),
    ("R03", "pack", "打包、装入", "祭扫用品（蜡烛/彩绘/乐器/清洁工具）", "A03,A26", "全", "physical", "祭扫用品收纳篮", "实物", "备选：分格收纳袋", False),
    ("R04", "apply", "涂抹、施加", "脸部", "A04,A21", "B1a/B1b", "physical", "脸部彩绘套装", "实物", "备选：脸彩刷/水溶性脸彩；图案未定", False),
    ("R05", "carry", "搬运、携带", "祭扫用品", "A05,A08", "全", "physical", "折叠手推车", "实物", "备选：带轮提篮/肩背袋", False),
    ("R06", "illuminate", "照明", "墓园通道/墓位", "A07", "全", "physical", "头灯", "实物", "备选：手电筒/营灯", False),
    ("R07", "remove", "移除、拆下", "旧花/旧祭品", "A09", "全", "physical", "长柄垃圾夹", "实物", "备选：一次性手套", False),
    ("R08", "remove", "移除、拆下", "杂草", "A10", "全", "physical", "除草小铲", "实物", "备选：园艺手套", False),
    ("R09", "clean", "清洁", "墓碑/墓位", "A11", "全", "physical", "墓碑清洁刷", "实物", "备选：软毛刷/清洁喷瓶", False),
    ("R10", "wipe", "擦拭", "墓碑表面", "A12", "全", "physical", "超细纤维擦布", "实物", "备选：吸水抹布", False),
    ("R11", "pack", "打包、装入", "垃圾", "A13", "全", "physical", "垃圾袋", "实物", "备选：垃圾夹/落叶袋", False),
    ("R12", "place", "放置、放下", "万寿菊（cempasúchil）", "A14", "全", "physical", "墓碑花插", "实物", "备选：花器/花束固定架", False),
    ("R13", "place", "放置、放下", "食物", "A15", "全", "physical", "供品托盘", "实物", "备选：带盖供盘", False),
    ("R14", "place", "放置、放下", "蜡烛", "A16", "全", "physical", "防风烛台", "实物", "备选：烛杯/烛罐", False),
    ("R15", "ignite", "点燃、点火", "蜡烛", "A17", "B3a", "physical", "防风点火器", "实物", "备选：长柄火柴/打火器；new_root 待审", True),
    ("R16", "illuminate", "照明、点亮", "LED 蜡烛", "A18", "B3b", "physical", "电子蜡烛", "实物", "备选：太阳能墓灯", False),
    ("R17", "check", "核对、检查", "蜡烛/烛火", "A19,A25", "B3a/B3b", "physical", "防火烛垫", "实物", "备选：防风烛罩/阻燃垫", False),
    ("R18", "clean", "清洁", "脸部", "A20", "B1b", "physical", "温和洁面湿巾", "实物", "备选：卸妆湿巾/洁面巾", False),
    ("R19", "play", "演奏、吹奏", "小乐器（类型未知）", "A22", "B2a/B2b", "physical", "陶笛", "实物", "备选：短笛/小型吹奏乐器；形态候选，new_root 待审", True),
    ("R20", "extinguish", "熄灭", "蜡烛", "A24", "B3a", "physical", "灭烛罩", "实物", "备选：烛火剪/耐热盖；new_root 待审", True),
]

REFERENCE_WORDS = [
    ("墓碑/墓位", "地点与清扫对象", "只做表面清扫；不涉及开棺、迁坟、遗骸处理；不以真实姓名/墓址为样本"),
    ("万寿菊", "题面明确的摆放花材", "西语材料中可见 cempasúchil；不同社区花材/名称可能不同；本页仅作为题面参照词，不自动算推断候选"),
    ("蜡烛", "题面明确的点亮对象", "明火是否允许未知；B3a/B3b 分开；不假定烛台/材质"),
    ("逝者爱吃的食物", "题面明确的摆放供品", "具体菜名未知；不假定 pan de muerto、mole 等；不写“逝者会吃”的物理说法"),
    ("彩绘脸", "题面明确的动作/外观", "图案、由谁画、画给谁、是否所有家人都画未知；不默认某一种造型"),
    ("小乐器", "题面明确的演奏对象", "类型/调性/曲目未知；陶笛/短笛等只是可能的形态，不是用户原词"),
]

DISCARDS = [
    ("开棺、迁坟、处理遗骸", "不在题面；涉及遗体/墓地管理权限，不能当作本场景动作", "仅保留墓碑表面清扫"),
    ("祈祷、念经、唱歌、饮酒、在墓地吃正餐", "可能是某些家庭的实践，但题面未出现；不默认", "B1–B3 条件之外的本地核实项"),
    ("通宵守夜/带被褥", "题面只说“夜里到墓地”，未说通宵", "A23 只写停留/守候，不推定过夜"),
    ("特定食物（pan de muerto、mole、tamales 等）", "题面只说“逝者爱吃的食物”，未给具体菜名", "只保留食物类别；不编地方菜"),
    ("特定脸绘图案/calavera/Catrina", "题面只说“彩绘脸”，未指定图案或风格", "A21 写“彩绘”，不默认图案"),
    ("特定乐器类型（ocarina、flute、trumpet）", "题面只说“小乐器/吹奏”，类型未知", "产品词只给形态候选；不冒充已指定"),
    ("拍照、录像、直播、旅游合影", "题面未出现；墓园对摄影的规则/其他悼念者的同意未知", "不包含；本地核实"),
    ("购买、比价、选品评分、销量/报价", "属于后续选品/市场验证，不是本次场景探针", "只给候选词，不写商品结论"),
    ("“墨西哥人都这样”", "把地方/家庭实践当国民性", "只写题面这一家人的这一夜；区域差异已列入证据"),
]

SOURCES = [
    (
        "Secretaría de Turismo — México celebra sus tradiciones e invita a descubrir sus destinos en Día de Muertos",
        "https://www.gob.mx/sectur/es/articulos/mexico-celebra-sus-tradiciones-e-invita-a-descubrir-sus-destinos-en-dia-de-muertos?idiom=es",
        "官方旅游部门文章强调各地区庆祝形式多样（Noche de Ánimas、Xantolo、Festival de Día de Muertos、Desfile de Alebrijes 等）；来源为公开页面，未做实地核实。",
    ),
    (
        "Secretaría de Cultura — La Secretaría de Cultura conmemorará el Día de Muertos con una amplia cartelera",
        "https://www.gob.mx/cultura/prensa/la-secretaria-de-cultura-del-gobierno-de-mexico-conmemorara-el-dia-de-muertos-con-una-amplia-cartelera",
        "提到 UNESCO 2008 年将 Día de Muertos 列入人类非物质文化遗产；强调传统由各社区实践、再创造和传承，形式多样。",
    ),
    (
        "CONEVYT — La celebración del Día de Muertos (educación)",
        "https://www.conevyt.org.mx/colaboracion/colabora/objetivos/libros_pdf/mes4_u13lecc1.pdf",
        "教材式介绍：11 月初的仪式、11 月 1 日夜间的祭坛、11 月 2 日扫墓；在部分地区家庭会在墓地停留整夜甚至过夜；不是全国统一规则。",
    ),
    (
        "INAH Diario de Campo — Día de Muertos en Michoacán (artículo)",
        "https://revistas.inah.gob.mx/index.php/diariodecampo/article/download/5599/6444/10589",
        "讨论米却肯州内农村/城市、原住民/非原住民、家庭/社区实践的差异；可见有的白天扫墓、有的带音乐/食物；不能代表全国。",
    ),
    (
        "INAH — El Museo Nacional de Antropología recibirá la tradición de Día de Muertos de Santa Rosa Xochiac",
        "https://www.inah.gob.mx/images/boletines/2026/485/Boletin_485.pdf",
        "具体社区把食物和音乐带入 Día de Muertos；用来提醒社区差异，不是给题面家庭套用某一地方仪式。",
    ),
    (
        "Secretaría de Cultura — El Petate 2026 (publicación)",
        "https://alasyraices.gob.mx/petate-2026.pdf",
        "官方文化出版物中出现祭坛中的 veladoras（蜡烛）、cempasúchil（万寿菊）等元素；这些是语境线索，不是所有家庭必须使用同一组物品。",
    ),
]

VERIFY_ITEMS = [
    "具体州/社区/墓园；夜间是否开放、是否允许进入、是否允许停留；谁有管理权限。",
    "这个家庭自己的纪念方式：逝者是谁、关系、爱吃的食物、谁画脸、画什么、谁演奏、乐器类型、是否请人。",
    "墓园规则：明火蜡烛、LED 蜡烛、音乐/音量、食物放置、摄影/录像、垃圾和旧祭品的处理。",
    "语言与称呼：使用西班牙语、原住民语言或其他语言；cempasúchil 等西语词只来自公开材料，不代表这家人日常用语；本地语言产品词未验证。",
    "天气、夜间照明、地面/台阶、降雨、风；是否会影响蜡烛、彩绘和停留。",
    "皮肤安全：脸彩/卸妆用品是否适合所有参与者；避免把脸彩给不需或不愿画的人；儿童/敏感皮肤需另查。",
    "消防安全：明火与干草、纸花、布料、风的距离；是否有灭火/替代方案；谁负责熄灭和确认。",
    "是否祈祷、共餐、饮酒、通宵、邀请他人或旅游/摄影；这些在题面未出现，不能默认。",
    "交通、照护、无障碍和个人健康状况；如题面家庭有相关成员，需单独安排，不能当作不存在。",
    "所有市场/商品验证：没有价格、供给、销量、搜索量或本地语言关键词数据。",
]

REVIEW = [
    ("CH-01", "国别/文化本质化", "把“墨西哥亡灵节”写成所有墨西哥家庭都夜间上墓地、都彩绘脸、都演奏", "只写题面这一家人的这一夜；来源显示地区/社区/城乡/家庭差异；不做国民性结论", "keep，限本场景"),
    ("CH-02", "行动证据", "用户给了 6 个动作；其他清扫细目、装袋、检查蜡烛、收尾是模拟的", "把用户直接给出的动作标 prompt+sim；补充步骤标 sim/inferred；不写成 observed", "保留为模拟"),
    ("CH-03", "脸绘泛化", "题面只说“彩绘脸”，没有指定图案、由谁画、是否所有人", "A04/A21 只写 apply×face（彩绘）；图案/执行者/人数列为未知；不默认 calavera/Catrina", "revise 为未知"),
    ("CH-04", "乐器泛化", "题面只说“小乐器/吹奏”，不能当陶笛或短笛", "R19 的 entity 是“小乐器（类型未知）”；陶笛/短笛只作形态候选关键词", "revise 为类型未知"),
    ("CH-05", "烛火条件", "并非所有墓园允许明火，也不是所有家庭都用真蜡烛", "分 B3a 明火/B3b LED；禁用明火时不写 ignite/extinguish；仍可摆放与点灯", "revise 为条件分支"),
    ("CH-06", "角色越权", "脸绘师/乐手可能是家人，也可能是外包；不能默认", "B1a/B1b、B2a/B2b 写明实际执行者、费用/许可未知", "revise 为分支"),
    ("CH-07", "时间/过夜", "“夜里到墓地”不等于通宵；坟地访问日期也未指定", "S2/S6 只写夜间到访和停留；A23 无根、不写通宵；日期和是否过夜留待本地核实", "keep，留未知"),
    ("CH-08", "物品与候选混算", "万寿菊、蜡烛、食物、小乐器是题面直接给出的参照词", "单列“题面参照词”，不与 inferred 产品候选混计；根表主候选均为“由根×实体×形态”推导的候选", "修正"),
    ("CH-09", "新根处理", "ignite/play/extinguish 不在当前受控词表", "标 new_root 待词表复审；不硬塞进 protect/illuminate/signal 等根", "留待词汇复审"),
    ("CH-10", "证据/本地化", "公开来源不是对这个家庭/墓园的访谈；可能有时段、规则、语言差异", "来源仅作背景；本地核实清单逐项列出；没有市场/价格/销量数据", "keep，留本地核实"),
]

WARM_STYLE = r"""
<style>
:root{
  --bg:#f8f1e8; --paper:#fffdf9; --ink:#2c1710; --muted:#6f5a50; --line:#ead9c9;
  --green:#b45309; --green-dark:#3d1226; --amber:#b45309; --blue:#7c2d12; --violet:#6d28d9;
  --shadow:0 10px 30px rgba(61,18,38,.08);
}
.hero{background:linear-gradient(135deg,#29101f 0%,#451b2e 55%,#7c2d12 100%)}
.hero .lede{color:#f3dccb}
.kicker,.chip strong{color:#fbbf24}
.chip{border-color:rgba(255,255,255,.22);color:#f6e6da}
th{background:#4a1f2d}
th.hl{background:#9a3412}
.toolbar button,.printbtn{background:#a16207}
.toolbar button:hover,.printbtn:hover{background:#854d0e}
.toolbar input:focus{border-color:#b45309;box-shadow:0 0 0 3px rgba(180,83,9,.14)}
.tag-prompt{background:#fef3c7;color:#92400e}
.tag-source{background:#eff6ff;color:#1d4ed8}
.tag-sim{background:#f5f3ff;color:#6d28d9}
.tag-inferred{background:#f3f4f6;color:#4b5563}
.tag-new{background:#fef3c7;color:#92400e}
</style>
"""


def main():
    # scene table
    scene_rows = "".join(
        f'<tr><th style="width:160px;background:#fbf2e7;color:#3d1226;border-right:1px solid var(--line)">{esc(k)}</th>'
        f'<td>{esc(v)}</td></tr>'
        for k, v in SCENE_CARD
    )
    scene_table = (
        '<div class="table-wrap"><table style="min-width:680px">'
        f'<tbody>{scene_rows}</tbody></table></div>'
    )

    # branch rows
    branch_rows = "".join(
        f'<tr><td class="id">{esc(b["id"])}</td><td>{esc(b["axis"])}</td><td>{esc(b["trigger"])}</td>'
        f'<td>{esc(b["changes"])}</td><td>{esc(b["arp"])}</td><td>{esc(b["unknown"])}</td></tr>'
        for b in BRANCHES
    )
    branch_table = table_markup(
        ["分支", "轴", "触发/条件", "改变的动作/资源", "A / R / P", "未知"],
        [branch_rows],
    )

    # subscene rows
    subscene_rows = "".join(
        f'<tr><td class="id">{esc(sid)}</td><td><b>{esc(name)}</b></td><td>{esc(ctx)}</td>'
        f'<td>{esc(beh)}</td><td>{esc(bound)}</td></tr>'
        for sid, name, ctx, beh, bound in SUBSCENES
    )
    subscene_table = table_markup(
        ["子场景", "名称", "角色/地点/环境", "行为集合", "进入/退出与未知"],
        [subscene_rows],
    )

    # action rows
    action_rows = []
    for aid, phase, branch, role, action, method, result, root, evidence in ACTIONS:
        root_html = "—" if root == "—" else f'<a href="#root-{esc(root)}">{esc(root)}</a>'
        ev_class = "tag-prompt" if evidence.startswith("prompt") else "tag-sim"
        action_rows.append(
            f'<tr id="{esc(aid)}">'
            f'<td class="id">{esc(aid)}</td>'
            f'<td><span class="phase">{esc(phase)}</span> · {esc(branch)}</td>'
            f'<td>{esc(role)}</td>'
            f'<td><b>{esc(action)}</b></td>'
            f'<td>{esc(method)}</td>'
            f'<td>{esc(result)}</td>'
            f'<td>{root_html}</td>'
            f'<td><span class="tag {ev_class}">{esc(evidence)}</span></td>'
            '</tr>'
        )
    action_table = table_markup(
        ["ID", "阶段 · 分支/条件", "角色", "动作（动词 + 对象）", "现用办法 / 约束", "可观察结果", "来源根", "证据"],
        action_rows,
    )

    # root rows
    root_rows = []
    for rid, root, zh, entity, actions, branch, path, kw, kw_type, alt, pending in ROOTS:
        action_links = ", ".join(
            f'<a href="#{esc(a)}">{esc(a)}</a>' for a in actions.replace(" ", "").split(",")
        )
        newroot = ' <span class="tag tag-new">new_root 待审</span>' if pending else ""
        root_rows.append(
            f'<tr id="root-{esc(rid)}">'
            f'<td class="id">{esc(rid)}</td>'
            f'<td><b>{esc(root)}</b>{newroot}<div class="small">{esc(zh)}</div></td>'
            f'<td>{esc(entity)}</td>'
            f'<td>inferred</td>'
            f'<td>{action_links}</td>'
            f'<td>{esc(branch)}</td>'
            f'<td>{path_badge(path)}</td>'
            f'<td class="kw">{esc(kw)}</td>'
            f'<td>{esc(alt)}</td>'
            '</tr>'
        )
    root_table = table_markup(
        ["编号", "标准根（中文）", "绑定实体", "实体来源", "来源动作", "分支/条件", "路径", "最相关选品产品词（主候选）", "备选/说明"],
        root_rows,
        headers_html=[
            ("", "编号"),
            ("", "标准根（中文）"),
            ("", "绑定实体"),
            ("", "实体来源"),
            ("", "来源动作"),
            ("", "分支/条件"),
            ("", "路径"),
            ("hl", "最相关选品产品词（主候选）"),
            ("", "备选/说明"),
        ],
    )

    # reference words
    ref_rows = "".join(
        f'<tr><td><b>{esc(word)}</b></td><td>{esc(role)}</td><td>{esc(handling)}</td></tr>'
        for word, role, handling in REFERENCE_WORDS
    )
    ref_table = table_markup(["题面参照词/行为", "题面中的作用", "本页处理与不假定"], [ref_rows])

    # discard table
    discard_rows = "".join(
        f'<tr><td>{esc(item)}</td><td>{esc(reason)}</td><td>{esc(remain)}</td></tr>'
        for item, reason, remain in DISCARDS
    )
    discard_table = table_markup(["原描述/行为", "丢弃原因", "仍保留在哪里或处理"], [discard_rows])

    # evidence sources
    source_items = "".join(
        f'<li><a href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a>'
        f'<div class="small">{esc(note)}</div></li>'
        for label, url, note in SOURCES
    )
    verify_items = "".join(f'<li>{esc(item)}</li>' for item in VERIFY_ITEMS)
    review_rows = "".join(
        f'<tr><td class="id">{esc(cid)}</td><td>{esc(area)}</td><td>{esc(risk)}</td>'
        f'<td>{esc(fix)}</td><td>{esc(verdict)}</td></tr>'
        for cid, area, risk, fix, verdict in REVIEW
    )
    review_table = table_markup(
        ["挑战", "风险类型", "反例/挑战", "回应与修正", "裁定"], [review_rows]
    )

    n_roots = len(ROOTS)
    n_actions = len(ACTIONS)
    n_phys = sum(1 for r in ROOTS if r[6] == "physical")
    n_soft = sum(1 for r in ROOTS if r[6] == "software")
    n_proc = sum(1 for r in ROOTS if r[6] == "process")
    n_pending = sum(1 for r in ROOTS if r[10])

    body = f"""
<header class="hero">
  <div class="wrap">
    <div class="kicker">action-root sourcing · scene probe · 01 · día de muertos</div>
    <h1>墨西哥亡灵节：一家人的夜间墓园之行</h1>
    <p class="lede">一个家庭在 Día de Muertos 期间夜里到墓地：清扫墓碑、摆万寿菊、点蜡烛、摆逝者爱吃的食物、彩绘脸、吹奏小乐器。以下为场景探针：不是对某个真实家庭/墓园的观察，也不是选品市场结论。</p>
    <div class="chips">
      <span class="chip"><strong>国家</strong> 墨西哥（仅地点/文化语境）</span>
      <span class="chip"><strong>类型</strong> 事/活动 × 家庭 × 墓地</span>
      <span class="chip"><strong>分支</strong> 3 条条件轴 / 6 个选项</span>
      <span class="chip"><strong>动作</strong> {n_actions} 条</span>
      <span class="chip"><strong>标准根</strong> {n_roots}</span>
      <span class="chip"><strong>主候选</strong> {n_roots}/{n_roots} 个根都有</span>
      <span class="chip"><strong>待审新根</strong> {n_pending}</span>
    </div>
  </div>
</header>

<div class="topbar">
  <div class="wrap">
    <div class="toolbar">
      <input id="filter" type="search" placeholder="搜索动作、词根、参照词或产品词…">
      <button type="button" onclick="window.print()">打印 / 存 PDF</button>
    </div>
    <nav class="navlinks" aria-label="页面目录">
      <a href="#scene">场景卡</a><a href="#branches">分支</a><a href="#subscenes">子场景</a>
      <a href="#actions">动作长表</a><a href="#roots">词根×产品词</a><a href="#references">参照词</a>
      <a href="#discards">丢弃</a><a href="#evidence">证据</a><a href="#review">自审</a>
    </nav>
  </div>
</div>

<main class="wrap">
  <div class="grid">
    <div class="stat"><div class="n">3</div><div class="l">条件轴：脸绘 / 演奏者 / 烛火（每轴 a/b）</div></div>
    <div class="stat"><div class="n">{n_actions}</div><div class="l">动作长表有效行（{len(SUBSCENES)} 个阶段）</div></div>
    <div class="stat"><div class="n">{n_roots}</div><div class="l">标准动作根；每个都有 1 个主候选产品词</div></div>
    <div class="stat"><div class="n">{n_phys} / {n_soft} / {n_proc}</div><div class="l">主候选路径：实物 / 软件 / 流程表单</div></div>
  </div>

  <div class="note">
    <p><b>本次新增：</b>词根表的最后一列为每一个动作词根补上“最相关选品产品词（主候选）”，共 <b>{n_roots}/{n_roots}</b> 个根。题面直接给出的物品/行为（万寿菊、蜡烛、食物、彩绘脸、小乐器等）在“参照词”区单列，<b>不与由动作根推导的候选词混计</b>。所有候选词都只是检索/概念词，不是已验证商品。</p>
    <p>详细夜间过程为 <span class="tag tag-sim">模拟</span>；题面只给出一句话式场景。来源为公开的节俗/社区资料，不证明这家人、这个墓园或当晚的真实做法。</p>
  </div>

  <section id="scene">
    <div class="sec-head"><span class="no">01</span><h2>场景卡</h2><span class="sub">硬事实、最小假设、未知与证据</span></div>
    {scene_table}
    <div class="note blue"><p><b>文化语境边界：</b>{esc(SCENE_NOTE)}</p></div>
  </section>

  <section id="branches">
    <div class="sec-head"><span class="no">02</span><h2>条件分支</h2><span class="sub">会改变动作/角色/资源的选择</span></div>
    <div class="note blue"><p>{esc(BRANCH_NOTE)}</p></div>
    {branch_table}
  </section>

  <section id="subscenes">
    <div class="sec-head"><span class="no">03</span><h2>子场景</h2><span class="sub">进入、主步骤、退出</span></div>
    {subscene_table}
  </section>

  <section id="actions">
    <div class="sec-head"><span class="no">04</span><h2>完整动作长表</h2><span class="sub">A03、A06、A23、A27 为无根或条件上下文</span></div>
    <div class="note blue"><p>证据列：<span class="tag tag-prompt">prompt</span> = 题面直接给出的动作；<span class="tag tag-sim">sim</span> = 为完整过程做的模拟；有些行同时标 prompt+sim。保留“到达、停留、离开”等上下文，但它们不自动变成标准动作根。</p></div>
    {action_table}
  </section>

  <section id="roots">
    <div class="sec-head"><span class="no">05</span><h2>动作词根表</h2><span class="sub">新增：每根最相关选品产品词</span></div>
    <div class="note"><p>所有根的实体都来自模拟动作，按 <b>inferred</b> 处理，不把推断实体伪装成题面原词。最后一列是本次新增的“最相关选品产品词（主候选）”；{n_phys} 个为实物方向，{n_soft} 个软件，{n_proc} 个流程表单。部分候选是工具/配件形态，属于候选假设，不是已验证供给。</p></div>
    {root_table}
  </section>

  <section id="references">
    <div class="sec-head"><span class="no">06</span><h2>参照词：题面直接给出的物品/行为</h2><span class="sub">参照词 ≠ 动作根推导候选</span></div>
    <div class="note blue"><p>题面已经给出了万寿菊、蜡烛、食物、彩绘、小乐器等物品/行为；它们是<b>参照词</b>，不能和“根 × 实体 × 形态”推导出的候选词混在一起计数。例如 R19 的主候选“陶笛”只是小乐器的一种形态候选，题面并没有指定陶笛。</p></div>
    {ref_table}
  </section>

  <section id="discards">
    <div class="sec-head"><span class="no">07</span><h2>丢弃/不默认清单</h2><span class="sub">不把未指定习俗、情绪和工具名当根</span></div>
    {discard_table}
  </section>

  <section id="evidence">
    <div class="sec-head"><span class="no">08</span><h2>证据与本地核实</h2><span class="sub">公开来源 ≠ 这家人的访谈</span></div>
    <div class="card">
      <p><b>证据状态：</b> <span class="tag tag-prompt">prompt</span> 题面：墨西哥亡灵节/一家人/夜间/到墓地/六个动作；<span class="tag tag-source">source</span> 官方与教育机构公开材料；<span class="tag tag-sim">simulated</span> 详细夜间过程；<span class="tag tag-inferred">inferred</span> 未核实的条件、物品、角色。没有 <b>observed</b>。</p>
      <ul>{source_items}</ul>
      <p><b>本地核实清单：</b></p>
      <ul>{verify_items}</ul>
      <div class="note"><p>本页没有本地语言产品词验证、没有市场/价格/供给/销量/搜索量，也没有对任何真实墓园、家庭或宗教群体做代表抽样。西班牙语词（如 Día de Muertos、cempasúchil）只来自公开来源，不能代表这家人使用的语言。</p></div>
    </div>
  </section>

  <section id="review">
    <div class="sec-head"><span class="no">09</span><h2>反证记录</h2><span class="sub">自审，不是独立第三方</span></div>
    {review_table}
    <div class="note"><p><b>未解决但已披露的边界：</b>具体州/社区/墓园、夜间进入权限、明火/音乐/摄影/食物规则、家庭语言与宗教身份、彩绘图案和产品皮肤适用性、乐器类型与是否通宵，均需本地核实。当前没有 blocking 级虚构；但本页只能作为场景与候选词探针，不能当作真实家庭观察或选品结论。</p></div>
  </section>

  <footer>
    <p>生成日期：2026-12-18 · 模式：scene_probe（模拟） · 场景 01：墨西哥亡灵节一家人夜间扫墓 · 公开来源检索于 2026-12-18；未替代本地访谈。</p>
    <p>本页自包含；没有外部脚本、图片或字体请求。搜索框只显示包含关键词的行。候选产品词均未验证。</p>
  </footer>
</main>

<script>
(function () {{
  var input = document.getElementById('filter');
  if (!input) return;
  input.addEventListener('input', function () {{
    var q = input.value.trim().toLowerCase();
    document.querySelectorAll('tbody tr').forEach(function (tr) {{
      var ok = !q || tr.textContent.toLowerCase().indexOf(q) !== -1;
      tr.style.display = ok ? '' : 'none';
    }});
  }});
}})();
</script>
"""

    html_doc = (
        '<!DOCTYPE html>\n'
        '<html lang="zh-CN">\n<head>\n<meta charset="UTF-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n'
        '<title>墨西哥亡灵节：一家人夜间到墓地 · 动作根选品场景探针</title>\n'
        + IFRAME_STYLE
        + WARM_STYLE
        + '</head>\n<body>\n'
        + body
        + '\n</body>\n</html>\n'
    )
    OUT.write_text(html_doc, encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes), {n_actions} actions, {n_roots} roots, {n_pending} pending new roots")


if __name__ == "__main__":
    main()
