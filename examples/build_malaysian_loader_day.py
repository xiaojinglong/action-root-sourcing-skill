# -*- coding: utf-8 -*-
"""Build the Malaysian loader one-day scene-probe HTML page."""
from pathlib import Path
import html

OUT = Path(__file__).with_name("malaysian-loader-day.html")


def esc(value):
    return html.escape(str(value), quote=True)


def badge(text, cls):
    return f'<span class="tag {cls}">{esc(text)}</span>'


PATH_LABELS = {
    "physical": ("实物", "tag-physical"),
    "software": ("软件", "tag-software"),
    "process": ("流程/表单", "tag-process"),
    "service": ("服务", "tag-service"),
    "unknown": ("未知", "tag-unknown"),
}


def path_badge(path):
    label, cls = PATH_LABELS.get(path, ("未知", "tag-unknown"))
    return badge(label, cls) + f' <span class="path">{esc(path)}</span>'


def table_markup(headers, rows, headers_html=None):
    if headers_html is None:
        headers_html = [("", esc(h)) for h in headers]
    thead = "".join(f'<th class="{cls}">{title}</th>' for cls, title in headers_html)
    return (
        '<div class="table-wrap"><table>'
        f'<thead><tr>{thead}</tr></thead>'
        f'<tbody>{"".join(rows)}</tbody>'
        '</table></div>'
    )


SCENE_CARD = [
    ("scene_type", "人/角色 × 场所/系统 × 物（货物）"),
    ("title", "一个在马来西亚货物装卸现场工作的装卸工，从上工到下工的一天"),
    ("country/context", "马来西亚；具体城市/州/港口/仓库未指定；语言、族群、宗教、国籍、雇佣身份未知，不作推断"),
    ("actors", "装卸工（主体）；班组长/主管；叉车或吊机司机；卡车司机；理货/仓库文员；维修/安全人员（按分支）"),
    ("object/event", "纸箱、托盘、袋装货、集装箱等货物；工单/货单、封条、标签、交接记录"),
    ("place/time", "港口集装箱码头、仓库月台或袋装货棚；白班假设；实际班次与休息制度未知"),
    ("goal/trigger", "按工单安全完成装/卸、核对、固定和交接；由车辆/箱/货到达触发"),
    ("hard_facts", "题面信息：马来西亚、装卸工、一天"),
    ("assumptions", "有工单、货物和基本工具；存在班组长或同事；可能是常规工作日；高温/下雨作为条件，不当作必然天气"),
    ("unknowns", "具体港/仓、货物类型/重量、雇佣形式、工时/休息/祈祷安排、语言、工资、机械与授权、PPE、人工搬运限制、当地法规"),
    ("evidence", "题面（prompt）＋ PKA/DOSH 来源线索（source）＋ 工作日细节（simulated）＋ 条件与实体（inferred）；不是观察"),
]

SCENE_NOTE = (
    "马来西亚内部在港口、仓库、州属、语言、族群、宗教和雇佣身份等方面存在差异。"
    "这里只把“马来西亚”当作地点条件，不把“马来西亚人”当作一种行为模式。"
    "高温、下雨、语言不清、具体法律或薪资条件均未核实，仅列入待核实项。"
)

BRANCHES = [
    {
        "id": "B1",
        "name": "港口集装箱/码头",
        "trigger": "被分配到集装箱装箱/拆箱、码头或船上绑扎任务",
        "changes": "增加绑扎/解绑、安装扭锁、向吊机发信号、码头/船上作业；核对封条与箱号",
        "arp": "A：装卸工/码头工、绑扎工、吊机司机、主管；R：码头/船上、绑扎杆、扭锁、PPE；P：固定箱/货，保障船舶作业",
        "unknown": "具体港口、岗位授权、绑扎培训、雇主、作业区规则",
    },
    {
        "id": "B2",
        "name": "仓库/卡车月台",
        "trigger": "卡车或托盘货到达；需要入库、出库、装车或分拣",
        "changes": "增加叉车/托盘车移动、扫码/贴标、按目的地分拣、暂存、缠绕膜、卡车装卸；不需要船上绑扎",
        "arp": "A：仓库装卸工、叉车司机、卡车司机、理货/文员；R：月台、托盘、液压托盘车/叉车、扫码器、货单；P：准确收货/发货",
        "unknown": "仓库位置、自动化程度、信息系统的实际使用、叉车授权",
    },
    {
        "id": "B3",
        "name": "袋装/散货棚",
        "trigger": "袋装或散货需要人工搬运、堆垛；可能是麻袋/纸袋，货物种类未定",
        "changes": "增加人工搬运袋货、堆垛、防尘、雨天篷布覆盖、绳绑固定；重量和粉尘危害待核实",
        "arp": "A：装卸工/班组、卡车司机、理货员；R：袋装货、吊钩/吊带、篷布、口罩、货棚；P：搬运、堆垛、防止雨淋和散落",
        "unknown": "货物类型/重量、粉尘、人工搬运限制、健康安全要求",
    },
]

BRANCH_NOTE = (
    "B1/B2/B3 是互斥的主要工作场景；+雨、+热、语言/指令不清是条件叠加，不是独立国籍或人格分支。"
    "跨分支合计只能当作候选并集。"
)

