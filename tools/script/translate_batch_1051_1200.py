"""Translate batch 1051 to 1200 (150 lines): Mock exam prep, dictionary search, picture book in bookstore, Shinbo lending dictionary."""

import json
from pathlib import Path

TRANSLATIONS = {
    # 1051 [Hideki] caps=[11, 5]
    1051: ("所谓开心呢……\n我想想啊。", None),

    # 1052 [Hideki] caps=[11]
    1052: ("就是会露出这种笑容。", None),

    # 1053 [Chi] caps=[7]
    1053: ("【开心】！", None),

    # 1054 [Hideki] caps=[6, 8]
    1054: ("没错，唧\n就是「开心」。", None),

    # 1055 [None] caps=[14]
    1055: ("为了唧我也会努力加油的。", None),

    # 1056 [Chi] caps=[3]
    1056: ("唧！", None),

    # 1057 [Hideki] caps=[8]
    1057: ("关于兼职打工的事", None),

    # 1058 [None] caps=[12, 13, 9]
    1058: ("机缘巧合之下，\n我决定在「乐意轩居酒屋」\n正式开始打工了。", None),

    # 1059 [Hideki] caps=[16, 10]
    1059: ("店长的女儿叫「裕美」，\n是个很可爱的女孩…", None),

    # 1060 [Hideki] caps=[10, 10, 7]
    1060: ("下周开始要加油啦！\n去尽情享受梦寐以求的\n电脑生活吧！", None),

    # 1061 [Ms. Shimizu] caps=[11]
    1061: ("好，今天就讲到这里。", None),

    # 1062 [None] caps=[12, 12]
    1062: ("顺便说下，这周日就是\n大家期待已久的模拟考了。", None),

    # 1063 [None] caps=[16, 6]
    1063: ("从今往后每月的最后一个周日\n都要模拟考！", None),

    # 1064 [None] caps=[13, 11]
    1064: ("这次是第一回模拟考试，\n大家准备都就绪了吗？", None),

    # 1065 [None] caps=[16, 16, 5]
    1065: ("这次考试会明确给出合格率，\n根据成绩甚至需要更改目标。\n也有可能。", None),

    # 1066 [None] caps=[16, 10]
    1066: ("对大家也是很重要的考试，\n请务必全力以赴。", None),

    # 1067 [Ms. Shimizu] caps=[7, 11, 16]
    1067: ("啊，对了。\n模拟考考得差的同学，\n下节课我可是会重点提问的哦～", None),

    # 1068 [Hidden/Unknown] caps=[10, 10]
    1068: ("诶——老师这种事，\n谁会觉得困扰嘛——", None),

    # 1069 [Ms. Shimizu] caps=[11]
    1069: ("很期待吧，回头见。", None),

    # 1070 [Hideki] caps=[6, 11]
    1070: ("…这样啊…\n终于要模拟考试了啊…", None),

    # 1071 [Hideki] caps=[4, 14, 12]
    1071: ("好嘞，\n明天向店里请了假，\n只要踏实学上一整天的话…", None),

    # 1072 [Yumi] caps=[3]
    1072: ("前辈！", None),

    # 1073 [Hideki] caps=[6]
    1073: ("是裕美啊。", None),

    # 1074 [Yumi] caps=[12]
    1074: ("你的自言自语我都听见啦！", None),

    # 1075 [Hideki] caps=[4, 14]
    1075: ("呜呃。\n这毛病真得好好改改了啊——", None),

    # 1076 [Yumi] caps=[14, 5]
    1076: ("刚才听前辈说要专心集中，\n要做什么？", None),

    # 1077 [Hideki] caps=[5]
    1077: ("是学习啦。", None),

    # 1078 [Yumi] caps=[3]
    1078: ("学习？", None),

    # 1079 [Hideki] caps=[10, 13, 14]
    1079: ("我马上要考试了。\n所以明天兼职请了假，\n打算一整天闭门苦读。", None),

    # 1080 [Yumi] caps=[9, 8, 10]
    1080: ("连打工都请假……\n模拟考试真的有\n那么难应付吗～？", None),

    # 1081 [Hideki] caps=[12, 10]
    1081: ("因为那是能认清自己\n水平的重要考试嘛……", None),

    # 1082 [Hideki] caps=[13, 16]
    1082: ("但是预备校的课程太难，\n我平时根本完全跟不上进度啊。", None),

    # 1083 [Hideki] caps=[14, 13]
    1083: ("偏偏每次打完工回到家，\n就倒头呼呼大睡了……", None),

    # 1084 [Hideki] caps=[12, 15]
    1084: ("所以起码这次模拟考，\n我一定要集中精力好好复习。", None),

    # 1085 [Yumi] caps=[6]
    1085: ("这样啊……", None),

    # 1086 [Yumi] caps=[14]
    1086: ("前辈，请一定要加油哦。", None),

    # 1087 [Hideki] caps=[8, 14]
    1087: ("啊…裕美…\n谢谢，搞得我怪不好意思的…", None),

    # 1088 [Mr. Omura] caps=[8]
    1088: ("好嘞，开张营业！", None),

    # 1089 [Yumi] caps=[6]
    1089: ("乐意效劳！", None),

    # 1090 [Hideki] caps=[6]
    1090: ("乐意效劳！", None),

    # 1091 [Hideki] caps=[5]
    1091: ("我回来了！", None),

    # 1092 [Chi] caps=[3]
    1092: ("唧……", None),

    # 1093 [Chi] caps=[6]
    1093: ("，欢迎回来！", None),

    # 1094 [Hideki] caps=[8]
    1094: ("我回来了，唧。", None),

    # 1095 [Chi] caps=[8]
    1095: ("唧——唧——", None),

    # 1096 [Hideki] caps=[15, 8]
    1096: ("啊、糟了…预备校的教材\n不小心掉地上了。", None),

    # 1097 [Hideki] caps=[12, 13]
    1097: ("啊，这个对学习功课来说\n可是超级重要的东西哦。", None),

    # 1098 [Chi] caps=[7]
    1098: ("学……习？", None),

    # 1099 [Hideki] caps=[7, 11, 12]
    1099: ("所谓学习啊……\n就是去拼命吸收未知的、\n全新的知识的过程。", None),

    # 1100 [Hideki] caps=[4, 13]
    1100: ("…虽然，\n嘴上说说好像很简单似的…", None),

    # 1101 [Hideki] caps=[13]
    1101: ("但这可是极其重要的大事哦！", None),

    # 1102 [Chi] caps=[7]
    1102: ("学……习……", None),

    # 1103 [Hideki] caps=[3, 14, 7]
    1103: ("对！\n我必须好好埋头苦学一番\n才行啊。", None),

    # 1104 [Hideki] caps=[9, 9, 10]
    1104: ("考前兼职都请假了，\n拿出干劲好好学吧！\n全力以赴！", None),

    # 1105 [Hideki] caps=[7, 10, 9]
    1105: ("所以唧也要\n帮我加加油哦！\n嗯，加油干吧！", None),

    # 1106 [Chi] caps=[3]
    1106: ("唧……", None),

    # 1107 [Hideki] caps=[10]
    1107: ("好——开始学啦——！", None),

    # 1108 [None] caps=[5]
    1108: ("呃……", None),

    # 1109 [Hideki] caps=[8]
    1109: ("嗯……嗯……", None),

    # 1110 [None] caps=[8, 5]
    1110: ("呜咕咕咕咕咕…\n呜咕～…", None),

    # 1111 [Hideki] caps=[4, 8]
    1111: ("…不！\n我可不会认输！", None),

    # 1112 [Hideki] caps=[4, 5]
    1112: ("嗯……\n嗯——…", None),

    # 1113 [Hideki] caps=[9, 6]
    1113: ("嗯————……\n不行啦～", None),

    # 1114 [Chi] caps=[4]
    1114: ("唧～", None),

    # 1115 [Hideki] caps=[9, 8]
    1115: ("不行不行……！\n必须要加把劲…", None),

    # 1116 [Hideki] caps=[8]
    1116: ("…完全不懂啊！！", None),

    # 1117 [Chi] caps=[6]
    1117: ("唧——！！", None),

    # 1118 [Hideki] caps=[11, 15]
    1118: ("好！虽说还谈不上完美，\n但这一科先到此为止吧。", None),

    # 1119 [None] caps=[7]
    1119: ("接着是英语…！", None),

    # 1120 [Hideki] caps=[15]
    1120: ("呜呃……我最、最不擅长这个了…", None),

    # 1121 [None] caps=[16, 14]
    1121: ("而且教材居然这么厚一本……\n但这次最大难关其实是它……", None),

    # 1122 [Hideki] caps=[15, 10, 4]
    1122: ("晚饭前如果能解决一半的话，\n今天之内搞完全部…\n好嘞！", None),

    # 1123 [Hideki] caps=[16, 11, 6]
    1123: ("那个～「ｒｅｓｐｅｃｔ」…\n「ｒｅｓｐｅｃｔ」到底\n是什么意思…", None),

    # 1124 [Hideki] caps=[7]
    1124: ("啊～词典词典。", None),

    # 1125 [Hideki] caps=[5]
    1125: ("嗯…没有。", None),

    # 1126 [Hideki] caps=[15, 8, 11]
    1126: ("说来搬过来之后我就没\n见过词典了…\n记得在壁橱纸箱里…", None),

    # 1127 [Hideki] caps=[10]
    1127: ("嗯？咦？难道说…！", None),

    # 1128 [Hideki] caps=[10, 8]
    1128: ("没有！没有没有！\n果然没有！！", None),

    # 1129 [Hideki] caps=[3, 14, 3]
    1129: ("词典…\n我把它忘在老家了啊……\n完了…", None),

    # 1130 [Hideki] caps=[3, 4]
    1130: ("咕…\n啊啊！", None),

    # 1131 [Hideki] caps=[5, 12]
    1131: ("为什么之前\n一直没发现啊——！！", None),

    # 1132 [Chi] caps=[6]
    1132: ("唧～～～", None),

    # 1133 [Hideki] caps=[14, 9, 14]
    1133: ("这样怎么可能学得好英语啊！\n根本不可能学得会！\n啊啊我到底在搞什么鬼啊！", None),

    # 1134 [Chi] caps=[7]
    1134: ("唧～～～！！", None),

    # 1135 [Hideki] caps=[8, 10, 7]
    1135: ("呜……没办法了。\n唧，去书店买词典去。\n出发！", None),

    # 1136 [Hideki] caps=[14, 11]
    1136: ("模拟考前一天在干嘛啊。\n我真是无可救药的笨蛋…", None),

    # 1137 [Chi] caps=[3]
    1137: ("唧。", None),

    # 1138 [Hideki] caps=[8, 11]
    1138: ("哦，到了哦。\n这里就是书店啦，唧。", None),

    # 1139 [Chi] caps=[3]
    1139: ("唧。", None),

    # 1140 [Hideki] caps=[11]
    1140: ("词典放在哪边呢？", None),

    # 1141 [None] caps=[11, 13, 4]
    1141: ("找到了，就是这本。\n词典果然很昂贵呢～\n呼——", None),

    # 1142 [None] caps=[12, 8]
    1142: ("对了，唧还是第一次\n来书店吧。", None),

    # 1143 [Chi] caps=[3]
    1143: ("唧。", None),

    # 1144 [Hideki] caps=[11, 14]
    1144: ("这里叫做书店，\n是专门贩卖各种书籍的地方。", None),

    # 1145 [Chi] caps=[4]
    1145: ("书……？", None),

    # 1146 [Hideki] caps=[12, 15]
    1146: ("所谓书这种东西呢——\n是由写着各种内容的纸张构成，", None),

    # 1147 [None] caps=[13, 12]
    1147: ("里面有有趣的故事和知识，\n记载了许许多多内容哦。", None),

    # 1148 [Chi] caps=[6, 8]
    1148: ("书店……\n有好多书……", None),

    # 1149 [Hideki] caps=[2, 3]
    1149: ("嗯？\n唧？", None),

    # 1150 [Hideki] caps=[6]
    1150: ("想要吗？", None),

    # 1151 [Hideki] caps=[4, 13]
    1151: ("嗯？\n三千四百三十！好贵！", None),

    # 1152 [Hideki] caps=[14, 10, 11]
    1152: ("绘本居然要这么贵啊～！\n不、不过要是买了它，\n我的英语词典可就……", None),

    # 1153 [Hideki] caps=[4]
    1153: ("模拟考…", None),

    # 1154 [Hideki] caps=[11, 4]
    1154: ("这本绘本该买吗？\n呜呜～", None),

    # 1155 [Hideki] caps=[4, 7]
    1155: ("呼～\n当礼物啦！", None),

    # 1156 [Hideki] caps=[4, 7]
    1156: ("呼～\n当礼物啦！", None),

    # 1157 [Hideki] caps=[12, 13, 5]
    1157: ("不行！虽然很对不起唧，\n但这次模拟考绝不能搞砸！\n绝对不行！", None),

    # 1158 [None] caps=[16]
    1158: ("唧抱歉！等下次再买给你吧。", None),

    # 1159 [Hideki] caps=[3]
    1159: ("唧～", None),

    # 1160 [Hideki] caps=[3, 13]
    1160: ("呜…\n我连买词典的钱都没了…", None),

    # 1161 [Hideki] caps=[11, 7, 11]
    1161: ("本打算买给你的，\n仔细一算发现，\n钱包里的钱不够啦～", None),

    # 1162 [Hideki] caps=[16]
    1162: ("唧抱歉！等下次再买给你吧。", None),

    # 1163 [Chi] caps=[3]
    1163: ("唧～", None),

    # 1164 [Chi] caps=[6]
    1164: ("礼物？", None),

    # 1165 [Hideki] caps=[11]
    1165: ("我买下来送给唧哦。", None),

    # 1166 [Hideki] caps=[15, 10, 14]
    1166: ("比起由我来教你各种事情，\n书里面记载了超级多的\n有益有趣的新知识呢……", None),

    # 1167 [Chi] caps=[1]
    1167: ("！", None),

    # 1168 [Hideki] caps=[15]
    1168: ("这种时候要说「谢谢」哦。", None),

    # 1169 [Chi] caps=[8]
    1169: ("【谢谢】。", None),

    # 1170 [Hideki] caps=[2]
    1170: ("嗯？", None),

    # 1171 [Store Clerk] caps=[6, 14, 8]
    1171: ("这位客人～\n秀恩爱请等买单之后再秀，\n拜托啦～", None),

    # 1172 [Hideki] caps=[6, 12]
    1172: ("啊不是不是。\n啊哈哈…真难为情啊～", None),

    # 1173 [Hideki] caps=[8, 11]
    1173: ("说来唧你啊，\n这是第一次读书看字呢…", None),

    # 1174 [Chi] caps=[3]
    1174: ("唧？", None),

    # 1175 [Hideki] caps=[7, 12]
    1175: ("听好咯，唧…\n所谓绘本这种东西呢…", None),

    # 1176 [None] caps=[17, 11, 16]
    1176: ("你看，这里面绘制了插画对吧？\n然后这边写着文字。\n两者结合在一起就构成了故事哦。", None),

    # 1177 [None] caps=[12]
    1177: ("啊说起来，那些文字…", None),

    # 1178 [Chi] caps=[8]
    1178: ("「在那座城市里」", None),

    # 1179 [Hideki] caps=[12, 8]
    1179: ("唧能认得文字吗…\n唧可真聪明啊…", None),

    # 1180 [Chi] caps=[4]
    1180: ("唧～", None),

    # 1181 [Hideki] caps=[10]
    1181: ("那，读读看吧。", None),

    # 1182 [Chi] caps=[3]
    1182: ("唧——", None),

    # 1183 [None] caps=[8, 12]
    1183: ("「在那座城镇里，\n　一个人都没有呢…」", None),

    # 1184 [Shinbo] caps=[15]
    1184: ("喂——本须和！复习得怎样啦？", None),

    # 1185 [Hideki] caps=[3]
    1185: ("新保。", None),

    # 1186 [Shinbo] caps=[16]
    1186: ("哦？搞什么啊，又在秀恩爱啦？", None),

    # 1187 [Hideki] caps=[12]
    1187: ("才、才不是那样啦。", None),

    # 1188 [Shinbo] caps=[11, 12, 6]
    1188: ("切，真是从容不迫啊。\n亏得我还特地跑来鼓励你\n一番呢。", None),

    # 1189 [None] caps=[4]
    1189: ("丝茉茉。", None),

    # 1190 [Sumomo] caps=[3]
    1190: ("在！", None),

    # 1191 [Sumomo] caps=[14, 15, 14]
    1191: ("加油加油本须和！\n加把劲呀本须和！\n好好加油复习备战考试～！", None),

    # 1192 [Hideki] caps=[9, 12]
    1192: ("啊————！！\n对哦！我得赶快复习！！", None),

    # 1193 [Hideki] caps=[11]
    1193: ("可是我手头没有词典…", None),

    # 1194 [Shinbo] caps=[8]
    1194: ("词典怎么啦？", None),

    # 1195 [Hideki] caps=[11, 9, 13]
    1195: ("我的词典落在老家了。\n导致英语复习完全\n没办法推进下去啊……", None),

    # 1196 [Shinbo] caps=[14]
    1196: ("不嫌弃的话，我把我的借你？", None),

    # 1197 [Hideki] caps=[6, 14]
    1197: ("欸？真的吗！\n可你自己的复习怎么办啊？", None),

    # 1198 [Shinbo] caps=[15, 12, 13]
    1198: ("我平时预习和复习可从没落下过。\n所以到了这种关头，\n才不会手忙脚乱，本须和君。", None),

    # 1199 [Hideki] caps=[15]
    1199: ("可恶，故意在我面前显摆从容。", None),

    # 1200 [Shinbo] caps=[2]
    1200: ("嗯？", None),
}


