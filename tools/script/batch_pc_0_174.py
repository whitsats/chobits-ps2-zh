"""
Batch 0-174: Opening, Finding Chi, Taking Her Home, Booting Up, Shinbo & Sumomo Visit, Cable Check.
Uncapped literary polish for PC / WebGAL porting.
"""

import sys
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from tools.script.update_pc_batch import apply_refinements

REFINED_ENTRIES = [
    {
        "upstream_id": 0,
        "character": "本须和秀树",
        "pc_zh": "东京啊……果然是大都市啊。我老家那边除了绿树就是牛，整天悠闲度日，可这大城市里……",
        "notes": "开篇独白，合并硬换行，口语自然化"
    },
    {
        "upstream_id": 1,
        "character": "本须和秀树",
        "pc_zh": "大城市怎么说呢，真是繁华热闹，眼前看到的什么东西都很新鲜……",
        "notes": "展现初到东京乡下考生的惊奇感"
    },
    {
        "upstream_id": 2,
        "character": None,
        "pc_zh": "到目的地大约需要四十五分钟。在池袋换乘……",
        "notes": "车内广播/自言自语行程"
    },
    {
        "upstream_id": 3,
        "character": "本须和秀树",
        "pc_zh": "是人形电脑……我还是头一次亲眼见到实物啊——",
        "notes": "秀树看到橱窗人形电脑的惊叹"
    },
    {
        "upstream_id": 4,
        "character": "本须和秀树",
        "pc_zh": "啊！",
        "notes": None
    },
    {
        "upstream_id": 5,
        "character": "本须和秀树",
        "pc_zh": "呜呃——我老家那地方太偏僻了，根本没人买得起这种电脑啊。",
        "notes": "还原自嘲感叹"
    },
    {
        "upstream_id": 6,
        "character": "本须和秀树",
        "pc_zh": "电脑真好，真好啊……好想要一台，好想有一台啊……",
        "notes": "内心极度渴望"
    },
    {
        "upstream_id": 7,
        "character": "本须和秀树",
        "pc_zh": "这种天价怎么可能买得起啊——！",
        "notes": "爆发式吐槽"
    },
    {
        "upstream_id": 8,
        "character": "本须和秀树",
        "pc_zh": "啊……",
        "notes": None
    },
    {
        "upstream_id": 9,
        "character": "本须和秀树",
        "pc_zh": "呼……呼……丢死人了！动不动就大声自言自语的坏毛病，真该好好改改了啊。",
        "notes": "尴尬喘气与自省"
    },
    {
        "upstream_id": 10,
        "character": "本须和秀树",
        "pc_zh": "毕竟这里可不是以前那种地方宽敞、只有牛群当聊天对象的乡下了。",
        "notes": "环境对比"
    },
    {
        "upstream_id": 11,
        "character": "本须和秀树",
        "pc_zh": "不过那电脑要是没有头上那对耳朵，看起来真的和人类一模一样啊。而且还超级可爱。",
        "notes": "对外形的细致观察"
    },
    {
        "upstream_id": 12,
        "character": "本须和秀树",
        "pc_zh": "但不管怎么说，价格也实在太贵了。",
        "notes": "现实考量"
    },
    {
        "upstream_id": 13,
        "character": "本须和秀树",
        "pc_zh": "家里既不给寄生活费，凡事都得靠自己精打细算的穷光蛋，怎么可能买得起这种东西……",
        "notes": "贫困浪人生的真实处境"
    },
    {
        "upstream_id": 14,
        "character": "本须和秀树",
        "pc_zh": "话说回来，难道大城市里全是有钱人吗？意思就是我这种穷人根本不配买呗？",
        "notes": "委屈与吐槽"
    },
    {
        "upstream_id": 15,
        "character": "本须和秀树",
        "pc_zh": "是这样吗？！可恶啊……",
        "notes": None
    },
    {
        "upstream_id": 16,
        "character": "本须和秀树",
        "pc_zh": "我也好想有一台电脑啊！",
        "notes": None
    },
    {
        "upstream_id": 17,
        "character": "本须和秀树",
        "pc_zh": "我也想发电子邮件啊！",
        "notes": None
    },
    {
        "upstream_id": 18,
        "character": "本须和秀树",
        "pc_zh": "我也想上网看那些不可描述的带劲网站啊！",
        "notes": "ヤバイサイト的青春期幽默"
    },
    {
        "upstream_id": 19,
        "character": "本须和秀树",
        "pc_zh": "……唉，我到底在干什么啊。还是买点吃的回家吧。",
        "notes": "冷静下来"
    },
    {
        "upstream_id": 20,
        "character": "本须和秀树",
        "pc_zh": "在老家高考落榜的我，今年四月从北海道孤身来到东京，成了一名复读生。",
        "notes": "背景交代，去除PS2换行破碎感"
    },
    {
        "upstream_id": 21,
        "character": "本须和秀树",
        "pc_zh": "我的名字叫本须和……",
        "notes": "自我介绍未尽"
    },
    {
        "upstream_id": 22,
        "character": "本须和秀树",
        "pc_zh": "不过电脑还真是厉害，连便利店的收银机都会操作呢。",
        "notes": "看到店员是电脑"
    },
    {
        "upstream_id": 23,
        "character": "本须和秀树",
        "pc_zh": "电脑真好啊。虽然特别想要……可是实在太贵了啊。",
        "notes": None
    },
    {
        "upstream_id": 24,
        "character": "本须和秀树",
        "pc_zh": "再说都这个年代了，我对电脑连半点常识都搞不懂，就算真有了，八成也不知道能拿来干啥。",
        "notes": "电脑盲的坦白"
    },
    {
        "upstream_id": 25,
        "character": "本须和秀树",
        "pc_zh": "嘛，虽然带劲的不良网站我肯定还是会看的啦。",
        "notes": "少年独白死要面子"
    },
    {
        "upstream_id": 26,
        "character": "本须和秀树",
        "pc_zh": "唉——电脑可真好啊……",
        "notes": None
    },
    {
        "upstream_id": 27,
        "character": "本须和秀树",
        "pc_zh": "既然都做成人形了，要是路上能白捡到一个超级可爱的人形电脑该有多好啊……",
        "notes": "经典旗帜发言"
    },
    {
        "upstream_id": 28,
        "character": "本须和秀树",
        "pc_zh": "怎么可能会有这种美事嘛。",
        "notes": None
    },
    {
        "upstream_id": 29,
        "character": "本须和秀树",
        "pc_zh": "嗯？",
        "notes": None
    },
    {
        "upstream_id": 30,
        "character": "本须和秀树",
        "pc_zh": "哇啊——！死、死人了！垃圾堆里躺着人啊——！！",
        "notes": "误以为是弃尸案"
    },
    {
        "upstream_id": 31,
        "character": "本须和秀树",
        "pc_zh": "出命案了？发生凶杀案了吗？！难道真是凶杀案吗——？！",
        "notes": "慌不择路"
    },
    {
        "upstream_id": 32,
        "character": "本须和秀树",
        "pc_zh": "搞什么啊？！我才刚搬来东京，这么快就卷进杀人命案里了吗——？！",
        "notes": None
    },
    {
        "upstream_id": 33,
        "character": "本须和秀树",
        "pc_zh": "爸爸！妈妈！东京实在太可怕了！儿子我……还是当成什么都没看见，赶紧溜之大吉吧……",
        "notes": "脑内向父母求救"
    },
    {
        "upstream_id": 34,
        "character": "本须和秀树",
        "pc_zh": "不行，不能逃！这种时候不是应该先确认清楚情况，再去向相关部门报案才对吗？！",
        "notes": "良心发现"
    },
    {
        "upstream_id": 35,
        "character": "本须和秀树",
        "pc_zh": "嗯，再走近一点看看吧。（按下 Ｒ１ 键）",
        "notes": "原版按键提示"
    },
    {
        "upstream_id": 36,
        "character": "本须和秀树",
        "pc_zh": "咦？那对耳朵……那分明跟在车站前电器店里见到的……",
        "notes": "认出机械耳"
    },
    {
        "upstream_id": 37,
        "character": "本须和秀树",
        "pc_zh": "呼……搞什么嘛，别吓唬人啊。我还真以为卷进什么凶杀案了呢。",
        "notes": "虚惊一场"
    },
    {
        "upstream_id": 38,
        "character": "本须和秀树",
        "pc_zh": "真是的。唉，还是赶紧回去弄点晚饭吃吧……",
        "notes": None
    },
    {
        "upstream_id": 39,
        "character": "本须和秀树",
        "pc_zh": "等等。这个……是人形电脑。而且，这里是垃圾收集站。",
        "notes": "突然停步意识到真相"
    },
    {
        "upstream_id": 40,
        "character": "本须和秀树",
        "pc_zh": "也就是说……这台电脑归我捡走也是完全合情合理的吧？",
        "notes": "心里打起小算盘"
    },
    {
        "upstream_id": 41,
        "character": "本须和秀树",
        "pc_zh": "对吧？是吧？没错吧？！",
        "notes": "寻求自我肯定"
    },
    {
        "upstream_id": 42,
        "character": "本须和秀树",
        "pc_zh": "唔？咦？好沉啊。",
        "notes": "搬起唧"
    },
    {
        "upstream_id": 43,
        "character": "本须和秀树",
        "pc_zh": "呃啊——喝——唔——呀——！",
        "notes": "用力喘息"
    },
    {
        "upstream_id": 44,
        "character": "本须和秀树",
        "pc_zh": "这、这就是人形电脑的分量吗——",
        "notes": None
    },
    {
        "upstream_id": 45,
        "character": "本须和秀树",
        "pc_zh": "使劲——嘿哟——嘿哟——",
        "notes": None
    },
    {
        "upstream_id": 46,
        "character": "本须和秀树",
        "pc_zh": "沉死我了……呃咕、唔咕！",
        "notes": None
    },
    {
        "upstream_id": 47,
        "character": "本须和秀树",
        "pc_zh": "呼……哈……呼……电、电脑原来是这么沉重的东西啊。",
        "notes": None
    },
    {
        "upstream_id": 48,
        "character": "本须和秀树",
        "pc_zh": "原来如此，大家常说的“开机启动很沉重”，指的就是物理上的重量啊……",
        "notes": "冷笑话双关还原"
    },
    {
        "upstream_id": 49,
        "character": "本须和秀树",
        "pc_zh": "呼……不过这么看着，跟普通的人类女孩子根本没有任何区别嘛。",
        "notes": "仔细端详"
    },
    {
        "upstream_id": 50,
        "character": "本须和秀树",
        "pc_zh": "唔……现在该怎么办才好呢？总之先仔细研究检查一下吧。",
        "notes": None
    },
    {
        "upstream_id": 51,
        "character": "本须和秀树",
        "pc_zh": "真漂亮啊……",
        "notes": None
    },
    {
        "upstream_id": 52,
        "character": "本须和秀树",
        "pc_zh": "不不不，再怎么说也不能……",
        "notes": "思想斗争"
    },
    {
        "upstream_id": 53,
        "character": "本须和秀树",
        "pc_zh": "放心吧，我以后一定会好好爱惜、好好使用你的。",
        "notes": "承诺"
    },
    {
        "upstream_id": 54,
        "character": "本须和秀树",
        "pc_zh": "仔细端详一下，这孩子不是超级可爱的吗？",
        "notes": None
    },
    {
        "upstream_id": 55,
        "character": "本须和秀树",
        "pc_zh": "不行不行，这太糟糕了吧……",
        "notes": None
    },
    {
        "upstream_id": 56,
        "character": "本须和秀树",
        "pc_zh": "嗯……",
        "notes": None
    },
    {
        "upstream_id": 57,
        "character": "本须和秀树",
        "pc_zh": "话说回来，这台该不会还是全新的吧？",
        "notes": None
    },
    {
        "upstream_id": 58,
        "character": "本须和秀树",
        "pc_zh": "不、不对不对……",
        "notes": None
    },
    {
        "upstream_id": 59,
        "character": "本须和秀树",
        "pc_zh": "触感……怎么软绵绵的啊……",
        "notes": "摸到皮肤"
    },
    {
        "upstream_id": 60,
        "character": "本须和秀树",
        "pc_zh": "话说，要想使用她该怎么做啊？总该有个电源开关之类的吧？",
        "notes": "找开关"
    },
    {
        "upstream_id": 61,
        "character": "本须和秀树",
        "pc_zh": "那无论如何也太……",
        "notes": None
    },
    {
        "upstream_id": 62,
        "character": "本须和秀树",
        "pc_zh": "按一下哪里的按钮，她就会启动了吗？",
        "notes": None
    },
    {
        "upstream_id": 63,
        "character": "本须和秀树",
        "pc_zh": "是因为出了新型号才被前主人扔掉的吗？这也太暴殄天物了吧。",
        "notes": "猜测丢弃原因"
    },
    {
        "upstream_id": 64,
        "character": "本须和秀树",
        "pc_zh": "可再怎么说也不至于……",
        "notes": None
    },
    {
        "upstream_id": 65,
        "character": "本须和秀树",
        "pc_zh": "完全摸不着头脑……",
        "notes": None
    },
    {
        "upstream_id": 66,
        "character": "本须和秀树",
        "pc_zh": "看这边也没用。还是先好好检查一下这台电脑本体吧。",
        "notes": None
    },
    {
        "upstream_id": 67,
        "character": "本须和秀树",
        "pc_zh": "搞不明白！能按的地方我全都按了一遍啊！",
        "notes": "焦急"
    },
    {
        "upstream_id": 68,
        "character": "本须和秀树",
        "pc_zh": "难道说……",
        "notes": "发现异常位置"
    },
    {
        "upstream_id": 69,
        "character": "本须和秀树",
        "pc_zh": "在……这种地方？",
        "notes": None
    },
    {
        "upstream_id": 70,
        "character": "本须和秀树",
        "pc_zh": "怎么可能有这种蠢事嘛！绝对不可能的吧！",
        "notes": "理智抗拒"
    },
    {
        "upstream_id": 71,
        "character": "本须和秀树",
        "pc_zh": "可是唯一还没按过的地方……也就只剩那里了……",
        "notes": None
    },
    {
        "upstream_id": 72,
        "character": "本须和秀树",
        "pc_zh": "我可绝对没有在胡思乱想什么下流的事啊！她要是不启动的话我可就白折腾了！启动，快启动啊！",
        "notes": "极具喜感的心虚呐喊"
    },
    {
        "upstream_id": 73,
        "character": "本须和秀树",
        "pc_zh": "就是这样啊……",
        "notes": None
    },
    {
        "upstream_id": 74,
        "character": "本须和秀树",
        "pc_zh": "对吧……",
        "notes": None
    },
    {
        "upstream_id": 75,
        "character": "唧",
        "pc_zh": "唧……",
        "notes": "初次开机发声"
    },
    {
        "upstream_id": 76,
        "character": "本须和秀树",
        "pc_zh": "啊……？唧……？咦？什么？",
        "notes": None
    },
    {
        "upstream_id": 77,
        "character": "唧",
        "pc_zh": "唧。",
        "notes": None
    },
    {
        "upstream_id": 78,
        "character": "本须和秀树",
        "pc_zh": "……唧？什么意思？那句话是你的名字吗？",
        "notes": None
    },
    {
        "upstream_id": 79,
        "character": "唧",
        "pc_zh": "唧！",
        "notes": None
    },
    {
        "upstream_id": 80,
        "character": "本须和秀树",
        "pc_zh": "哇啊！等、等等！",
        "notes": None
    },
    {
        "upstream_id": 81,
        "character": "本须和秀树",
        "pc_zh": "这到底怎么回事？！怎么变成这样了？",
        "notes": None
    },
    {
        "upstream_id": 82,
        "character": "本须和秀树",
        "pc_zh": "虽然电脑好不容易启动运转了，但她除了“唧”以外什么都不会说……",
        "notes": None
    },
    {
        "upstream_id": 83,
        "character": "本须和秀树",
        "pc_zh": "而且身体摸起来软乎乎的，长得又超级可爱……",
        "notes": None
    },
    {
        "upstream_id": 84,
        "character": "唧",
        "pc_zh": "唧。",
        "notes": None
    },
    {
        "upstream_id": 85,
        "character": "本须和秀树",
        "pc_zh": "这种情节我见过，漫画动画里经常有的啊！",
        "notes": None
    },
    {
        "upstream_id": 86,
        "character": "本须和秀树",
        "pc_zh": "那种偶然捡到、或者突然搬进家里的女孩子，长得超级可爱，还身怀不可思议的神秘力量无所不能……",
        "notes": "阿宅幻想"
    },
    {
        "upstream_id": 87,
        "character": "本须和秀树",
        "pc_zh": "而且还对同居的男主死心塌地、爱意满满！会帮男主做各种各样的事！做饭、打扫卫生……甚至连那方面也是！",
        "notes": "经典秀树妄想"
    },
    {
        "upstream_id": 88,
        "character": "唧",
        "pc_zh": "唧？",
        "notes": None
    },
    {
        "upstream_id": 89,
        "character": "本须和秀树",
        "pc_zh": "我果然是天选走运之子啊——！",
        "notes": None
    },
    {
        "upstream_id": 90,
        "character": "本须和秀树",
        "pc_zh": "……我说……你真的只会说“唧”吗？",
        "notes": None
    },
    {
        "upstream_id": 91,
        "character": "唧",
        "pc_zh": "唧——",
        "notes": None
    },
    {
        "upstream_id": 92,
        "character": "本须和秀树",
        "pc_zh": "难道说……到底是因为被扔在垃圾堆里的故障电脑啊……",
        "notes": None
    },
    {
        "upstream_id": 93,
        "character": "本须和秀树",
        "pc_zh": "唔……应该不至于哪里彻底摔坏了吧……",
        "notes": None
    },
    {
        "upstream_id": 94,
        "character": "本须和秀树",
        "pc_zh": "别露出那种表情嘛。难道你以为自己又要被扔掉了吗？",
        "notes": "温柔体贴"
    },
    {
        "upstream_id": 95,
        "character": "本须和秀树",
        "pc_zh": "既然好不容易把你捡回来，我肯定会好好珍惜、好好照顾你的啦。",
        "notes": "安抚唧"
    },
    {
        "upstream_id": 96,
        "character": "本须和秀树",
        "pc_zh": "好刺眼啊……果然还是好想要遮光窗帘啊……",
        "notes": "晨起阳光"
    },
    {
        "upstream_id": 97,
        "character": "本须和秀树",
        "pc_zh": "嗯——？",
        "notes": None
    },
    {
        "upstream_id": 98,
        "character": "唧",
        "pc_zh": "唧……",
        "notes": None
    },
    {
        "upstream_id": 99,
        "character": "本须和秀树",
        "pc_zh": "哇啊——！",
        "notes": "吓了一跳"
    },
    {
        "upstream_id": 100,
        "character": "本须和秀树",
        "pc_zh": "对、对了……我昨晚确实捡了台人形电脑回家来着……",
        "notes": "回过神"
    },
    {
        "upstream_id": 101,
        "character": "本须和秀树",
        "pc_zh": "嗯……总之，先弄点早饭吃吧……",
        "notes": None
    },
    {
        "upstream_id": 102,
        "character": "本须和秀树",
        "pc_zh": "嘿嘿。",
        "notes": None
    },
    {
        "upstream_id": 103,
        "character": "唧",
        "pc_zh": "唧。",
        "notes": None
    },
    {
        "upstream_id": 104,
        "character": "本须和秀树",
        "pc_zh": "好、好可爱……长得这么可爱，以后还会帮我做各种事……这难道不是人生最幸福的巅峰了吗——！",
        "notes": None
    },
    {
        "upstream_id": 105,
        "character": "本须和秀树",
        "pc_zh": "打游戏、上网购物！交友相亲网站！还有带劲的不良网站！",
        "notes": None
    },
    {
        "upstream_id": 106,
        "character": "本须和秀树",
        "pc_zh": "好！为了能用电脑做各种各样的事，今天我也要全力以赴加油啦！！",
        "notes": None
    },
    {
        "upstream_id": 107,
        "character": "本须和秀树",
        "pc_zh": "来啦——大清早的到底会是谁啊？",
        "notes": "敲门声"
    },
    {
        "upstream_id": 108,
        "character": "丝茉茉",
        "pc_zh": "嗨——！",
        "notes": "元气打招呼"
    },
    {
        "upstream_id": 109,
        "character": "本须和秀树",
        "pc_zh": "哇啊！",
        "notes": None
    },
    {
        "upstream_id": 110,
        "character": "丝茉茉",
        "pc_zh": "恭喜恭喜！热烈祝贺乔迁新居！",
        "notes": "晨操式广播口吻"
    },
    {
        "upstream_id": 111,
        "character": "本须和秀树",
        "pc_zh": "什么鬼啊！这是个啥玩意儿啊——！",
        "notes": "看到掌上电脑的反应"
    },
    {
        "upstream_id": 112,
        "character": "丝茉茉",
        "pc_zh": "呀——！主人，这个人好吓人啊——！",
        "notes": "向新保撒娇求救"
    },
    {
        "upstream_id": 113,
        "character": "新保弘",
        "pc_zh": "哎呀，吓到你了吗？不好意思不好意思！",
        "notes": "新保登场"
    },
    {
        "upstream_id": 114,
        "character": "本须和秀树",
        "pc_zh": "请、请问你是……",
        "notes": None
    },
    {
        "upstream_id": 115,
        "character": "新保弘",
        "pc_zh": "初次见面，我叫新保弘。就住在隔壁的２０４号房间。",
        "notes": None
    },
    {
        "upstream_id": 116,
        "character": "本须和秀树",
        "pc_zh": "啊！初次见面，新保先生。那个，我是……",
        "notes": None
    },
    {
        "upstream_id": 117,
        "character": "新保弘",
        "pc_zh": "叫我新保就行啦，别整敬语那套。你多大啊？",
        "notes": "熟络自然"
    },
    {
        "upstream_id": 118,
        "character": "本须和秀树",
        "pc_zh": "１８岁……",
        "notes": None
    },
    {
        "upstream_id": 119,
        "character": "新保弘",
        "pc_zh": "那咱俩同岁嘛。",
        "notes": None
    },
    {
        "upstream_id": 120,
        "character": "本须和秀树",
        "pc_zh": "１８岁……？",
        "notes": None
    },
    {
        "upstream_id": 121,
        "character": "新保弘",
        "pc_zh": "而且你下周开始也要去关预备校上课对吧？我也是啊，名副其实的高考落榜重考大军一员——！",
        "notes": "落榜组惺惺相惜"
    },
    {
        "upstream_id": 122,
        "character": "本须和秀树",
        "pc_zh": "咦——？！真的假的啊——？！",
        "notes": None
    },
    {
        "upstream_id": 123,
        "character": "新保弘",
        "pc_zh": "千真万确。以后请多关照啦！",
        "notes": None
    },
    {
        "upstream_id": 124,
        "character": "丝茉茉",
        "pc_zh": "请多关照啦！",
        "notes": "复读新保"
    },
    {
        "upstream_id": 125,
        "character": "本须和秀树",
        "pc_zh": "哦！……话说，这个小家伙到底是什么啊？",
        "notes": None
    },
    {
        "upstream_id": 126,
        "character": "新保弘",
        "pc_zh": "啊，她是我的个人电脑，名字叫“丝茉茉”。",
        "notes": "介绍丝茉茉"
    },
    {
        "upstream_id": 127,
        "character": "本须和秀树",
        "pc_zh": "好小巧啊——！",
        "notes": None
    },
    {
        "upstream_id": 128,
        "character": "新保弘",
        "pc_zh": "毕竟是移动便携型的嘛。那当然厉害啦，用丝茉茉既能打电话，还能随时收发邮件。",
        "notes": "炫耀功能"
    },
    {
        "upstream_id": 129,
        "character": "本须和秀树",
        "pc_zh": "呜哇——！那还能上网吗？",
        "notes": None
    },
    {
        "upstream_id": 130,
        "character": "新保弘",
        "pc_zh": "那还用说！当然也能看那种不可描述的带劲网站！",
        "notes": "男生之间的共鸣"
    },
    {
        "upstream_id": 131,
        "character": "本须和秀树",
        "pc_zh": "这样啊——那种带劲网站也能看啊——！",
        "notes": None
    },
    {
        "upstream_id": 132,
        "character": "新保弘",
        "pc_zh": "能看那种网站可是电脑的立足之本啊——！",
        "notes": "名言"
    },
    {
        "upstream_id": 133,
        "character": "丝茉茉",
        "pc_zh": "带——劲网站！带——劲网站！",
        "notes": "丝茉茉挥手复读"
    },
    {
        "upstream_id": 134,
        "character": "本须和秀树",
        "pc_zh": "嘿——厉害啊。",
        "notes": None
    },
    {
        "upstream_id": 135,
        "character": "新保弘",
        "pc_zh": "丝茉茉，好好打个招呼！",
        "notes": None
    },
    {
        "upstream_id": 136,
        "character": "丝茉茉",
        "pc_zh": "收到！",
        "notes": None
    },
    {
        "upstream_id": 137,
        "character": "丝茉茉",
        "pc_zh": "我是丝茉茉！请多关照啦！",
        "notes": "敬礼自我介绍"
    },
    {
        "upstream_id": 138,
        "character": "本须和秀树",
        "pc_zh": "太厉害了！太神奇了吧！",
        "notes": None
    },
    {
        "upstream_id": 139,
        "character": "丝茉茉",
        "pc_zh": "好——可——怕！",
        "notes": None
    },
    {
        "upstream_id": 140,
        "character": "新保弘",
        "pc_zh": "搞什么啊，你这反应也太夸张了吧。难道你以前从没用过便携电脑吗？……等等，嗯？",
        "notes": "新保目光转向房间内"
    },
    {
        "upstream_id": 141,
        "character": "唧",
        "pc_zh": "唧。",
        "notes": None
    },
    {
        "upstream_id": 142,
        "character": "本须和秀树",
        "pc_zh": "啊……不、那个……其实这是……",
        "notes": "慌忙掩饰"
    },
    {
        "upstream_id": 143,
        "character": "新保弘",
        "pc_zh": "哎呀——本须和同学！真有你的啊！刚搬过来才多久，居然这么有一手！",
        "notes": "新保误以为是女友"
    },
    {
        "upstream_id": 144,
        "character": "丝茉茉",
        "pc_zh": "这么有一手！真有一手！",
        "notes": "煽风点火"
    },
    {
        "upstream_id": 145,
        "character": "本须和秀树",
        "pc_zh": "都、都说了根本不是那回事啦！",
        "notes": "面红耳赤"
    },
    {
        "upstream_id": 146,
        "character": "新保弘",
        "pc_zh": "？……什么根本不是那回事？",
        "notes": None
    },
    {
        "upstream_id": 147,
        "character": "本须和秀树",
        "pc_zh": "所以你给我瞪大眼睛仔细看清楚啊！那孩子是人形电脑！",
        "notes": "澄清"
    },
    {
        "upstream_id": 148,
        "character": "新保弘",
        "pc_zh": "嗯！？……哎呀，还真是！",
        "notes": "看清耳朵"
    },
    {
        "upstream_id": 149,
        "character": "本须和秀树",
        "pc_zh": "你看，不管从哪看都是台人形电脑对吧。",
        "notes": None
    },
    {
        "upstream_id": 150,
        "character": "新保弘",
        "pc_zh": "嘿……不过话说回来，这台电脑长得也太漂亮了吧。你小子居然拥有这么厉害的宝贝啊。",
        "notes": "羡慕"
    },
    {
        "upstream_id": 151,
        "character": "本须和秀树",
        "pc_zh": "其实事情是这样的，昨天晚上……",
        "notes": "道出真相"
    },
    {
        "upstream_id": 152,
        "character": "新保弘",
        "pc_zh": "嘿——能白捡到这种顶级电脑，除了运气逆天以外简直没别的词能形容了。",
        "notes": None
    },
    {
        "upstream_id": 153,
        "character": "本须和秀树",
        "pc_zh": "是这样吗？",
        "notes": None
    },
    {
        "upstream_id": 154,
        "character": "新保弘",
        "pc_zh": "那当然，而且长得还这么楚楚动人。",
        "notes": None
    },
    {
        "upstream_id": 155,
        "character": "本须和秀树",
        "pc_zh": "嘛，虽说捡到确实很走运啦……但人形电脑到底都能用来干什么啊？",
        "notes": "求教"
    },
    {
        "upstream_id": 156,
        "character": "新保弘",
        "pc_zh": "你该不会……对电脑的事情……",
        "notes": None
    },
    {
        "upstream_id": 157,
        "character": "本须和秀树",
        "pc_zh": "嗯，真的一窍不通，完全搞不明白。",
        "notes": None
    },
    {
        "upstream_id": 158,
        "character": "新保弘",
        "pc_zh": "嘿——都这个年代了还真稀奇啊。话又说回来，你眼前最想用它来做点什么啊？",
        "notes": None
    },
    {
        "upstream_id": 159,
        "character": "本须和秀树",
        "pc_zh": "咦？！……呃，那个……就是上上网什么的，想试试各种各样的事啦……",
        "notes": "心虚掩饰"
    },
    {
        "upstream_id": 160,
        "character": "新保弘",
        "pc_zh": "那我就给你详细科普一下吧，我先进屋啦！",
        "notes": "进屋指导"
    },
    {
        "upstream_id": 161,
        "character": "新保弘",
        "pc_zh": "要想上网的话呢——",
        "notes": None
    },
    {
        "upstream_id": 162,
        "character": "新保弘",
        "pc_zh": "得把这边的接口连上——",
        "notes": None
    },
    {
        "upstream_id": 163,
        "character": "唧",
        "pc_zh": "唧——",
        "notes": None
    },
    {
        "upstream_id": 164,
        "character": "新保弘",
        "pc_zh": "嗯！？",
        "notes": None
    },
    {
        "upstream_id": 165,
        "character": "本须和秀树",
        "pc_zh": "她除了“唧”以外，什么都不会说啦。",
        "notes": None
    },
    {
        "upstream_id": 166,
        "character": "新保弘",
        "pc_zh": "唔——这样啊。",
        "notes": None
    },
    {
        "upstream_id": 167,
        "character": "本须和秀树",
        "pc_zh": "我就在想她是不是哪里摔坏了……毕竟我对电脑这玩意儿完全两眼一抹黑。",
        "notes": None
    },
    {
        "upstream_id": 168,
        "character": "新保弘",
        "pc_zh": "借用一下你那边的显示器啊。",
        "notes": "新保找屏幕"
    },
    {
        "upstream_id": 169,
        "character": "本须和秀树",
        "pc_zh": "嗯？显示器？",
        "notes": "秀树不懂术语"
    },
    {
        "upstream_id": 170,
        "character": "新保弘",
        "pc_zh": "就是显示屏幕啦。",
        "notes": None
    },
    {
        "upstream_id": 171,
        "character": "本须和秀树",
        "pc_zh": "喔喔！你是说电视机啊？！",
        "notes": "秀树恍然大悟"
    },
    {
        "upstream_id": 172,
        "character": "新保弘",
        "pc_zh": "这台电视上带有模拟 RGB 接口，应该能接得上……",
        "notes": "检查电视接口"
    },
    {
        "upstream_id": 173,
        "character": "新保弘",
        "pc_zh": "只要把电视的接口和这台电脑耳朵里的端口连起来，",
        "notes": "讲解接线"
    },
    {
        "upstream_id": 174,
        "character": "新保弘",
        "pc_zh": "电视上就能直接显示出硬件基础规格、操作系统版本以及 CPU 的运行主频之类的信息了哦。",
        "notes": "解释自检信息"
    }
]

if __name__ == "__main__":
    apply_refinements(REFINED_ENTRIES)