SUBSCENES = [
    ("S1", "到岗与班前", "门岗、更衣区、班前会、作业区", "打卡、换穿 PPE、安全交底、核对工单、检查工具、询问不清指令", "从入场到进入作业区准备开工；班次与班前会形式未知"),
    ("S2", "接收与核对", "车辆/集装箱/货堆旁", "核对封条、拆封条、开门、查货、清点、暂存、分拣", "从货/车到达开始，到收货或暂存完成；是否需要拍照未指定"),
    ("S3", "装卸搬运", "月台、堆场、仓库或货物旁", "卸货、装货、人工搬运、托盘车/叉车移动、码放、缠膜、贴标", "从装卸指令开始，到货物装载/卸载/转运完成；授权机械操作条件未知"),
    ("S4", "固定、防护与复核", "装卸现场、集装箱旁、露天货棚", "发信号、安装扭锁、绑扎/解绑、盖篷布、固定篷布、清理湿滑地面", "从装/卸完成到固定和防护完成；只在相应分支触发"),
    ("S5", "等待/休息", "安全区、休息区或门岗旁", "等车辆/吊机/雨停、休息、补水", "条件性；纯等待和补水不进入根表；实际休息安排未知"),
    ("S6", "异常处理", "发现破损、短少、受潮、泄漏或需要隔离时", "通知主管、隔离异常货物/区域、设置警示", "异常触发；结束条件为恢复安全或移交；是否上报主管/客户未知"),
    ("S7", "收尾与交接", "工具房、月台、班次交接点", "清点工具和剩余货物、交接给下一班/主管、离场签退", "从收工到责任交接完成；实际交接单/签字方式未知"),
]

# id, phase, branch/condition, role, action, method/constraint, observable result, root
ACTIONS = [
    ("A01", "S1", "全", "装卸工", "入场打卡、离场签退", "门岗登记或考勤系统；同一天两次", "出勤记录可核对", "R01"),
    ("A02", "S1", "全", "装卸工", "换穿安全鞋、反光背心，按现场要求戴安全帽和手套", "场地 PPE 规则未知", "穿戴符合现场要求", "R02"),
    ("A03", "S1", "全", "装卸工", "参加班前安全交底", "口头或现场语言", "知道当班风险点", "—"),
    ("A04", "S1", "全", "装卸工", "核对工单、车牌/箱号、货单", "纸面、手机/系统知识未知", "任务对象与单证一致", "R03"),
    ("A05", "S1", "全", "装卸工", "检查吊具、绑扎杆/带、液压车/叉车", "工属具状态与授权未知", "缺陷在开工前发现", "R04"),
    ("A06", "S1", "全·指令/语言不清", "装卸工", "询问主管或同事确认装货顺序或标签", "语言未知；需确认而非猜测", "指令得到确认", "R05"),
    ("A07", "S2", "B1/B2", "装卸工", "核对封条号", "对照单证；封条号不清时先问", "封条号一致", "R06"),
    ("A08", "S2", "B1/B2", "装卸工", "拆除封条", "剪断/拉断；按现场程序", "封条已移除", "R07"),
    ("A09", "S2", "B1/B2", "装卸工", "打开车厢门/集装箱门", "先确认门内安全", "门打开且周围安全", "R08"),
    ("A10", "S2", "全", "装卸工", "检查货物破损、受潮、泄漏", "目视/手感/温度；判定标准未知", "异常被发现或被记录", "R09"),
    ("A11", "S2", "全", "装卸工", "清点件数和托盘数", "按货单/实际计数", "数量一致或差异被记录", "R10"),
    ("A12", "S2", "全·异常", "装卸工", "记录破损、短少、受潮等异常", "纸面/系统未知", "异常有记录", "R11"),
    ("A13", "S2", "B2/B3", "装卸工", "按目的地/批次分拣货物", "标签、库位或路线未知", "货物分组正确", "R12"),
    ("A14", "S2", "全", "装卸工", "把货物暂存到指定区", "地面/托盘/暂存区", "不阻塞通道并便于复核", "R13"),
    ("A15", "S3", "全", "装卸工", "从车/柜内卸下纸箱、托盘或袋货", "人工、托盘车或叉车；具体方法按分支", "货物离开车/柜", "R14"),
    ("A16", "S3", "全", "装卸工", "把纸箱、托盘或袋货装上卡车", "按目的地/载荷顺序", "卡车上货完成", "R15"),
    ("A17", "S3", "B2/B3", "装卸工", "人工搬运袋装货到垛位", "重量/距离未知；可能需团队配合", "袋货到达垛位", "R16"),
    ("A18", "S3", "B2", "装卸工或叉车司机（须授权）", "用液压托盘车或叉车移动托盘货", "通道、视线、载重、行人分隔", "托盘货到达指定位置", "R17"),
    ("A19", "S3", "B2/B3", "装卸工", "码放纸箱、袋货或托盘", "稳定性、限高未知；非堆高设备操作", "堆垛稳定", "R18"),
    ("A20", "S3", "B2", "装卸工", "用缠绕膜包裹托盘", "膜、托盘、张紧度未知", "托盘货固定为整体", "R19"),
    ("A21", "S3", "B2/B3", "装卸工", "给货物贴标签", "标签内容来自货单", "标签可读、位置一致", "R20"),
    ("A22", "S3", "B1/B2", "装卸工（须信号培训）", "示意叉车或吊机司机升降、移车", "手势/对讲机；信号规程未知", "司机正确移动", "R21"),
    ("A23", "S4", "B1", "装卸工或绑扎工（须授权）", "安装并锁紧集装箱扭锁", "位置、锁止到位", "集装箱被锁止", "R22"),
    ("A24", "S4", "B1", "装卸工或绑扎工（须授权）", "用绑扎杆/绑扎带固定集装箱", "绑扎点、张紧、工具状态", "集装箱绑扎完成", "R22"),
    ("A25", "S4", "B1", "装卸工或绑扎工（须授权）", "拆除绑扎杆/绑扎带", "解绑顺序；防止突然松脱", "绑扎件被安全移除", "R23"),
    ("A26", "S4", "B3·雨", "装卸工", "用篷布覆盖袋装货", "篷布尺寸、覆盖范围", "货物不被雨淋", "R24"),
    ("A27", "S4", "B3·雨", "装卸工", "用绳索固定篷布", "绑扎点、防风", "篷布不飘起", "R25"),
    ("A28", "S4", "全·雨/撒落", "装卸工", "清理或擦干月台积水、撒落物", "拖把、扫帚、吸水材料", "地面可安全通行", "R26"),
    ("A29", "S5", "全·等待/热/雨", "装卸工", "等车辆/吊机或雨停；休息、补水", "休息区未知；补水是生理行为", "能恢复安全作业", "—"),
    ("A30", "S6", "全·异常", "装卸工", "发现异常后通知主管或班长", "对讲机/口头；报告范围未知", "主管知道异常", "R27"),
    ("A31", "S6", "全·异常", "装卸工", "将异常货物或泄漏区隔离并设置警示", "隔离带/警示锥/围挡未知", "他人不会靠近", "R28"),
    ("A32", "S7", "全", "装卸工", "交班前清点工具和剩余货物", "工具清单/货单", "工具和货物不遗留", "R29"),
    ("A33", "S7", "全", "装卸工", "向下一班或主管交接工具、货物和未完成事项", "交接单/口头；签字方式未知", "责任交接清楚", "R30"),
]

