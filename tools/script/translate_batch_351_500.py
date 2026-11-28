"""Translate batch 351 to 500 (150 lines): Shimizu-sensei class, naming practice, panty shopping."""

import json
from pathlib import Path

TRANSLATIONS = {
    # 351 [Shinbo] caps=[11, 6]
    351: ("啊，是在网上的\n论坛认识的。", None),

    # 352 [None] caps=[16, 12, 6]
    352: ("在自组电脑的ＢＢＳ上认识后，\n之后就经常用邮件\n交流情报啦。", None),

    # 353 [None] caps=[11, 10]
    353: ("所以，查出什么了吗？\n你家那台电脑？", None),

    # 354 [Hideki] caps=[16, 6]
    354: ("没呢。就算连上稔君家的４台电脑\n也是束手无策。", "没呢。就算连上稔君家的４台电脑\n也束手无策。"),

    # 355 [None] caps=[8, 15, 14]
    355: ("最后弄清楚的，\n也就是她果然是自制电脑、\n以及具备学习功能而已吧……", None),

    # 356 [None] caps=[14, 12, 6]
    356: ("好像是加了叫安全保护的锁，\n具体情况完全没办法\n查清楚呢。", None),

    # 357 [Shinbo] caps=[10, 15]
    357: ("那不是走大运了吗！\n居然能捡到那么厉害的电脑！", None),

    # 358 [None] caps=[14, 15]
    358: ("连国分寺那里的４台电脑都\n拿她没办法的自制机可极罕见！", None),

    # 359 [Shinbo] caps=[14, 13, 13]
    359: ("嘛，今后要是再遇到什么问题，\n尽管来问我和国分寺吧。\n能帮得上的我们一定帮。", None),

    # 360 [Hideki] caps=[7, 6, 12]
    360: ("谢、谢谢啊。\n啊，说起来\n你的那台便携电脑……", None),

    # 361 [Shinbo] caps=[10, 11, 12]
    361: ("你可算问起这个了！\n真是快把我折腾惨了。\n花了不少功夫才修好呢。", None),

    # 362 [None] caps=[5]
    362: ("丝茉茉——", None),

    # 363 [Sumomo] caps=[8]
    363: ("嗨咻、嗨咻。", None),

    # 364 [None] caps=[4]
    364: ("在——", None),

    # 365 [Hideki] caps=[6, 13, 12]
    365: ("太好了——。\n当时一直晕过去不省人事，\n我还以为该怎么办呢。", None),

    # 366 [Shinbo] caps=[7, 10, 14]
    366: ("宝贝丝茉茉，\n我可不会放任不管。\n毕竟又花钱又花了精力的。", None),

    # 367 [Shinbo] caps=[12, 11]
    367: ("好在数据方面都有做过备份，\n这才没酿成大祸，", "数据方面做过备份算万幸，\n这才没酿成大祸，"),

    # 368 [Shinbo] caps=[10, 12]
    368: ("要是需要更换零件，\n我可绝对要找你报销了。", None),

    # 369 [Hideki] caps=[7]
    369: ("我可没钱。", None),

    # 370 [Shinbo] caps=[8]
    370: ("没钱也得硬掏。", None),

    # 371 [Hideki] caps=[4]
    371: ("魔鬼。", None),

    # 372 [Yuzuki] caps=[3]
    372: ("活该。", None),

    # 373 [Hideki] caps=[14, 9]
    373: ("电脑的零件到底一般\n要花多少钱啊？", None),

    # 374 [Shinbo] caps=[10]
    374: ("这个嘛——。丝茉茉！", None),

    # 375 [Sumomo] caps=[3]
    375: ("在！", None),

    # 376 [Shinbo] caps=[16]
    376: ("你的这块内存，现在市价多少？", None),

    # 377 [Sumomo] caps=[7]
    377: ("这就进行检索～", None),

    # 378 [Sumomo] caps=[3]
    378: ("……", None),

    # 379 [Hidden/Unknown] caps=[8, 11, 5]
    379: ("已检索到结果。\n单条１ＧＢ内存售价\n四万八千日元～", "已检索到结果。\n单条１ＧＢ售价是\n四万八千。"),

    # 380 [Hideki] caps=[14]
    380: ("欸——！居然要那么贵吗！！", None),

    # 381 [Hidden/Unknown] caps=[4, 13]
    381: ("好啦——。\n大家快点回到座位上咯——。", "好啦。\n大家快点回到座位上咯——。"),

    # 382 [Hideki] caps=[3]
    382: ("哦！", None),

    # 383 [Ms. Shimizu] caps=[14, 15]
    383: ("我的名字叫清水多香子。\n负责的科目是古文、数学与英语。", None),

    # 384 [Ms. Shimizu] caps=[14, 15, 6]
    384: ("接下来的这一年，将由我来辅导\n大家的学习功课。\n请多关照啦。", None),

    # 385 [Hideki] caps=[10, 16]
    385: ("（清水多香子老师啊……\n　果然像传闻中一样是个大美女……）", "（清水多香子老师…\n　果然如传闻所言是大美女…）"),

    # 386 [Ms. Shimizu] caps=[13]
    386: ("那么在正式开始上课前……", None),

    # 387 [Ms. Shimizu] caps=[13]
    387: ("首先要开始点名咯——。", None),

    # 388 [Hideki] caps=[5]
    388: ("点名？…", None),

    # 389 [Hidden/Unknown] caps=[15]
    389: ("老师，这里又不是小学。", None),

    # 390 [Ms. Shimizu] caps=[11, 13, 5]
    390: ("有什么关系嘛。其实我\n以前一直非常憧憬当\n小学老师呢～", "有什么关系嘛。其实我\n以前一直非常憧憬当\n小学老师。"),

    # 391 [Ms. Shimizu] caps=[13, 5, 4]
    391: ("那么，请精神饱满地答到哦。\n首先是１号。\n浅冈同学。", "那么，请精神饱满地答到哦。\n首先１号。\n浅冈君。"),

    # 392 [Hideki] caps=[14]
    392: ("（总觉得挺不错的呢，那位老师。）", "（总觉得挺不错呢，那位老师）"),

    # 393 [None] caps=[14, 13, 7]
    393: ("（如果是那位老师当小学班主任，\n　让我重新回去读小学\n　也挺乐意啊……）", "（要是那位老师当班主任，\n　让我重新回去读小学\n　也乐意啊…）"),

    # 394 [Hideki] caps=[16]
    394: ("（……嘿嘿。这种感觉真好啊。）", None),

    # 395 [Ms. Shimizu] caps=[5, 5]
    395: ("本须和同学。\n本须和同学。", "本须和君。\n本须和君。"),

    # 396 [Ms. Shimizu] caps=[5]
    396: ("本须和同学！", "本须和君！"),

    # 397 [Hideki] caps=[4]
    397: ("到！！", None),

    # 398 [Ms. Shimizu] caps=[11]
    398: ("刚才魂飞到哪去啦？", None),

    # 399 [Hideki] caps=[5]
    399: ("啊，在……", None),

    # 400 [Ms. Shimizu] caps=[11, 8]
    400: ("不好好听课的话\n可是很大的损失哦。", "不好好听课的话\n可是很大损失哦。"),

    # 401 [Hideki] caps=[4]
    401: ("是！！", None),

    # 402 [Shinbo] caps=[1]
    402: ("…", None),

    # 403 [Hideki] caps=[12, 14, 10]
    403: ("嗯——虽然唧好像稍微\n懂得跟我说各种各样的话了，\n但总觉得还少了点什么……", "嗯——虽然唧好像稍微\n懂得跟我说各种各样的话了，\n总觉得少了什么…"),

    # 404 [Chi] caps=[3]
    404: ("唧。", None),

    # 405 [Hideki] caps=[3]
    405: ("唧。", None),

    # 406 [Chi] caps=[3]
    406: ("唧？", None),

    # 407 [Hideki] caps=[11, 11, 13]
    407: ("对了，是我的名字啊。\n果然叫了她的名字，\n她也得叫出我的名字才行嘛。", None),

    # 408 [None] caps=[13]
    408: ("唧，你知道我叫什么名字吗？", None),

    # 409 [Chi] caps=[5]
    409: ("名字？…", None),

    # 410 [Hideki] caps=[10]
    410: ("对，是我的名字哦。", None),

    # 411 [Chi] caps=[1]
    411: ("。", None),

    # 412 [Hideki] caps=[12, 12]
    412: ("嗯——，再练习练习，\n争取能念得更顺溜一点吧。", None),

    # 413 [Chi] caps=[1]
    413: ("。", None),

    # 414 [Hideki] caps=[3]
    414: ("对！", None),

    # 415 [Chi] caps=[1]
    415: ("。", None),

    # 416 [Hideki] caps=[6, 13, 6]
    416: ("很棒哦唧！\n好啦，这下我的名字也记住了。\n太完美了！", "很棒哦唧！\n好啦，这下名字也记住了。\n太完美了！"),

    # 417 [Hideki] caps=[14, 6]
    417: ("果然被呼唤名字的时候，\n心里特别高兴呢。", "果然被呼唤名字的时候，\n特别高兴呢。"),

    # 418 [Chi] caps=[4]
    418: ("唧——", None),

    # 419 [Hideki] caps=[9]
    419: ("哈啊……哈啊……哈啊", "哈啊…哈啊…哈啊"),

    # 420 [Store Clerk] caps=[14]
    420: ("讨厌，那个人怎么又来了呀。", None),

    # 421 [Store Clerk] caps=[12, 11]
    421: ("最近老是直愣愣地站在店门口，\n真让人起鸡皮疙瘩。", "最近老是站在店门口，\n真让人起鸡皮疙瘩。"),

    # 422 [Hideki] caps=[6, 11]
    422: ("好、好吧……\n今天一定要进去！", None),

    # 423 [Hideki] caps=[12, 12, 9]
    423: ("不、不行啊啊啊啊啊！\n为什么一句「请给我内裤」\n就是说不出口啊——！", "不、不行啊啊啊啊啊！\n为什么一句「请给我内裤」\n就是说不出口啊！"),

    # 424 [Hideki] caps=[12, 9, 6]
    424: ("唉，结果还是没买成……\n我到底在搞什么鬼啊……\n我回来了～", "唉，结果还是没买成……\n我到底在搞什么鬼…\n我回来了～"),

    # 425 [Chi] caps=[10]
    425: ("【你回来了】。", None),

    # 426 [Hideki] caps=[6, 14]
    426: ("唉，唧……\n今天我还是没能买到内裤……", None),

    # 427 [Hideki] caps=[14, 15]
    427: ("衣服虽然找日比谷太太想办法\n要来了，可唯独内裤这种事啊……", None),

    # 428 [Hideki] caps=[16, 14, 4]
    428: ("「日比谷太太能把内裤给我吗！」\n这种话怎么可能当面说得出口\n啊。", None),

    # 429 [Shinbo] caps=[15]
    429: ("满嘴内裤，大晚上还挺有精神。", None),

    # 430 [Hideki] caps=[13]
    430: ("新保！进来好歹敲下门啊。", None),

    # 431 [Shinbo] caps=[12, 14]
    431: ("我敲了啊，是你自言自语念叨\n内裤太入迷根本没听到吧。", "我敲了，是你念叨\n内裤太入迷根本没听到吧。"),

    # 432 [Hideki] caps=[16]
    432: ("欸？我刚才说梦话一样念得那么响？", None),

    # 433 [Shinbo] caps=[8]
    433: ("简直滔滔不绝。", None),

    # 434 [Hideki] caps=[2]
    434: ("呃。", None),

    # 435 [Shinbo] caps=[16, 12]
    435: ("所以呢？只是去买个内裤而已，\n就真有那么难为情吗？", None),

    # 436 [Hideki] caps=[13, 12, 12]
    436: ("可、可是那家店整座建筑\n都散发着超浓烈的女孩子气场，\n实在太让人望而生畏了啊。", "可、可是那家店整座建筑\n都散发出女孩子气场，\n实在太让人望而生畏了啊。"),

    # 437 [None] caps=[14, 3]
    437: ("只要踏入半径五米范围内\n我就…", None),

    # 438 [Hideki] caps=[14, 15]
    438: ("唉——虽说如此，总不能一直\n这么光着身子不管不顾吧……", None),

    # 439 [Shinbo] caps=[14, 10, 8]
    439: ("既然这样，直接让唧自己\n去店里买回来\n不就可以了吗？", None),

    # 440 [Hideki] caps=[2]
    440: ("啊？", None),

    # 441 [Hideki] caps=[15, 12]
    441: ("怎、怎么可能做得到这种事啊！\n居然让唧独自一人出门走动。", "怎、怎么可能做得到这种事啊！\n居然让唧独自一人出门。"),

    # 442 [Shinbo] caps=[17]
    442: ("放心吧，我可以把丝茉茉借给你。", None),

    # 443 [Hideki] caps=[2]
    443: ("欸？", None),

    # 444 [Shinbo] caps=[13, 13, 4]
    444: ("这家伙身上安装了\n专门的地图导航软件，\n所以说", None),

    # 445 [None] caps=[9, 14]
    445: ("只要设定好目的地，\n就能准确给出行走路线指引呢。", None),

    # 446 [Hideki] caps=[12, 6]
    446: ("居然连这种事都能办到！\n太厉害了吧。", None),

    # 447 [Shinbo] caps=[6, 13]
    447: ("那就定啦，\n丝茉茉就交给你多关照咯！", None),

    # 448 [Chi] caps=[2]
    448: ("唧？", None),

    # 449 [Hideki] caps=[11]
    449: ("想去买东西试试看吗？", None),

    # 450 [Chi] caps=[4]
    450: ("买东西？", None),

    # 451 [Hideki] caps=[12]
    451: ("是啊，去、去买内裤。", None),

    # 452 [Chi] caps=[5]
    452: ("内……裤？", None),

    # 453 [Hideki] caps=[7]
    453: ("听好咯，唧。", None),

    # 454 [Hideki] caps=[5]
    454: ("就是这个。", None),

    # 455 [Hideki] caps=[14]
    455: ("今天你要把这个买回来哦。", None),

    # 456 [Chi] caps=[4]
    456: ("配菜？", None),

    # 457 [Hideki] caps=[6]
    457: ("才、才不是！", None),

    # 458 [Hideki] caps=[15]
    458: ("虽、虽然这确实是配菜没错啦。", None),

    # 459 [Hideki] caps=[12, 11]
    459: ("不对！我指的是\n这个人身上穿的这个！", None),

    # 460 [Hideki] caps=[10, 9, 8]
    460: ("这个啦、还有这个、\n这些你明白了吗？\n这就是内裤。", None),

    # 461 [Chi] caps=[4]
    461: ("内裤。", None),

    # 462 [Chi] caps=[7]
    462: ("，想要这个？", None),

    # 463 [Hideki] caps=[5, 12, 5]
    463: ("没、没错！\n我想要的就是这个！\n记住了吗？", None),

    # 464 [Hidden/Unknown] caps=[6]
    464: ("唧记住了。", None),

    # 465 [Hideki] caps=[6]
    465: ("哇啊啊啊！", None),

    # 466 [Sumomo] caps=[11, 13, 7]
    466: ("早上好啊各位——！\n今天也精神满满地做起\n「早起唤醒操」吧——！", "早上好啊各位——！\n今天也精神饱满地做起\n早操吧——！"),

    # 467 [Hideki] caps=[9]
    467: ("什么鬼东西啊——！", None),

    # 468 [Sumomo] caps=[12]
    468: ("好——可——怕——啊！", None),

    # 469 [Hideki] caps=[10, 7]
    469: ("新保这家伙，每天早上\n就是这样醒的？", None),

    # 470 [Hideki] caps=[16, 4]
    470: ("总之，今天唧的安全就拜托你了。\n丝茉茉。", None),

    # 471 [Sumomo] caps=[4]
    471: ("是！", None),

    # 472 [Chi] caps=[7]
    472: ("我出门了。", None),

    # 473 [Hideki] caps=[11]
    473: ("路上可千万别乱跑哦。", None),

    # 474 [Hideki] caps=[11, 11]
    474: ("还有绝对不能随便跟着\n陌生人走哦。", None),

    # 475 [Hideki] caps=[14]
    475: ("还有，一定要注意车辆啊！", None),

    # 476 [Chi] caps=[12]
    476: ("不乱跑、陌生人、车辆。", None),

    # 477 [Hideki] caps=[11, 10, 7]
    477: ("最后再复习一遍哦。\n见到店员的时候，\n该怎么说？", None),

    # 478 [Chi] caps=[8]
    478: ("请给我、内裤。", None),

    # 479 [Hideki] caps=[18, 6]
    479: ("没错！然后拿出钱把内裤买回来。\n明白了吗？", None),

    # 480 [Chi] caps=[7]
    480: ("唧明白了。", None),

    # 481 [Chi] caps=[7]
    481: ("我出发了。", None),

    # 482 [Hideki] caps=[8]
    482: ("真的……没问题吗", None),

    # 483 [Ms. Hibiya] caps=[3]
    483: ("哎呀？", None),

    # 484 [Ms. Hibiya] caps=[11, 8]
    484: ("今天唧是一个人\n出门去吗？", None),

    # 485 [Chi] caps=[12]
    485: ("唧和丝茉茉去买东西。", None),

    # 486 [Ms. Hibiya] caps=[8, 14]
    486: ("哎呀，真不错呢。\n路上请小心，早点回来哦。", None),

    # 487 [Chi] caps=[7]
    487: ("我出发了。", None),

    # 488 [Sumomo] caps=[5, 15]
    488: ("那么接下来，\n导航指引正式开始咯——！", "那么接下来\n导航指引正式开始咯——！"),

    # 489 [Sumomo] caps=[9, 12]
    489: ("请大步甩开手臂，\n精神抖擞地前进吧——！", None),

    # 490 [Chi] caps=[16]
    490: ("内裤、内裤、内裤、内裤。", None),

    # 491 [Sumomo] caps=[16]
    491: ("好嘞——下一个路口向右转——！", None),

    # 492 [Chi] caps=[16]
    492: ("好嘞——下一个路口向右转——！", None),

    # 493 [Chi] caps=[6]
    493: ("该怎么办……", None),

    # 494 [Chi] caps=[6]
    494: ("唧，去。", None),

    # 495 [Chi] caps=[8]
    495: ("唧，不去。", None),

    # 496 [Chi] caps=[12]
    496: ("内裤、内裤、内裤。", None),

    # 497 [Sumomo] caps=[15]
    497: ("前方直行３０米咯——！", None),

    # 498 [Chi] caps=[15]
    498: ("前方直行３０米咯——！", None),

    # 499 [Chi] caps=[6]
    499: ("该怎么办……", None),

    # 500 [Chi] caps=[6]
    500: ("唧，去。", None),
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
