"""Translate batch 501 to 650 (150 lines): Chi panty shopping adventure, Yumi breast encounter, Hideki arrested."""

import json
from pathlib import Path

TRANSLATIONS = {
    # 501 [Chi] caps=[8]
    501: ("唧，不去。", None),

    # 502 [Chi] caps=[4]
    502: ("自行车。", None),

    # 503 [Sumomo] caps=[12]
    503: ("回答正确——！", None),

    # 504 [Chi] caps=[3]
    504: ("信号。", None),

    # 505 [Sumomo] caps=[12, 8]
    505: ("回答正确——！\n又答对啦～！", None),

    # 506 [Chi] caps=[5]
    506: ("斑马线。", None),

    # 507 [Sumomo] caps=[10, 7]
    507: ("叮咚叮咚——！\n完全正确哦！", None),

    # 508 [Chi] caps=[4]
    508: ("内裤。", None),

    # 509 [Sumomo] caps=[7, 12]
    509: ("现在是绿灯咯！\n举起手过马路吧！", None),

    # 510 [Chi] caps=[7, 12]
    510: ("现在是绿灯咯！\n举起手过马路吧！", None),

    # 511 [Chi] caps=[6]
    511: ("该怎么办……", None),

    # 512 [Chi] caps=[6]
    512: ("唧，去。", None),

    # 513 [Chi] caps=[8]
    513: ("唧，不去。", None),

    # 514 [Chi] caps=[12]
    514: ("内裤、内裤、内裤。", None),

    # 515 [Sumomo] caps=[13, 10]
    515: ("好嘞，在这里先停下～！\n向马路对面过去咯！", None),

    # 516 [Chi] caps=[13, 10]
    516: ("好嘞，在这里先停下～！\n向马路对面过去咯！", None),

    # 517 [Chi] caps=[6]
    517: ("该怎么办……", None),

    # 518 [Chi] caps=[6]
    518: ("唧，去。", None),

    # 519 [Chi] caps=[8]
    519: ("唧，不去。", None),

    # 520 [Hideki] caps=[3]
    520: ("唉……", None),

    # 521 [Shinbo] caps=[5, 8]
    521: ("怎么啦？\n担心丝茉茉她们？", None),

    # 522 [Hideki] caps=[15]
    522: ("是啊……不知道顺不顺利……", None),

    # 523 [Ms. Shimizu] caps=[4]
    523: ("聊什么呢", None),

    # 524 [Hideki] caps=[12]
    524: ("说内裤的事呢。", None),

    # 525 [Ms. Shimizu] caps=[4]
    525: ("内裤？", None),

    # 526 [Hideki] caps=[15]
    526: ("对，内裤，内裤……欸？", None),

    # 527 [Hideki] caps=[14]
    527: ("啊……！天、天气真好呢～！", None),

    # 528 [Ms. Shimizu] caps=[11, 13]
    528: ("是呢，这好天气真想在\n室外尽情玩个痛快呀！", None),

    # 529 [Hideki] caps=[8, 12]
    529: ("对吧对吧？\n其实我也是这么想的！", None),

    # 530 [Ms. Shimizu] caps=[9]
    530: ("翻到１５页习题。", None),

    # 531 [Hideki] caps=[3]
    531: ("是……", None),

    # 532 [Chi] caps=[12]
    532: ("内裤、内裤、内裤。", None),

    # 533 [Sumomo] caps=[15]
    533: ("前方直行３０米咯——！", None),

    # 534 [Chi] caps=[15]
    534: ("前方直行３０米咯——！", None),

    # 535 [Chi] caps=[6]
    535: ("该怎么办……", None),

    # 536 [Chi] caps=[6]
    536: ("唧，去。", None),

    # 537 [Chi] caps=[8]
    537: ("唧，不去。", None),

    # 538 [Sumomo] caps=[14, 10, 9]
    538: ("这里不能买内裤哦——。\n请后退１２米，\n然后向左转吧——。", None),

    # 539 [Chi] caps=[14, 10, 9]
    539: ("这里不能买内裤哦——。\n请后退１２米，\n然后向左转吧——。", None),

    # 540 [Chi] caps=[6]
    540: ("该怎么办……", None),

    # 541 [Chi] caps=[6]
    541: ("唧，去。", None),

    # 542 [Chi] caps=[8]
    542: ("唧，不去。", None),

    # 543 [Sumomo] caps=[13, 10]
    543: ("好嘞，在这里先停下～！\n向马路对面过去咯！", None),

    # 544 [Chi] caps=[13, 10]
    544: ("好嘞，在这里先停下～！\n向马路对面过去咯！", None),

    # 545 [Chi] caps=[6]
    545: ("该怎么办……", None),

    # 546 [Chi] caps=[6]
    546: ("唧，去。", None),

    # 547 [Chi] caps=[8]
    547: ("唧，不去。", None),

    # 548 [Hideki] caps=[7]
    548: ("该不会…唧…", None),

    # 549 [Ms. Shimizu] caps=[6]
    549: ("怎么啦？", None),

    # 550 [Hideki] caps=[13]
    550: ("总有种不祥的预感……欸？", None),

    # 551 [Ms. Shimizu] caps=[15]
    551: ("既然站起来了就从２１页读起。", None),

    # 552 [Hideki] caps=[3]
    552: ("是……", None),

    # 553 [Chi] caps=[12]
    553: ("内裤、内裤、内裤。", None),

    # 554 [Sumomo] caps=[14, 10, 9]
    554: ("这里不能买内裤哦——。\n请后退１２米，\n然后向左转吧——。", None),

    # 555 [Chi] caps=[14, 10, 9]
    555: ("这里不能买内裤哦——。\n请后退１２米，\n然后向左转吧——。", None),

    # 556 [Chi] caps=[6]
    556: ("该怎么办……", None),

    # 557 [Chi] caps=[6]
    557: ("唧，去。", None),

    # 558 [Chi] caps=[8]
    558: ("唧，不去。", None),

    # 559 [Chi] caps=[12]
    559: ("内裤、内裤、内裤。", None),

    # 560 [Sumomo] caps=[15]
    560: ("前方直行３０米咯——！", None),

    # 561 [Hidden/Unknown] caps=[15]
    561: ("前方直行３０米咯——！", None),

    # 562 [Chi] caps=[6]
    562: ("该怎么办……", None),

    # 563 [Hidden/Unknown] caps=[6]
    563: ("唧，去。", None),

    # 564 [Chi] caps=[4]
    564: ("内裤。", None),

    # 565 [Sumomo] caps=[5]
    565: ("一二。", None),

    # 566 [Chi] caps=[4]
    566: ("内裤。", None),

    # 567 [Sumomo] caps=[5]
    567: ("一二。", None),

    # 568 [Chi] caps=[8]
    568: ("唧，不去。", None),

    # 569 [Chi] caps=[12]
    569: ("内裤、内裤、内裤。", None),

    # 570 [Sumomo] caps=[11]
    570: ("请在那里右转！", None),

    # 571 [Chi] caps=[11]
    571: ("请在那里右转！", None),

    # 572 [Chi] caps=[6]
    572: ("该怎么办……", None),

    # 573 [Chi] caps=[6]
    573: ("唧，去。", None),

    # 574 [Chi] caps=[8]
    574: ("唧，不去。", None),

    # 575 [Hideki] caps=[9, 11, 15]
    575: ("唧，真让人担心…\n能顺利买到吗？\n果然还是该跟去才对！", None),

    # 576 [Ms. Shimizu] caps=[10, 11]
    576: ("好，接下来请读到\n２３页的最后一段。", None),

    # 577 [Hideki] caps=[3]
    577: ("是……", None),

    # 578 [Hideki] caps=[8]
    578: ("啊——唧——！", None),

    # 579 [Sumomo] caps=[14, 15, 13]
    579: ("警告——！偏离导航路线了。\n请尽快回到正确的路线上来。\n正在重新规划修正路线——。", None),

    # 580 [Chi] caps=[4]
    580: ("内裤。", None),

    # 581 [Sumomo] caps=[3, 14, 5]
    581: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 582 [Chi] caps=[3, 14, 5]
    582: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 583 [Chi] caps=[6]
    583: ("该怎么办……", None),

    # 584 [Chi] caps=[6]
    584: ("唧，去。", None),

    # 585 [Chi] caps=[8]
    585: ("唧，不去。", None),

    # 586 [Hideki] caps=[3, 5, 12]
    586: ("唉，\n今天完全\n没心思听课啊。", None),

    # 587 [Hideki] caps=[11, 10]
    587: ("早知如此的话，\n我真该跟着一起去。", None),

    # 588 [Chi] caps=[12]
    588: ("内裤、内裤、内裤。", None),

    # 589 [Sumomo] caps=[15]
    589: ("前方直行３０米咯——！", None),

    # 590 [Chi] caps=[4]
    590: ("内裤。", None),

    # 591 [Sumomo] caps=[5]
    591: ("一二。", None),

    # 592 [Chi] caps=[4]
    592: ("内裤。", None),

    # 593 [Sumomo] caps=[5]
    593: ("一二。", None),

    # 594 [Sumomo] caps=[6, 9]
    594: ("停——！\n请停下来——！", None),

    # 595 [Chi] caps=[2]
    595: ("猫。", None),

    # 596 [Sumomo] caps=[12, 13]
    596: ("回答正确——！\n等它穿过去再走吧——！", None),

    # 597 [Chi] caps=[12]
    597: ("内裤、内裤、内裤。", None),

    # 598 [Sumomo] caps=[13, 10]
    598: ("好嘞，在这里先停下～！\n向马路对面过去咯！", None),

    # 599 [Chi] caps=[13, 10]
    599: ("好嘞，在这里先停下～！\n向马路对面过去咯！", None),

    # 600 [Chi] caps=[6]
    600: ("该怎么办……", None),

    # 601 [Chi] caps=[6]
    601: ("唧，去。", None),

    # 602 [Chi] caps=[8]
    602: ("唧，不去。", None),

    # 603 [Yumi] caps=[5]
    603: ("猜猜是谁！", None),

    # 604 [Hideki] caps=[5]
    604: ("哇啊——！", None),

    # 605 [Yumi] caps=[13]
    605: ("呀！对、对不起！", None),

    # 606 [Hideki] caps=[9]
    606: ("裕、是裕美吗？", None),

    # 607 [Yumi] caps=[6]
    607: ("真对不起。", None),

    # 608 [None] caps=[14, 11, 11]
    608: ("本来想蒙住前辈眼睛的。\n但我个子太矮了，\n只能勉强够到脖子……", None),

    # 609 [Yumi] caps=[10]
    609: ("前辈，您没事吧？", None),

    # 610 [Hideki] caps=[4, 14, 7]
    610: ("呜哇！\n（哇啊啊！胸、胸部、\n　胸部贴上来了——！）", "呜哇！\n（哇啊！胸、胸部、\n　胸部贴上了）"),

    # 611 [Yumi] caps=[3, 6]
    611: ("？？？\n本须和前辈？", None),

    # 612 [Hideki] caps=[10, 12]
    612: ("不过，刚才的触感……\n真的好软啊……", None),

    # 613 [None] caps=[12, 6]
    613: ("那么柔软细腻、\n又软绵绵的…", None),

    # 614 [Yumi] caps=[8, 6]
    614: ("胸部要是硬邦邦的\n那才吓人呢～", None),

    # 615 [Hideki] caps=[14, 11]
    615: ("哇啊！不是！那个！这个！\n我、我又在自言自语了。", None),

    # 616 [Yumi] caps=[16]
    616: ("说起来前辈在这做什么呢？", None),

    # 617 [Hideki] caps=[6, 12, 15]
    617: ("对、对了。\n我在找唧呢。\n抱歉裕美，下次再聊啦。", None),

    # 618 [Yumi] caps=[9]
    618: ("啊，前——辈！", None),

    # 619 [Hideki] caps=[3]
    619: ("唧。", None),

    # 620 [Hideki] caps=[3]
    620: ("唧！", None),

    # 621 [Hideki] caps=[6]
    621: ("唧——！！", None),

    # 622 [Chi] caps=[1, 14, 5]
    622: ("、\n过马路时要走斑马线，\n这样说过。", None),

    # 623 [Sumomo] caps=[6]
    623: ("真了不起！", None),

    # 624 [Chi] caps=[8, 14]
    624: ("要左右确认安全，\n举起手过马路，这样说过。", None),

    # 625 [Sumomo] caps=[11]
    625: ("越来越了不起啦——！！", None),

    # 626 [Hideki] caps=[11]
    626: ("你都记住了啊……唧……", None),

    # 627 [Chi] caps=[12]
    627: ("内裤、内裤、内裤。", None),

    # 628 [Sumomo] caps=[11]
    628: ("对，就是这个势头——！", None),

    # 629 [Chi] caps=[9]
    629: ("内裤，登在上面。", None),

    # 630 [None] caps=[1, 4]
    630: ("。\n配菜。", None),

    # 631 [Hideki] caps=[13, 13, 6]
    631: ("啊啊！你、你在干什么啊！\n虽然内裤确实也是配菜……\n才不是啦！！", None),

    # 632 [Chi] caps=[12]
    632: ("内裤、内裤、内裤。", None),

    # 633 [Sumomo] caps=[15]
    633: ("前方直行３０米咯——！", None),

    # 634 [Sumomo] caps=[6]
    634: ("停——！", None),

    # 635 [Sumomo] caps=[12, 13]
    635: ("恭喜你——！\n终于顺利到达目的地啦——！", None),

    # 636 [None] caps=[14, 9]
    636: ("咚咚咚、呼呼呼、\n叭噗叭噗叭噗——。", None),

    # 637 [Chi] caps=[11]
    637: ("在这里，能买内裤？", None),

    # 638 [Sumomo] caps=[9]
    638: ("在！可以买哦——！", None),

    # 639 [Hideki] caps=[10, 11, 13]
    639: ("干得漂亮，唧！\n好，接下来对店员说出\n早上教你的那句话吧！", None),

    # 640 [Chi] caps=[7]
    640: ("能买内裤……", None),

    # 641 [Hideki] caps=[11, 6, 13]
    641: ("来，唧。快说！\n是内裤哦。\n快说内裤！请给我内裤！", None),

    # 642 [Store Clerk] caps=[15, 9]
    642: ("讨厌！这人在店门口喊什么呢，\n满嘴内裤内裤的！", None),

    # 643 [Hideki] caps=[9, 15, 11]
    643: ("欸！不、那个！\n我只是想要内裤而已。\n太想要了才来跑腿…", None),

    # 644 [Store Clerk] caps=[13, 12, 10]
    644: ("呀啊！来、来人啊——！\n这人在店门口大喊内裤，\n还呼哧喘着粗气啊！", None),

    # 645 [Hidden/Unknown] caps=[13, 9]
    645: ("同学，详细情况进来说，\n请跟我来一趟。", None),

    # 646 [Hideki] caps=[4, 14, 6]
    646: ("欸？欸？\n不、不是的！我真的什么\n都没干啊！", None),

    # 647 [None] caps=[13, 10]
    647: ("我是无辜的！冤枉啊——！\n我只是想买内裤啊！", None),

    # 648 [Chi] caps=[4]
    648: ("内裤……", None),

    # 649 [None] caps=[7]
    649: ("请给我内裤。", None),

    # 650 [Hideki] caps=[11, 12, 12]
    650: ("啊——真是倒大霉了…\n为什么偏偏我要被当成\n变态那样对待啊……", None),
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