# id, canonical, zh, entity, actions, branch, path, primary keyword, type, alternate/notes
ROOTS = [
    ("R01", "record", "记录、登记", "出勤记录", "A01", "全", "physical", "考勤打卡机", "实物", "备选：考勤系统/门禁考勤机"),
    ("R02", "wear", "穿戴、穿", "PPE（安全鞋、背心、帽、手套）", "A02", "全", "physical", "防滑安全鞋", "实物", "备选：反光背心、安全帽、劳保手套"),
    ("R03", "check", "核对、检查", "工作指令", "A04", "全", "software", "电子工单核对系统", "软件", "备选：工单核对板"),
    ("R04", "check", "核对、检查", "吊装工属具", "A05", "全", "process", "吊具点检表", "流程/表单", "备选：吊具点检APP"),
    ("R05", "inquire", "询问、问清", "装货指令", "A06", "全·语言/指令不清", "process", "多语言作业指令卡", "流程/表单", "new_root 待审；备选：便携翻译机"),
    ("R06", "check", "核对、检查", "封条", "A07", "B1/B2", "process", "封条检查记录表", "流程/表单", "备选：封条号核对清单"),
    ("R07", "remove", "移除、拆下", "封条", "A08", "B1/B2", "physical", "集装箱封条剪", "实物", "工具形态"),
    ("R08", "open", "打开、开启", "车厢门/集装箱门", "A09", "B1/B2", "physical", "集装箱门锁杆", "实物", "配件形态"),
    ("R09", "check", "核对、检查", "货物", "A10", "全", "process", "货损验货记录表", "流程/表单", "备选：拍照记录APP"),
    ("R10", "count", "清点、计数", "货物", "A11", "全", "physical", "手持计数器", "实物", "备选：盘点APP"),
    ("R11", "record", "记录、登记", "货物异常", "A12", "全·异常", "process", "异常记录表", "流程/表单", "备选：语音记录笔"),
    ("R12", "sort", "分拣、分类", "货物", "A13", "B2/B3", "physical", "分拣笼", "实物", "备选：分拣架/标签"),
    ("R13", "place", "放置、放下", "货物", "A14", "全", "physical", "仓储货架", "实物", "备选：地台板/防潮垫板"),
    ("R14", "unload", "卸下、卸载", "货物", "A15", "全", "physical", "集装箱登车桥", "实物", "备选：卸货平台"),
    ("R15", "load", "装载、装上", "货物", "A16", "全", "physical", "货车装车踏板", "实物", "备选：装车登车桥"),
    ("R16", "carry", "搬运、携带", "货物", "A17", "B2/B3", "physical", "搬运护腰带", "实物", "备选：省力搬运带"),
    ("R17", "transport", "运输、转运", "货物", "A18", "B2", "physical", "手动液压托盘车", "实物", "备选：仓储叉车"),
    ("R18", "stack", "码放、堆叠", "货物", "A19", "B2/B3", "physical", "码垛托盘", "实物", "备选：堆垛架"),
    ("R19", "wrap", "包裹、缠膜", "托盘货", "A20", "B2", "physical", "缠绕膜", "实物", ""),
    ("R20", "label", "贴标、标注", "货物", "A21", "B2/B3", "physical", "货件标签", "实物", ""),
    ("R21", "signal", "示意、发信号", "吊装指令", "A22", "B1/B2", "physical", "吊装指挥信号旗", "实物", "备选：对讲机"),
    ("R22", "secure", "固定、锁紧、绑扎", "集装箱", "A23,A24", "B1", "physical", "集装箱扭锁", "实物", "备选：绑扎杆/绑扎带"),
    ("R23", "remove", "移除、解绑", "绑扎件", "A25", "B1", "physical", "绑扎件拆卸工具", "实物", "备选：扭锁解锁杆"),
    ("R24", "protect", "防护、覆盖", "货物", "A26", "B3·雨", "physical", "防雨篷布", "实物", ""),
    ("R25", "secure", "固定、绑紧", "篷布", "A27", "B3·雨", "physical", "篷布绑绳", "实物", ""),
    ("R26", "clean", "清洁、擦干", "月台/地面", "A28", "全·雨/撒落", "physical", "吸水拖把", "实物", ""),
    ("R27", "notify", "通知、告知", "主管/班长", "A30", "全·异常", "physical", "现场对讲机", "实物", ""),
    ("R28", "isolate", "隔离、分隔", "异常区域/货物", "A31", "全·异常", "physical", "隔离警示锥", "实物", "备选：隔离带"),
    ("R29", "count", "清点、计数", "工具/剩余货物", "A32", "全", "physical", "工具点检盘", "实物", "备选：工具清点柜"),
    ("R30", "handover", "交接、移交", "工具/货物/未完成事项", "A33", "全", "process", "交接检查表", "流程/表单", "备选：交接APP"),
]

