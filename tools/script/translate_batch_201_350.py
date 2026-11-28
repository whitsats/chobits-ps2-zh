"""Translate batch 201 to 350 (150 lines): Shinbo, Hibiya-san, Chi naming, school start."""

import json
from pathlib import Path

TRANSLATIONS = {
    # 201 [Chi] caps=[4]
    201: ("唧——", None),

    # 202 [Hideki] caps=[13]
    202: ("哈啊、哈啊、哈啊……", None),

    # 203 [Shinbo] caps=[10, 15]
    203: ("喂喂你没事吧。\n这副德行还能玩得转电脑吗？", None),

    # 204 [Hideki] caps=[17, 15]
    204: ("说什么呢。对方不过是台电脑啊。\n当、当然不会有问题的啦——。", None),

    # 205 [Chi] caps=[2]
    205: ("唧？", None),

    # 206 [Shinbo] caps=[7, 14, 4]
    206: ("没办法啦，\n用丝茉茉来检查看看吧。\n丝茉茉！", None),

    # 207 [Sumomo] caps=[3]
    207: ("在！", None),

    # 208 [Shinbo] caps=[14]
    208: ("啊——！死机了。啊啊！", None),

    # 209 [Hideki] caps=[3]
    209: ("哎？", None),

    # 210 [Shinbo] caps=[9, 13]
    210: ("我的便携机啊。\n丝茉茉彻底瘫痪了啊！", None),

    # 211 [Hideki] caps=[12]
    211: ("嗯？？……这、怎么回事？", None),

    # 212 [Shinbo] caps=[16]
    212: ("丝茉茉坏掉了啦——！", None),

    # 213 [Hideki] caps=[11]
    213: ("噫！！啊、啊是吗……", None),

    # 214 [Shinbo] caps=[4, 13]
    214: ("呜哇！\n我可搞不定这家伙啊！", None),

    # 215 [None] caps=[15, 7, 13]
    215: ("总之，我给你介绍个\n精通自制电脑的人！\n就在附近走着就能到。", "总之，我给你介绍个\n懂组装机的人！\n就在附近走着就能到。"),

    # 216 [Hideki] caps=[10, 7]
    216: ("那个，自制电脑\n到底是什么意思？", "那个，自制电脑\n是什么意思？"),

    # 217 [Shinbo] caps=[15, 16, 13]
    217: ("外观也是从没见过的类型。\n虽然像搭载了极强的ＣＰＵ，\n但内部构造完全看不透。", None),

    # 218 [None] caps=[15, 6]
    218: ("只能认为是某人自己动手\n组装出来的吧……", "只能认为是某人自己动手\n组装的吧……"),

    # 219 [Hideki] caps=[16]
    219: ("自己做吗？把电脑做出来！？", None),

    # 220 [Shinbo] caps=[10, 11, 13]
    220: ("对，他在那方面\n非常精通，\n说不定能看出点名堂。", None),

    # 221 [Shinbo] caps=[11, 13]
    221: ("地图先给你留一份，\n有需要的时候记得用啊！", None),

    # 222 [None] caps=[17, 14, 9]
    222: ("（按З按钮切换为图标模式，\n　从重要道具菜单中\n　选择就可以了哦）", "（按З按钮切换为图标模式，\n　从重要道具菜单中\n　选择就行了哦）"),

    # 223 [Hideki] caps=[13, 14, 7]
    223: ("今天该去新保介绍的\n精通自制电脑的人家里\n拜访才对。", None),

    # 224 [Hideki] caps=[14, 14, 7]
    224: ("对了，该去新保介绍的\n精通自制电脑的人家里\n拜访才对。", None),

    # 225 [Hideki] caps=[13, 11, 14]
    225: ("我记得是收在重要道具里，\n确认一下拿出来用就好\n了吧。（是按З按钮来着？）", None),

    # 226 [Hideki] caps=[16, 14, 7]
    226: ("给忘了！！该去新保介绍的\n精通自制电脑的人家里\n拜访才对。", None),

    # 227 [Hideki] caps=[14, 11]
    227: ("对了，今天约好要从日比谷\n太太那里拿衣服来着。", None),

    # 228 [Hideki] caps=[13, 6]
    228: ("你好啊——日比谷太太。\n我是本须和。", None),

    # 229 [Ms. Hibiya] caps=[9, 13]
    229: ("好的，本须和同学。\n请稍微等一下哦。", None),

    # 230 [Ms. Hibiya] caps=[9, 9, 8]
    230: ("让你久等了。\n这个要是合身\n就好了呢。", None),

    # 231 [Hideki] caps=[14]
    231: ("哪里，实在太感谢您了。", None),

    # 232 [Ms. Hibiya] caps=[12]
    232: ("没有给你添麻烦吧？", None),

    # 233 [Hideki] caps=[9, 13]
    233: ("怎么会呢！\n真是帮大忙了。对吧。", None),

    # 234 [Chi] caps=[3]
    234: ("唧——", None),

    # 235 [Ms. Hibiya] caps=[5]
    235: ("太好了……", None),

    # 236 [Hideki] caps=[14, 12, 7]
    236: ("说起来稔君曾说过，只要教她\n她就会逐渐学会\n各种事情呢……", None),

    # 237 [None] caps=[13, 9]
    237: ("该教些什么、怎么教才好？\n嗯——完全搞不懂！", None),

    # 238 [Chi] caps=[3]
    238: ("唧——", None),

    # 239 [Hideki] caps=[8]
    239: ("对了，名字！！", None),

    # 240 [Hideki] caps=[6, 12, 9]
    240: ("稔君和新保\n也都给自己的电脑\n起了名字呢……", None),

    # 241 [Chi] caps=[2]
    241: ("唧？", None),

    # 242 [Hideki] caps=[13, 9]
    242: ("没错，首先得教她\n自己的名字才行！", None),

    # 243 [Chi] caps=[3]
    243: ("唧。", None),

    # 244 [Hideki] caps=[9]
    244: ("……唧……唧啊……", None),

    # 245 [Chi] caps=[3]
    245: ("唧？", None),

    # 246 [Hideki] caps=[13, 10]
    246: ("好，决定了！你的名字\n就叫唧！听懂了吗？", None),

    # 247 [Chi] caps=[12]
    247: ("唧……名字……【唧】。", None),

    # 248 [Hideki] caps=[14, 11, 7]
    248: ("凭我这种水平，可能没办法\n教给你很多东西，\n不过啊，", None),

    # 249 [None] caps=[13]
    249: ("今后请多关照啦，唧。", None),

    # 250 [Chi] caps=[4]
    250: ("唧——！", None),

    # 251 [Hideki] caps=[5]
    251: ("哇啊——！", None),

    # 252 [Chi] caps=[4]
    252: ("唧！", None),

    # 253 [Shinbo] caps=[8]
    253: ("本须和，在吗？", None),

    # 254 [Hideki] caps=[12]
    254: ("哦，新保。有啥事吗？", None),

    # 255 [Chi] caps=[3]
    255: ("唧？", None),

    # 256 [Chi] caps=[3]
    256: ("唧？", None),

    # 257 [Hideki] caps=[5]
    257: ("嗯？……", None),

    # 258 [Shinbo] caps=[13, 11, 8]
    258: ("喂喂，这样好吗本须和？\n好歹也教教她怎么\n打招呼吧？", None),

    # 259 [Shinbo] caps=[14, 14]
    259: ("该对唧说点什么的时候，\n也就是你在思考的时候，", None),

    # 260 [None] caps=[15]
    260: ("你要给出回应才行啊。", None),

    # 261 [None] caps=[16, 14]
    261: ("（И按钮＝ＯＫ、Ж按钮＝ＮＧ\n　不按按钮＝保持沉默哦。）", None),

    # 262 [Hideki] caps=[13]
    262: ("嗯，真可爱啊。唧。", None),

    # 263 [Shinbo] caps=[13, 11, 8]
    263: ("喂喂，这样好吗本须和？\n好歹也教教她怎么\n打招呼吧？", None),

    # 264 [Shinbo] caps=[14, 14]
    264: ("该对唧说点什么的时候，\n也就是你在思考的时候，", None),

    # 265 [None] caps=[15]
    265: ("你要给出回应才行啊。", None),

    # 266 [None] caps=[16, 14]
    266: ("（И按钮＝ＯＫ、Ж按钮＝ＮＧ\n　不按按钮＝保持沉默哦。）", None),

    # 267 [Hideki] caps=[12, 14]
    267: ("唧。遇到人的时候，\n要说「你好」哦。", None),

    # 268 [Chi] caps=[6]
    268: ("你好？", None),

    # 269 [Chi] caps=[6]
    269: ("你好？", None),

    # 270 [Hideki] caps=[0, 5]
    270: ("\n嗯？……", None),

    # 271 [Shinbo] caps=[13, 6, 11]
    271: ("唧说的没有错哦。\n对的话就好好\n教导她一下啦。", None),

    # 272 [None] caps=[12, 13]
    272: ("（你在思考的时候，\n　要按И按钮哦。）", None),

    # 273 [Hideki] caps=[8]
    273: ("嗯？说错了吗？", None),

    # 274 [Shinbo] caps=[13, 6, 11]
    274: ("唧说的没有错哦。\n对的话就好好\n教导她一下啦。", None),

    # 275 [None] caps=[11, 13]
    275: ("（你在思考时，\n　要按И按钮哦。）", None),

    # 276 [Hideki] caps=[11, 9]
    276: ("对！遇到人的时候\n要说「你好」。", None),

    # 277 [Chi] caps=[13]
    277: ("【你好】唧记住了。", None),

    # 278 [Hideki] caps=[14]
    278: ("话说回来新保，你找我有啥事？", None),

    # 279 [Shinbo] caps=[16, 5]
    279: ("啊、啊是啥来着？完全给忘了。\n那我走啦。", None),

    # 280 [Ms. Hibiya] caps=[12]
    280: ("晚上好，本须和同学。", None),

    # 281 [Hideki] caps=[15, 15]
    281: ("啊，日比谷太太！昨天送唧衣服\n真是太感谢您了。", None),

    # 282 [Ms. Hibiya] caps=[13, 13]
    282: ("唧？哎呀，原来给电脑小姐\n起了这个名字呀。", None),

    # 283 [Hideki] caps=[12, 8]
    283: ("啊、不，因为她只会\n发出「唧」的声音……", "啊、不，因为她只会\n说「唧」……"),

    # 284 [Ms. Hibiya] caps=[15]
    284: ("呵呵，真是个可爱的名字呢。", None),

    # 285 [Chi] caps=[12]
    285: ("管理员太太，你好。", None),

    # 286 [Chi] caps=[12]
    286: ("管理员太太，你好。", None),

    # 287 [Hideki] caps=[5]
    287: ("嗯？……", None),

    # 288 [Ms. Hibiya] caps=[17, 9]
    288: ("哎呀，连打招呼都会了呀。\n不过现在已经是晚上了呢……", "哎呀，连打招呼都会了呀。\n不过现在是晚上呢…"),

    # 289 [Ms. Hibiya] caps=[15]
    289: ("想对唧说些什么的时候……", None),

    # 290 [None] caps=[16, 12, 13]
    290: ("也就是在本须和同学思考的时候，\n给出相应的回应，\n不就可以了吗？", None),

    # 291 [None] caps=[16, 15]
    291: ("（И按钮＝ＯＫ、Ж按钮＝ＮＧ\n　不按按钮＝保持沉默哦。）", None),

    # 292 [Hideki] caps=[9]
    292: ("嗯，回答得不错。", None),

    # 293 [Ms. Hibiya] caps=[17, 9]
    293: ("哎呀，连打招呼都会了呀。\n不过现在是晚上了……", "哎呀，连打招呼都会了呀。\n不过现在是晚上呢…"),

    # 294 [Hideki] caps=[8]
    294: ("嗯——真可惜。", None),

    # 295 [Hideki] caps=[11, 9]
    295: ("唧，晚上遇到人的话\n要说「晚上好」。", None),

    # 296 [Chi] caps=[6]
    296: ("晚上好……", None),

    # 297 [Chi] caps=[6]
    297: ("晚上好……", None),

    # 298 [Hideki] caps=[5]
    298: ("嗯？……", None),

    # 299 [Ms. Hibiya] caps=[15, 7, 15]
    299: ("哎呀，唧说的没有错哦。\n请好好肯定她、\n认真教导她一下呢。", None),

    # 300 [None] caps=[14, 16]
    300: ("（在本须和思考的时候，\n　请帮他按下И按钮）", None),

    # 301 [Hideki] caps=[3]
    301: ("嗯～？", None),

    # 302 [Ms. Hibiya] caps=[15, 7, 15]
    302: ("哎呀，唧说的没有错哦。\n请好好肯定她、\n认真教导她一下呢。", None),

    # 303 [None] caps=[15, 16]
    303: ("（在本须和思考的时候，\n　请帮他按下И按钮）", None),

    # 304 [Hideki] caps=[9]
    304: ("嗯，回答得不错。", None),

    # 305 [Chi] caps=[13]
    305: ("【晚上好】唧记住了。", None),

    # 306 [Ms. Hibiya] caps=[10, 11, 6]
    306: ("话说回来本须和同学，\n昨天衣服的尺寸\n还合身吗？", None),

    # 307 [Hideki] caps=[10, 6, 16]
    307: ("啊，尺寸正合适。\n日比谷太太，\n真是太劳烦您了，非常感谢。", None),

    # 308 [Ms. Hibiya] caps=[15, 11]
    308: ("哪里的话，之后要是有什么事\n尽管跟我说哦。", None),

    # 309 [None] caps=[11]
    309: ("那么我先告辞了。", None),

    # 310 [Shinbo] caps=[16]
    310: ("本须和，明天的准备做好了吗？", None),

    # 311 [Hideki] caps=[14]
    311: ("啊！明天是预备校第一天啊！", None),

    # 312 [Shinbo] caps=[9]
    312: ("喂喂，你没问题吧？", None),

    # 313 [None] caps=[11, 13, 9]
    313: ("每周日晚上，\n都要制定接下来一周的\n日程安排哦。", None),

    # 314 [Shinbo] caps=[14, 6]
    314: ("嘛，为了咱俩都能顺利考上，\n一起加油吧。", None),

    # 315 [Hideki] caps=[8, 11, 5]
    315: ("说起来，我还\n从没去上过预备校\n呢。", None),

    # 316 [Hideki] caps=[7, 12]
    316: ("嗯～好刺眼……\n果然还是得买遮光窗帘……", None),

    # 317 [Chi] caps=[3]
    317: ("唧……", None),

    # 318 [Hideki] caps=[5]
    318: ("哇啊啊！", None),

    # 319 [Shinbo] caps=[5]
    319: ("本须和——", None),

    # 320 [Hideki] caps=[8]
    320: ("哇啊啊啊啊！", None),

    # 321 [Shinbo] caps=[15]
    321: ("抱歉啊，一大早就正忙着呢？", None),

    # 322 [Hideki] caps=[15]
    322: ("笨、笨蛋！才不是！这是因为……", None),

    # 323 [Shinbo] caps=[12, 5, 12]
    323: ("比起那个，已经到预备校\n的时间了。\n干嘛磨蹭啊。该走啦！", None),

    # 324 [Hideki] caps=[10, 9]
    324: ("啊，我马上就去。\n你先走一步吧。", None),

    # 325 [Shinbo] caps=[14, 5]
    325: ("啊，说来今天是清水老师的\n第一课。", None),

    # 326 [Hideki] caps=[5]
    326: ("清水老师？", None),

    # 327 [Shinbo] caps=[11, 14, 5]
    327: ("之前不是提过吗？\n预备校里有个绝世大美女\n老师在。", None),

    # 328 [Hideki] caps=[15]
    328: ("啊，对哦！我、我马上就去！", None),

    # 329 [Shinbo] caps=[7]
    329: ("搞快点啦！", None),

    # 330 [Shinbo] caps=[8, 13, 9]
    330: ("我先走一步啦。\n然后趁机跟美女老师好好\n聊聊天去咯。", None),

    # 331 [Hideki] caps=[13]
    331: ("别开玩笑了，收拾收拾。", None),

    # 332 [Hideki] caps=[10]
    332: ("那，我出门了哦。", None),

    # 333 [Chi] caps=[3]
    333: ("唧？", None),

    # 334 [Hideki] caps=[15]
    334: ("晚上我就会乖乖回来的啦。", None),

    # 335 [Chi] caps=[3]
    335: ("唧——", None),

    # 336 [Ms. Hibiya] caps=[6]
    336: ("本须和同学。", None),

    # 337 [Hideki] caps=[6, 10]
    337: ("日比谷太太。\n早上好啊。", None),

    # 338 [Ms. Hibiya] caps=[10, 7]
    338: ("早上好。\n要去预备校吗？", None),

    # 339 [Hideki] caps=[3]
    339: ("是的。", None),

    # 340 [Ms. Hibiya] caps=[10]
    340: ("请加油努力哦。", None),

    # 341 [Hideki] caps=[3, 9, 14]
    341: ("好的。\n（日比谷太太今天也\n　好漂亮啊，真治愈——）", None),

    # 342 [Ms. Hibiya] caps=[9]
    342: ("路上请小心哦。", None),

    # 343 [Hideki] caps=[10]
    343: ("好的。我出发了。", None),

    # 344 [Chi] caps=[9]
    344: ("路上小心……", None),

    # 345 [Chi] caps=[11]
    345: ("【路上小心】。", None),

    # 346 [Hideki] caps=[7, 13, 9]
    346: ("哦！？……嗯！\n（嘿嘿，今天看来会是\n　美好的一天呢。）", None),

    # 347 [Shinbo] caps=[10, 13, 9]
    347: ("哦，本须和来啦。\n话说回来，听说你去过\n国分寺家里了？", None),

    # 348 [Hideki] caps=[11, 9, 13]
    348: ("是啊，现在的初中生\n难道全都那样吗？\n一个人就有好几台电脑。", None),

    # 349 [Shinbo] caps=[16]
    349: ("要是那样我也想重读初中了。", None),

    # 350 [Hideki] caps=[8, 8, 4]
    350: ("不过，你是怎么\n跟他认识的啊？\n和稔君……", "不过，你是怎么\n跟他认识的啊？\n和稔君…"),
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

    # Load existing translations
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
