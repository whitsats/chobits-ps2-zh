"""
Batch 175-260: Cable Test, No Data, Sumomo Overheats, Minoru Hint, Ms. Hibiya's Clothes, Naming Chi.
Uncapped literary polish for PC / WebGAL porting.
"""

import sys
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from tools.script.update_pc_batch import apply_refinements

REFINED_ENTRIES = [
    {
        "upstream_id": 175,
        "character": "本须和秀树",
        "pc_zh": "原来是这样啊……我还真是一点都不知道……",
        "notes": None
    },
    {
        "upstream_id": 176,
        "character": "本须和秀树",
        "pc_zh": "话说回来……新保这家伙到底在叨咕些啥专业术语啊？？？",
        "notes": "小白听天书"
    },
    {
        "upstream_id": 177,
        "character": "新保弘",
        "pc_zh": "那好，咱们连上试试看吧……",
        "notes": None
    },
    {
        "upstream_id": 178,
        "character": "本须和秀树",
        "pc_zh": "喔喔——！亮了！显示出来了！……不过上面写的‘NO DATA’是什么意思啊？",
        "notes": "屏幕自检显示NO DATA"
    },
    {
        "upstream_id": 179,
        "character": "新保弘",
        "pc_zh": "如果提示‘NO DATA’的话，就说明数据要么彻底丢失了，要么就是还没安装任何系统与软件。",
        "notes": None
    },
    {
        "upstream_id": 180,
        "character": "本须和秀树",
        "pc_zh": "原来如此……完全听不懂。",
        "notes": "冷幽默坦白"
    },
    {
        "upstream_id": 181,
        "character": "新保弘",
        "pc_zh": "搞不懂啊……",
        "notes": "新保陷入深思"
    },
    {
        "upstream_id": 182,
        "character": "本须和秀树",
        "pc_zh": "咦？",
        "notes": None
    },
    {
        "upstream_id": 183,
        "character": "新保弘",
        "pc_zh": "这到底是怎么回事啊？明明连 OS（操作系统）都空空如也，为什么她刚才自己能动得起来啊？",
        "notes": "核心技术疑点"
    },
    {
        "upstream_id": 184,
        "character": "本须和秀树",
        "pc_zh": "要是没有 OS 的话，电脑就动不了吗？",
        "notes": None
    },
    {
        "upstream_id": 185,
        "character": "新保弘",
        "pc_zh": "嗯。OS，也就是操作系统（Operating System）。",
        "notes": None
    },
    {
        "upstream_id": 186,
        "character": "新保弘",
        "pc_zh": "电脑要是没装系统软件的话，充其量就只是一具不能动的人体塑料模特罢了……",
        "notes": None
    },
    {
        "upstream_id": 187,
        "character": "本须和秀树",
        "pc_zh": "是、是这样吗……那岂不是非得花钱去买软件装上了？……那、那玩意儿很贵对吧？",
        "notes": "秀树担心钱包"
    },
    {
        "upstream_id": 188,
        "character": "新保弘",
        "pc_zh": "嗯。不过……像她这种机体，到底该装哪个版本的 OS 才合适，连我都摸不着头脑……",
        "notes": None
    },
    {
        "upstream_id": 189,
        "character": "新保弘",
        "pc_zh": "喂，我能稍微摸索检查她一下吗？",
        "notes": "新保准备动手"
    },
    {
        "upstream_id": 190,
        "character": "本须和秀树",
        "pc_zh": "摸、摸索是指……你要摸哪里啊？！",
        "notes": "秀树警惕"
    },
    {
        "upstream_id": 191,
        "character": "新保弘",
        "pc_zh": "好——嘞。",
        "notes": None
    },
    {
        "upstream_id": 192,
        "character": "本须和秀树",
        "pc_zh": "哇啊！",
        "notes": None
    },
    {
        "upstream_id": 193,
        "character": "新保弘",
        "pc_zh": "这孩子到底是哪家厂商的产品啊？要是 PCN 厂牌的话，这里应该印着机体型号才对……",
        "notes": "新保找后颈铭牌"
    },
    {
        "upstream_id": 194,
        "character": "本须和秀树",
        "pc_zh": "你、你、你要干嘛！住手啊！",
        "notes": None
    },
    {
        "upstream_id": 195,
        "character": "新保弘",
        "pc_zh": "我记得应该是在……呃……",
        "notes": None
    },
    {
        "upstream_id": 196,
        "character": "本须和秀树",
        "pc_zh": "哇啊——！！不要动手动脚啊！",
        "notes": "秀树扑过去撞开"
    },
    {
        "upstream_id": 197,
        "character": "唧",
        "pc_zh": "唧——",
        "notes": None
    },
    {
        "upstream_id": 198,
        "character": "新保弘",
        "pc_zh": "你、你突然撞我干什么啊……",
        "notes": None
    },
    {
        "upstream_id": 199,
        "character": "本须和秀树",
        "pc_zh": "这话该我问你才对吧！你在对人家女孩子做什么啊！",
        "notes": None
    },
    {
        "upstream_id": 200,
        "character": "新保弘",
        "pc_zh": "什么做什么，我只是想确认出厂型号代码啊……",
        "notes": None
    },
    {
        "upstream_id": 201,
        "character": "唧",
        "pc_zh": "唧——",
        "notes": None
    },
    {
        "upstream_id": 202,
        "character": "本须和秀树",
        "pc_zh": "哈啊……哈啊……哈啊……",
        "notes": "护犊喘粗气"
    },
    {
        "upstream_id": 203,
        "character": "新保弘",
        "pc_zh": "喂喂你至于这么激动吗？就你这副神经兮兮的德行，以后真的能玩得转人形电脑吗？",
        "notes": None
    },
    {
        "upstream_id": 204,
        "character": "本须和秀树",
        "pc_zh": "说、说什么呢！对方横竖也只是一台电脑而已！我、我怎么可能会有问题啊——！",
        "notes": "嘴硬"
    },
    {
        "upstream_id": 205,
        "character": "唧",
        "pc_zh": "唧？",
        "notes": None
    },
    {
        "upstream_id": 206,
        "character": "新保弘",
        "pc_zh": "真拿你没办法。那用丝茉茉来帮她做个内部诊断看看吧。丝茉茉！",
        "notes": None
    },
    {
        "upstream_id": 207,
        "character": "丝茉茉",
        "pc_zh": "到！",
        "notes": None
    },
    {
        "upstream_id": 208,
        "character": "新保弘",
        "pc_zh": "啊——！死机了！冒烟瘫痪了！啊啊啊！",
        "notes": "连接瞬间过载"
    },
    {
        "upstream_id": 209,
        "character": "本须和秀树",
        "pc_zh": "哎？怎么了？",
        "notes": None
    },
    {
        "upstream_id": 210,
        "character": "新保弘",
        "pc_zh": "我的随身移动电脑啊！丝茉茉彻底崩溃死机了啊！",
        "notes": None
    },
    {
        "upstream_id": 211,
        "character": "本须和秀树",
        "pc_zh": "嗯？？……这、这到底是怎么一回事啊？",
        "notes": None
    },
    {
        "upstream_id": 212,
        "character": "新保弘",
        "pc_zh": "都怪你家这台！丝茉茉直接被烧坏死机了啦——！",
        "notes": None
    },
    {
        "upstream_id": 213,
        "character": "本须和秀树",
        "pc_zh": "噫！！啊……这、这样啊……",
        "notes": "心虚害怕"
    },
    {
        "upstream_id": 214,
        "character": "新保弘",
        "pc_zh": "呜哇——！这台怪物我这水平根本搞不定啊！",
        "notes": None
    },
    {
        "upstream_id": 215,
        "character": "新保弘",
        "pc_zh": "总之，我给你介绍一个对自制组装机了如指掌的顶尖高手吧！他家就在附近，步行就能走过去。",
        "notes": "引出国分寺稔"
    },
    {
        "upstream_id": 216,
        "character": "本须和秀树",
        "pc_zh": "那个……你说的‘自制组装’到底是什么意思啊？",
        "notes": None
    },
    {
        "upstream_id": 217,
        "character": "新保弘",
        "pc_zh": "这台电脑的外观是从没见过的非市售样式，虽然感觉搭载了极其恐怖的强力 CPU，但内部构造连我也完全看不懂。",
        "notes": None
    },
    {
        "upstream_id": 218,
        "character": "新保弘",
        "pc_zh": "这种情况，只能推测是哪位技术狂人自己手工从零组装制造出来的怪物机型了……",
        "notes": None
    },
    {
        "upstream_id": 219,
        "character": "本须和秀树",
        "pc_zh": "自己动手做吗？人形电脑这种东西居然还能自己手工做出来？！",
        "notes": "小白震惊"
    },
    {
        "upstream_id": 220,
        "character": "新保弘",
        "pc_zh": "对，我介绍的那家伙在自制电脑领域简直是超级专家，交给他看的话，说不定能查出点眉目来。",
        "notes": None
    },
    {
        "upstream_id": 221,
        "character": "新保弘",
        "pc_zh": "地图我先交给你保管，等你要出门过去的时候记得拿出来看啊！",
        "notes": "给地图道具"
    },
    {
        "upstream_id": 222,
        "character": None,
        "pc_zh": "（按下相应按键切换为图标模式，从重要道具菜单中选择地图即可查看路线）",
        "notes": "现代UI道具操作指引"
    },
    {
        "upstream_id": 223,
        "character": "本须和秀树",
        "pc_zh": "今天该去新保介绍的那位自制电脑专家家里登门拜访才对。",
        "notes": "日程目标独白"
    },
    {
        "upstream_id": 224,
        "character": "本须和秀树",
        "pc_zh": "对了，今天得去新保介绍的那位精通自制电脑的人家里一趟。",
        "notes": None
    },
    {
        "upstream_id": 225,
        "character": "本须和秀树",
        "pc_zh": "我记得地图被当成重要道具收起来了，打开菜单确认一下就可以使用了。（是按那个按键来着吧？）",
        "notes": None
    },
    {
        "upstream_id": 226,
        "character": "本须和秀树",
        "pc_zh": "糟糕差点给忘了！！今天原本打算去新保介绍的那位电脑专家家里拜访的啊！",
        "notes": None
    },
    {
        "upstream_id": 227,
        "character": "本须和秀树",
        "pc_zh": "对了，今天约好要去管理员日比谷太太那里领一些旧衣服来着。",
        "notes": "借衣服剧情"
    },
    {
        "upstream_id": 228,
        "character": "本须和秀树",
        "pc_zh": "你好——日比谷太太，我是本须和。",
        "notes": None
    },
    {
        "upstream_id": 229,
        "character": "日比谷千岁",
        "pc_zh": "来啦，本须和同学，请稍微等我一下哦。",
        "notes": None
    },
    {
        "upstream_id": 230,
        "character": "日比谷千岁",
        "pc_zh": "让你久等了。这些衣服要是合身的话就好了呢。",
        "notes": "温柔体贴"
    },
    {
        "upstream_id": 231,
        "character": "本须和秀树",
        "pc_zh": "哪里哪里，实在是太感谢您了！",
        "notes": None
    },
    {
        "upstream_id": 232,
        "character": "日比谷千岁",
        "pc_zh": "没有给你们添麻烦吧？",
        "notes": None
    },
    {
        "upstream_id": 233,
        "character": "本须和秀树",
        "pc_zh": "怎么会呢！简直帮了我们天大的忙啊！对吧？",
        "notes": "问唧"
    },
    {
        "upstream_id": 234,
        "character": "唧",
        "pc_zh": "唧——",
        "notes": None
    },
    {
        "upstream_id": 235,
        "character": "日比谷千岁",
        "pc_zh": "太好了……",
        "notes": "日比谷太太欣慰"
    },
    {
        "upstream_id": 236,
        "character": "本须和秀树",
        "pc_zh": "说起来，稔君曾说过，只要我慢慢教她，她就能逐步学会各种各样的知识呢……",
        "notes": "国分寺稔的建议"
    },
    {
        "upstream_id": 237,
        "character": "本须和秀树",
        "pc_zh": "可我到底该教她些什么、又该怎么教才好呢？呜啊——完全搞不懂啊！",
        "notes": "抓狂"
    },
    {
        "upstream_id": 238,
        "character": "唧",
        "pc_zh": "唧——",
        "notes": None
    },
    {
        "upstream_id": 239,
        "character": "本须和秀树",
        "pc_zh": "对了！首先是名字！！",
        "notes": "灵光一闪"
    },
    {
        "upstream_id": 240,
        "character": "本须和秀树",
        "pc_zh": "稔君和新保他们，也都给自己的电脑起了非常好听的名字啊……",
        "notes": None
    },
    {
        "upstream_id": 241,
        "character": "唧",
        "pc_zh": "唧？",
        "notes": None
    },
    {
        "upstream_id": 242,
        "character": "本须和秀树",
        "pc_zh": "没错！首先得让她记住属于自己的名字才行！",
        "notes": None
    },
    {
        "upstream_id": 243,
        "character": "唧",
        "pc_zh": "唧。",
        "notes": None
    },
    {
        "upstream_id": 244,
        "character": "本须和秀树",
        "pc_zh": "……唧……叫‘唧’怎么样呢……",
        "notes": "思索定名"
    },
    {
        "upstream_id": 245,
        "character": "唧",
        "pc_zh": "唧？",
        "notes": None
    },
    {
        "upstream_id": 246,
        "character": "本须和秀树",
        "pc_zh": "好！决定了！你的名字就叫做‘唧’！听懂了吗？",
        "notes": "正式命名"
    },
    {
        "upstream_id": 247,
        "character": "唧",
        "pc_zh": "唧……名字……【唧】。",
        "notes": "名场面：唧首次确认自己的名字"
    },
    {
        "upstream_id": 248,
        "character": "本须和秀树",
        "pc_zh": "凭我这种笨拙的水平，可能没办法教给你很多了不起的大道理，但是啊……",
        "notes": "秀树真诚心意"
    },
    {
        "upstream_id": 249,
        "character": "本须和秀树",
        "pc_zh": "从今往后，请多关照啦，唧。",
        "notes": "温馨独白"
    },
    {
        "upstream_id": 250,
        "character": "唧",
        "pc_zh": "唧——！",
        "notes": "开心扑过来"
    },
    {
        "upstream_id": 251,
        "character": "本须和秀树",
        "pc_zh": "哇啊——！",
        "notes": None
    },
    {
        "upstream_id": 252,
        "character": "唧",
        "pc_zh": "唧！",
        "notes": None
    },
    {
        "upstream_id": 253,
        "character": "新保弘",
        "pc_zh": "本须和，你在家吗？",
        "notes": "新保敲门"
    },
    {
        "upstream_id": 254,
        "character": "本须和秀树",
        "pc_zh": "哦，新保啊。找我有啥事吗？",
        "notes": None
    },
    {
        "upstream_id": 255,
        "character": "唧",
        "pc_zh": "唧？",
        "notes": None
    },
    {
        "upstream_id": 256,
        "character": "唧",
        "pc_zh": "唧？",
        "notes": None
    },
    {
        "upstream_id": 257,
        "character": "本须和秀树",
        "pc_zh": "嗯？……怎么了？",
        "notes": None
    },
    {
        "upstream_id": 258,
        "character": "新保弘",
        "pc_zh": "喂喂，这可不行啊本须和！好歹也得教她怎么跟客人好好打个招呼吧？",
        "notes": "礼貌教学"
    },
    {
        "upstream_id": 259,
        "character": "新保弘",
        "pc_zh": "当该对小唧说些什么的时候，也就是你在思考该教她什么的时候，",
        "notes": "互动教学说明"
    },
    {
        "upstream_id": 260,
        "character": "新保弘",
        "pc_zh": "试着用相应的按键，来选择想教给小唧的话吧！",
        "notes": "教学选项说明"
    }
]

if __name__ == "__main__":
    apply_refinements(REFINED_ENTRIES)