# pid, candidate, root, entity, form/use, action, branch, path
PRODUCT_DETAILS = [
    ("P01", "防滑安全鞋", "R02", "PPE", "安全鞋", "A02", "全", "physical"),
    ("P02", "反光背心", "R02", "PPE", "高可视背心", "A02", "全", "physical"),
    ("P03", "安全帽", "R02", "PPE", "头部防护", "A02", "全", "physical"),
    ("P04", "劳保手套", "R02", "PPE", "手部防护", "A02", "全", "physical"),
    ("P05", "集装箱封条剪", "R07", "封条", "剪断/拆除工具", "A08", "B1/B2", "physical"),
    ("P06", "集装箱扭锁", "R22", "集装箱", "锁止件", "A23", "B1", "physical"),
    ("P07", "集装箱绑扎杆", "R22", "集装箱", "绑扎工具", "A24", "B1", "physical"),
    ("P08", "集装箱绑扎带", "R22", "集装箱", "绑扎/张紧", "A24", "B1", "physical"),
    ("P09", "防雨篷布", "R24", "货物", "覆盖防雨", "A26", "B3·雨", "physical"),
    ("P10", "篷布绑绳", "R25", "篷布", "绑紧固定", "A27", "B3·雨", "physical"),
    ("P11", "手动液压托盘车", "R17", "货物", "短距托盘搬运", "A18", "B2", "physical"),
    ("P12", "仓储叉车", "R17", "货物", "托盘货移动；须持证/授权", "A18", "B2", "physical"),
    ("P13", "码垛托盘", "R18", "货物", "承载与堆码", "A19", "B2/B3", "physical"),
    ("P14", "缠绕膜", "R19", "托盘货", "裹紧托盘", "A20", "B2", "physical"),
    ("P15", "货件标签", "R20", "货物", "标识/核对", "A21", "B2/B3", "physical"),
    ("P16", "吸水拖把", "R26", "月台/地面", "清理水渍/撒落", "A28", "全·雨/撒落", "physical"),
    ("P17", "隔离警示锥", "R28", "异常区域/货物", "隔离与警示", "A31", "全·异常", "physical"),
]

DISCARDS = [
    ("听班前安全交底、听指令", "接收信息/被动收听，不是主动操作根", "A03 与 S1 上下文"),
    ("等车、等吊机、等雨停、休息、喝水", "单纯等待/生理状态，不是标准根", "A29、S5 上下文"),
    ("担心、疲劳、紧张、感到热", "情绪/生理感受，无对应主动操作", "不进入根表；仅作语境"),
    ("走到月台、走到库位", "移动的微动作；不单列为根；若有独立搬运/运输则归并", "可留作场景路径"),
    ("“马来西亚人如何如何”", "国别/族群/宗教不能解释个人", "只保留地点；不做国民性结论"),
    ("具体港口、仓库、语言、工资、工时、法规", "题面未给且未核实", "待本地核实清单"),
    ("买私人防护用品、比价、找货", "购买/选品层，不在本场景动作根层", "后续市场验证"),
    ("把托盘车、叉车、绑扎杆、扭锁当根", "工具/部件不能替代动作；只作形态", "根表与关键词表的形态列"),
    ("未发生的事故、拍照、报警、受伤细节", "没有题面或来源支持", "只列异常流程的通常候选，不写成已发生"),
]

SOURCES = [
    (
        "Port Klang Authority — foreign-worker support letter (search snippet)",
        "https://www.pka.gov.my/index.php/en/download/category/163-foreign-worker?download=708:permohonan-surat-sokongan-bagi-pengambilan-pekerja-asing",
        "检索摘要列出港口服务 PACKING/UNPACKING 与 LASHING/UNLASHING；直接打开返回 403。该表格针对外劳申请，不能代表所有马来西亚装卸工。",
    ),
    (
        "Port Klang Authority — port ancillary service definition (BM/BI)",
        "https://pkapp.pka.gov.my/ancillaryv2/doc/Definisi%20Perkhidmatan%20Sampingan%20Pelabuhan%20BM%20vs%20BI%20kemaskini%2017042025.pdf",
        "检索摘要描述在码头/船上用 lashing bar、twist lock 等固定集装箱；这是港口服务定义，不是所有岗位的工作描述。",
    ),
    (
        "DOSH — Ergonomik / Manual Handling guidelines",
        "https://dosh.gov.my/en/perundangan/garis-panduan/ergonomik/?format=html",
        "页面列出 Guidelines for Manual Handling at Workplace 2018；抓取被截断，未读全文。不能据此给出具体法律结论。",
    ),
]