def validate_and_merge():
    inv_path = Path("local/script/translation-inventory.jsonl")
    trans_path = Path("data/translation.jsonl")

    with inv_path.open(encoding="utf-8") as f:
        inventory = [json.loads(line) for line in f]

    errors = []
    new_records = []

    for idx, (zh_hans, ps2_short) in sorted(TRANSLATIONS.items()):
        rec = inventory[idx]
        text_id = rec["id"]
        ja = rec["ja"]

        old_lines = ja.split("\n")
        chinese = ps2_short or zh_hans
        new_lines = chinese.split("\n")

        if len(old_lines) != len(new_lines):
            errors.append(f"#{idx} line count mismatch: expected {len(old_lines)}, got {len(new_lines)}")
            continue

        for line_no, (old_line, new_line) in enumerate(zip(old_lines, new_lines), 1):
            cap = len(old_line.encode("shift_jis")) // 2
            if len(new_line) > cap:
                errors.append(f"#{idx} line {line_no} overflow: cap={cap}, len={len(new_line)} ({new_line})")

        new_records.append({
            "id": text_id,
            "source_sha256": rec["source_sha256"],
            "translation_status": "draft_review_pending",
            "zh_hans": zh_hans,
            "ps2_short": ps2_short
        })

    if errors:
        print(f"Validation FAILED with {len(errors)} errors:")
        for err in errors:
            print(f"  {err}")
        raise SystemExit(1)

    print(f"All {len(new_records)} records passed budget validation 100%!")

    existing = []
    existing_ids = set()
    if trans_path.exists():
        with trans_path.open(encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    item = json.loads(line)
                    existing.append(item)
                    existing_ids.add(item["id"])

    appended = 0
    for r in new_records:
        if r["id"] not in existing_ids:
            existing.append(r)
            existing_ids.add(r["id"])
            appended += 1

    with trans_path.open("w", encoding="utf-8") as f:
        for item in existing:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"Appended {appended} new records to {trans_path} (Total now: {len(existing)})")


if __name__ == "__main__":
    validate_and_merge()