VERIFY_ITEMS = [
    "具体工作地点：哪个州、港口/仓库/工厂/月台？B1、B2、B3 中哪一种？",
    "实际岗位边界：装卸工是否也做绑扎/解绑、扭锁、叉车、吊机信号？需要什么培训/授权？",
    "语言/术语：现场指令、标签、告示用哪些语言；本地岗位词、货物词是什么？本报告没有使用未核实本地词。",
    "雇佣与劳动条件：本地/外籍、合同工/临时工、工时、加班、休息日、工资、保险/许可；需看合同与当地机构。",
    "安全与人工搬运：DOSH 指南如何适用于现场、单件重量/次数、团队搬运、PPE、叉车/登高/吊装授权、天热/降雨停工规则。",
    "天气与场地：当地近期/季节天气、月台排水、雨棚/篷布、湿滑地面处理。",
    "班次与餐饮/祈祷等个人安排：是否影响作业顺序，由个人与雇主安排，不能默认。",
    "任何损伤、泄漏、受潮、短少等，都需要实际工单/现场记录；本场景未假定发生。",
]

REVIEW = [
    ("CH-01", "国别刻板化", "把“马来西亚”写成某种族群/宗教/语言性格", "只保留地点；语言、族群、宗教、雇佣身份均未知；删掉任何国民性解释", "keep，留本地核实"),
    ("CH-02", "角色越权", "并非所有装卸工都做船上绑扎、叉车、吊机信号", "B1/B2/B3 分开；A18/A22/A23/A24/A25 标“须授权/培训”；不把它们当每个工人的必做动作", "revise 为条件动作"),
    ("CH-03", "原始文本不足", "详细 PPE、篷布、休息、异常处理不在用户原句", "全部标 simulated/inferred；产品词只作候选；本地核实清单列在前面", "不以“已观察”通过"),
    ("CH-04", "工具当根", "托盘车、叉车、绑扎杆、扭锁是工具/部件", "只保留动作根；托盘车/叉车作为形态词；扭锁并入 R22 secure×集装箱；工具名不另立根", "修正"),
    ("CH-05", "气候/语言假设", "不能假定一定热、下雨，或一定用某种语言", "+雨/+热是条件；语言不清只触发 A06；没有本地词", "keep，待核实"),
    ("CH-06", "关键词越界", "关键词可能被当已验证商品/本地搜索词", "全部标“候选”；无价格、供给、销量、搜索量；无本地语言词", "保留为概念词"),
    ("CH-07", "纯感知/等待混入", "听交底、等待、休息、喝水不能算根", "A03、A29 无根，列入丢弃；不推“买椅子/防晒”等无关产品", "过滤通过"),
]

IFRAME_STYLE = r"""
<style>
:root{
  --bg:#f6f4ee; --paper:#fff; --ink:#17201b; --muted:#5b665f; --line:#e2e5df;
  --green:#0b6b57; --green-dark:#0b2d25; --amber:#b45309; --blue:#1d4ed8; --violet:#6d28d9;
  --shadow:0 10px 30px rgba(16,40,32,.06);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);line-height:1.68;
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;}
a{color:var(--blue);text-decoration:none}
a:hover{text-decoration:underline}
.hero{background:linear-gradient(135deg,#0b2d25 0%,#0b4a3f 65%,#145f51 100%);color:#ecfdf5;padding:34px 0 28px}
.wrap{width:min(1240px,calc(100% - 36px));margin:0 auto}
.kicker{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#5eead4;font-weight:700;margin-bottom:12px}
h1{font-size:clamp(28px,4vw,44px);line-height:1.15;letter-spacing:-.03em;margin:0 0 12px}
.lede{font-size:15px;color:#c7e6df;max-width:850px;margin:0 0 20px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.chip{display:inline-flex;align-items:center;gap:6px;border:1px solid rgba(255,255,255,.18);
  background:rgba(255,255,255,.06);color:#dcfce7;border-radius:999px;padding:5px 11px;font-size:12px}
.chip strong{color:#5eead4}
.topbar{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.95);backdrop-filter:blur(8px);
  border-bottom:1px solid var(--line);box-shadow:0 3px 12px rgba(0,0,0,.03)}
.topbar .wrap{display:flex;align-items:center;gap:12px;padding:10px 0;flex-wrap:wrap}
.toolbar{display:flex;align-items:center;gap:8px;flex:1 1 300px}
.toolbar input{flex:1 1 220px;max-width:420px;border:1px solid #cbd5d1;border-radius:9px;padding:8px 11px;
  font:inherit;font-size:12.5px;background:#fff;color:var(--ink);outline:none}
.toolbar input:focus{border-color:var(--green);box-shadow:0 0 0 3px rgba(11,107,87,.12)}
.toolbar button,.printbtn{border:0;border-radius:9px;padding:8px 13px;font:inherit;font-size:12px;
  font-weight:700;cursor:pointer;background:var(--green);color:#fff}
.toolbar button:hover,.printbtn:hover{background:#095c4b}
.navlinks{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12px;color:var(--muted)}
.navlinks a{color:var(--muted);font-weight:600}
.navlinks a:hover{color:var(--green)}
main.wrap{padding-bottom:60px}
section{scroll-margin-top:86px;margin-top:34px}
.sec-head{display:flex;align-items:baseline;gap:10px;padding-bottom:9px;border-bottom:2px solid var(--ink);margin:0 0 14px}
.sec-head .no{font-size:11px;letter-spacing:.08em;color:var(--green);font-weight:800;border:1px solid var(--green);
  border-radius:4px;padding:1px 6px}
.sec-head h2{font-size:20px;margin:0;letter-spacing:-.02em}
.sec-head .sub{font-size:12px;color:var(--muted);margin-left:auto}
.card{background:var(--paper);border:1px solid var(--line);border-radius:12px;padding:18px 20px;box-shadow:var(--shadow)}
.note{background:#fffaf0;border:1px solid #f3dfb4;border-left:4px solid var(--amber);border-radius:9px;
  padding:12px 15px;font-size:13px;margin:14px 0}
.note.blue{background:#eff6ff;border-color:#bfdbfe;border-left-color:var(--blue)}
.note.green{background:#ecfdf3;border-color:#bbf7d0;border-left-color:var(--green)}
.note p{margin:0 0 6px}.note p:last-child{margin:0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:16px 0}
.stat{background:var(--paper);border:1px solid var(--line);border-radius:11px;padding:14px 15px;box-shadow:var(--shadow)}
.stat .n{font-size:24px;font-weight:800;color:var(--green-dark);line-height:1.1}
.stat .l{font-size:11.5px;color:var(--muted);margin-top:5px}
.table-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:#fff;margin:12px 0;box-shadow:var(--shadow)}
table{border-collapse:collapse;width:100%;font-size:12.3px;min-width:760px}
th{background:#123c33;color:#fff;text-align:left;padding:9px 10px;font-size:11px;font-weight:700;
  white-space:nowrap;border-right:1px solid rgba(255,255,255,.1)}
th:last-child{border-right:0}
th.hl{background:#8a3f08}
td{padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top;color:#34413a}
tr:nth-child(even) td{background:#fcfcfb}
tbody tr:hover td{background:#f0fbf7}
td b{color:var(--ink)}
.id{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-weight:700;color:var(--green-dark);white-space:nowrap}
.phase{font-weight:700;color:var(--green);white-space:nowrap}
.small{font-size:11.2px;color:var(--muted)}
.tag{display:inline-block;border-radius:999px;padding:2px 8px;font-size:10.5px;font-weight:700;line-height:1.5;white-space:nowrap}
.tag-physical{background:#fff7ed;color:#9a3412}
.tag-software{background:#eff6ff;color:#1d4ed8}
.tag-process{background:#f5f3ff;color:#6d28d9}
.tag-service{background:#ecfdf5;color:#047857}
.tag-unknown{background:#f3f4f6;color:#4b5563}
.tag-new{background:#fef3c7;color:#92400e}
.path{font-family:ui-monospace,SFMono-Regular,Consolas,monospace;font-size:10px;color:#8a9690}
.kw{font-size:13.5px;font-weight:800;color:#7c2d12}
.rootnote{font-size:11px;color:var(--muted)}
.details{border:1px solid var(--line);border-radius:10px;background:#fff;padding:12px 15px;margin:12px 0;box-shadow:var(--shadow)}
.details summary{cursor:pointer;font-size:13px;font-weight:800;color:var(--green-dark)}
.details .inside{padding-top:8px}
footer{border-top:1px solid var(--line);margin-top:36px;padding:20px 0 0;color:var(--muted);font-size:11.5px}
.hidden{display:none !important}
@media (max-width:700px){
  .sec-head{align-items:flex-start;flex-wrap:wrap}
  .sec-head .sub{margin-left:0;width:100%}
  .topbar .wrap{align-items:flex-start}
}
@media print{
  body{background:#fff}
  .topbar,.toolbar,.printbtn,.navlinks{display:none !important}
  .hero{padding:16px 0;color:#000;background:#fff;border-bottom:2px solid #000}
  .hero h1,.hero .lede,.hero .kicker{color:#000}
  .chip{border-color:#bbb;color:#000;background:#fff}
  .wrap{width:auto;margin:0 12mm}
  .card,.stat,.table-wrap,.details{box-shadow:none;break-inside:avoid}
  .table-wrap{overflow:visible}
  table{min-width:0;font-size:9pt}
  th{background:#eee !important;color:#000 !important}
  a{color:#000;text-decoration:none}
}
</style>
"""


def main():
    # Build action rows.
    action_rows = []
    for aid, phase, branch, role, action, method, result, root in ACTIONS:
        root_html = "—" if root == "—" else f'<a href="#root-{esc(root)}">{esc(root)}</a>'
        action_rows.append(
            f'<tr id="{esc(aid)}">'
            f'<td class="id">{esc(aid)}</td>'
            f'<td><span class="phase">{esc(phase)}</span> · {esc(branch)}</td>'
            f'<td>{esc(role)}</td>'
            f'<td><b>{esc(action)}</b></td>'
            f'<td>{esc(method)}</td>'
            f'<td>{esc(result)}</td>'
            f'<td>{root_html}</td>'
            f'<td><span class="tag tag-service">模拟</span></td>'
            '</tr>'
        )
    action_table = table_markup(
        ["ID", "阶段 · 分支/条件", "角色", "动作（动词 + 对象）", "现用办法 / 约束", "可观察结果", "来源根", "证据"],
        action_rows,
    )

    # Build root rows.
    root_rows = []
    for rid, canonical, zh, entity, actions, branch, path, kw, kw_type, alt in ROOTS:
        action_links = ", ".join(
            f'<a href="#{esc(a)}">{esc(a)}</a>' for a in actions.replace(" ", "").split(",")
        )
        newroot = ' <span class="tag tag-new">new_root 待审</span>' if rid == "R05" else ""
        root_rows.append(
            f'<tr id="root-{esc(rid)}">'
            f'<td class="id">{esc(rid)}</td>'
            f'<td><b>{esc(canonical)}</b>{newroot}<div class="small">{esc(zh)}</div></td>'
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
        ["编号", "标准根（中文）", "绑定实体", "实体来源", "来源动作", "分支/条件", "路径", "最相关选品产品词（主候选）", "备选/备注"],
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
            ("", "备选/备注"),
        ],
    )

    # Build product detail rows.
    product_rows = []
    for pid, candidate, root, entity, form, action, branch, path in PRODUCT_DETAILS:
        product_rows.append(
            f'<tr>'
            f'<td class="id">{esc(pid)}</td>'
            f'<td><b>{esc(candidate)}</b></td>'
            f'<td><a href="#root-{esc(root)}">{esc(root)}</a></td>'
            f'<td>{esc(entity)}</td>'
            f'<td>{esc(form)}</td>'
            f'<td><a href="#{esc(action)}">{esc(action)}</a></td>'
            f'<td>{esc(branch)}</td>'
            f'<td>{path_badge(path)}</td>'
            '</tr>'
        )
    product_details_table = table_markup(
        ["编号", "候选产品词", "词根", "实体", "形态/用途", "来源动作", "分支/条件", "路径"],
        product_rows,
    )

    # Scene card table.
    scene_rows = "".join(
        f'<tr><th style="width:170px;background:#f2f5f1;color:var(--green-dark);border-right:1px solid var(--line)">{esc(k)}</th>'
        f'<td>{esc(v)}</td></tr>'
        for k, v in SCENE_CARD
    )
    scene_table = (
        '<div class="table-wrap"><table style="min-width:680px">'
        f'<tbody>{scene_rows}</tbody></table></div>'
    )

    # Branch table.
    branch_rows = "".join(
        f'<tr><td class="id">{esc(b["id"])}</td><td><b>{esc(b["name"])}</b></td>'
        f'<td>{esc(b["trigger"])}</td><td>{esc(b["changes"])}</td>'
        f'<td>{esc(b["arp"])}</td><td>{esc(b["unknown"])}</td></tr>'
        for b in BRANCHES
    )
    branch_table = table_markup(
        ["分支", "名称", "触发/条件", "改变的动作/目标/资源", "A / R / P", "未知"],
        [branch_rows],
    )

    # Subscene table.
    subscene_rows = "".join(
        f'<tr><td class="id">{esc(sid)}</td><td><b>{esc(name)}</b></td>'
        f'<td>{esc(context)}</td><td>{esc(behaviors)}</td><td>{esc(boundary)}</td></tr>'
        for sid, name, context, behaviors, boundary in SUBSCENES
    )
    subscene_table = table_markup(
        ["子场景", "名称", "角色/地点/环境", "行为集合", "进入/退出与未知"],
        [subscene_rows],
    )

    discard_rows = "".join(
        f'<tr><td>{esc(item)}</td><td>{esc(reason)}</td><td>{esc(remain)}</td></tr>'
        for item, reason, remain in DISCARDS
    )
    discard_table = table_markup(["原描述/行为", "丢弃原因", "仍保留在哪里"], [discard_rows])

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
        ["挑战", "风险类型", "反例/挑战", "回应与修复", "裁定"], [review_rows]
    )

    n_roots = len(ROOTS)
    n_actions = len(ACTIONS)
    n_phys = sum(1 for r in ROOTS if r[6] == "physical")
    n_soft = sum(1 for r in ROOTS if r[6] == "software")
    n_proc = sum(1 for r in ROOTS if r[6] == "process")

    body = f"""
<header class="hero">
  <div class="wrap">
    <div class="kicker">action-root sourcing · scene probe</div>
    <h1>一个马来西亚装卸工的一天</h1>
    <p class="lede">这是一个角色/工作日模拟场景探针：先拆场景、分支和完整动作表，再绑定动作词根，并为每个词根补一个最相关的选品产品词（主候选）。不是对真实工人的观察，也不是市场验证。</p>
    <div class="chips">
      <span class="chip"><strong>国家</strong> 马来西亚（地点条件，未做国民性推断）</span>
      <span class="chip"><strong>分支</strong> {len(BRANCHES)} 个</span>
      <span class="chip"><strong>动作</strong> {n_actions} 条</span>
      <span class="chip"><strong>标准根</strong> {n_roots}</span>
      <span class="chip"><strong>主候选</strong> {n_roots}/{n_roots} 个根都有</span>
      <span class="chip"><strong>类型</strong> {n_phys} 实物 / {n_soft} 软件 / {n_proc} 流程表单</span>
    </div>
  </div>
</header>

<div class="topbar">
  <div class="wrap">
    <div class="toolbar">
      <input id="filter" type="search" placeholder="搜索动作、词根或产品词…">
      <button type="button" onclick="window.print()">打印 / 存 PDF</button>
    </div>
    <nav class="navlinks" aria-label="页面目录">
      <a href="#scene">场景卡</a><a href="#branches">分支</a><a href="#subscenes">子场景</a>
      <a href="#actions">动作长表</a><a href="#roots">词根×产品词</a><a href="#products">物理候选</a>
      <a href="#discards">丢弃</a><a href="#evidence">证据</a><a href="#review">自审</a>
    </nav>
  </div>
</div>

<main class="wrap">
  <div class="grid">
    <div class="stat"><div class="n">{len(BRANCHES)}</div><div class="l">互斥工作分支：港口 / 仓库 / 袋装散货</div></div>
    <div class="stat"><div class="n">{n_actions}</div><div class="l">动作长表有效行（{len(SUBSCENES)} 个子场景）</div></div>
    <div class="stat"><div class="n">{n_roots}</div><div class="l">标准动作根（每个都有 1 个主候选产品词）</div></div>
    <div class="stat"><div class="n">{n_phys} / {n_soft} / {n_proc}</div><div class="l">主候选类型：实物 / 软件 / 流程表单</div></div>
  </div>

  <div class="note">
    <p><b>本次新增：</b>词根表最后一列已为 <b>每一个</b> 动作词根补上“最相关选品产品词（主候选）”，共 <b>30/30</b> 个根。物理候选仍属于候选概念词，不是已验证商品；检查/记录/交接类根优先给表单、软件或流程候选，不强行造实物商品。</p>
    <p>所有详细工作日动作均为 <span class="tag tag-service">模拟</span>；用户题面只有“马来西亚”“装卸工”“一天”。来源只提供岗位/港口服务线索，不证明某一位真实工人的实际工作。</p>
  </div>

  <section id="scene">
    <div class="sec-head"><span class="no">01</span><h2>场景卡</h2><span class="sub">地点、角色、硬事实与未知</span></div>
    {scene_table}
    <div class="note blue"><p><b>国家语境边界：</b>{esc(SCENE_NOTE)}</p></div>
  </section>

  <section id="branches">
    <div class="sec-head"><span class="no">02</span><h2>分支表</h2><span class="sub">只保留会改变动作/目标/资源的分支</span></div>
    <div class="note blue"><p>{esc(BRANCH_NOTE)}</p></div>
    {branch_table}
  </section>

  <section id="subscenes">
    <div class="sec-head"><span class="no">03</span><h2>子场景</h2><span class="sub">进入、主步骤、退出</span></div>
    {subscene_table}
  </section>

  <section id="actions">
    <div class="sec-head"><span class="no">04</span><h2>完整动作长表</h2><span class="sub">全部行为均为模拟；A03/A29 为无根上下文</span></div>
    <div class="note blue"><p>“全”=B1/B2/B3 共用；B1/B2/B3 为互斥工作分支。动作表保留感知/等待/姿态等上下文，但在词根层过滤。工具名（托盘车、叉车、绑扎杆、扭锁、篷布等）只作为形态或线索。</p></div>
    {action_table}
  </section>

  <section id="roots">
    <div class="sec-head"><span class="no">05</span><h2>动作词根表</h2><span class="sub">新增：每个根的最相关选品产品词</span></div>
    <div class="note"><p>每个词根都绑定实体、来源动作、分支和路径；最后一列为本次新增的 <b>“最相关选品产品词（主候选）”</b>。路径按主候选类型标注。共 {n_roots} 根、{n_roots}/{n_roots} 个主候选。备选只表示同根的其他形态方向，不是已验证商品。</p></div>
    {root_table}
  </section>

  <section id="products">
    <div class="sec-head"><span class="no">06</span><h2>物理产品候选扩展</h2><span class="sub">多形态/分支视图</span></div>
    <p class="small">以下为物理候选的扩展视图；主候选见上一个词根表。它们都来自模拟动作或来源线索，不能再当作供应商报价、库存或本地搜索词。</p>
    {product_details_table}
  </section>

  <section id="discards">
    <div class="sec-head"><span class="no">07</span><h2>丢弃清单</h2><span class="sub">不把感知、等待和工具名当根</span></div>
    {discard_table}
  </section>

  <section id="evidence">
    <div class="sec-head"><span class="no">08</span><h2>证据与本地核实</h2><span class="sub">来源线索 ≠ 已核实当地事实</span></div>
    <div class="card">
      <p><b>证据状态：</b> <span class="tag tag-service">prompt</span> 用户题面：马来西亚/装卸工/一天；<span class="tag tag-software">source</span> PKA/DOSH 来源线索；<span class="tag tag-service">simulated</span> 详细动作；<span class="tag tag-process">inferred</span> 条件与实体。没有 <b>observed</b>。</p>
      <ul>{source_items}</ul>
      <p><b>待本地核实：</b></p>
      <ul>{verify_items}</ul>
      <div class="note"><p>不提供马来西亚法律、劳动权利、工资、安全合规或本地语言的确定结论；没有市场、价格、供给、销量、搜索量或选品评分。</p></div>
    </div>
  </section>

  <section id="review">
    <div class="sec-head"><span class="no">09</span><h2>反证记录</h2><span class="sub">自审，不是独立第三方</span></div>
    {review_table}
    <div class="note"><p><b>未解决但已披露的边界：</b>具体现场、岗位授权、语言/术语、雇佣与劳动条件、天气和法规均需本地核实。这是一个模拟场景探针，不是对真实马来西亚装卸工的观察，也不是招聘、法律、医疗或市场结论。</p></div>
  </section>

  <footer>
    <p>生成日期：2026-12-18 · 模式：scene_probe（模拟） · 词根 × 候选选品词 · 页面内数据源为用户题面、公开来源线索和模拟；候选产品词均未验证。</p>
    <p>本页自包含；没有外部脚本、图片或字体请求。搜索框只显示包含关键词的行。</p>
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
        '<title>一个马来西亚装卸工的一天 · 动作根选品场景探针</title>\n'
        + IFRAME_STYLE
        + '</head>\n<body>\n'
        + body
        + '\n</body>\n</html>\n'
    )
    OUT.write_text(html_doc, encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes), {n_actions} actions, {n_roots} roots")


if __name__ == "__main__":
    main()
