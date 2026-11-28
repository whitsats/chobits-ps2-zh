"""Translate batch 651 to 800 (150 lines): Chi panty return, Hideki convenience store realization, part-time job hunt."""

import json
from pathlib import Path

TRANSLATIONS = {
    # 651 [Hideki] caps=[10, 7, 14]
    651: ("说起来，唧后来怎么样了？\n后来怎样了？\n能顺利买到就好了。", "说来唧后来怎样了？\n后来怎样了？\n能顺利买到就好了。"),

    # 652 [Hideki] caps=[7]
    652: ("我、我回来了……", "我、我回来了…"),

    # 653 [Chi] caps=[8]
    653: ("欢迎回家！", None),

    # 654 [Hideki] caps=[8, 12]
    654: ("唧！太好啦。\n你平安回来了啊。", None),

    # 655 [Hideki] caps=[15]
    655: ("那、那个，内裤买到了吗？", None),

    # 656 [Chi] caps=[2]
    656: ("唧。", None),

    # 657 [Hideki] caps=[10]
    657: ("是吗！买到了啊！", None),

    # 658 [Chi] caps=[3]
    658: ("这个。", None),

    # 659 [Hideki] caps=[9, 10, 10]
    659: ("怎……怎么是男式的……？\n唧、唧，你跟店员\n好好说明了吗？", "怎、怎么是男式的？\n唧、唧，你跟店员\n好好说明了吗？"),

    # 660 [Chi] caps=[8, 8]
    660: ("好好说了。\n「请给我内裤」", None),

    # 661 [None] caps=[11]
    661: ("然后，想要的是……", None),

    # 662 [None] caps=[7]
    662: ("，这样说了。", None),

    # 663 [Hideki] caps=[15]
    663: ("是吗……然后就拿出了这个？", None),

    # 664 [Hideki] caps=[10, 3]
    664: ("原……原来、如此、啊……\n唉。", "原…原来、如此、啊…\n唉。"),

    # 665 [Chi] caps=[9]
    665: ("这个内裤……不对吗？", "这内裤……不对吗？"),

    # 666 [Hideki] caps=[5, 9]
    666: ("辛苦啦。\n你真的很努力了呢。", None),

    # 667 [Chi] caps=[3]
    667: ("唧。", None),

    # 668 [Hideki] caps=[11, 8]
    668: ("还得去一次那家店吗……\n撑住啊，我……", None),

    # 669 [Chi] caps=[3]
    669: ("唧……？", "唧…？"),

    # 670 [Chi] caps=[9, 7]
    670: ("已经这么晚了。\n得回家才行。", None),

    # 671 [Sumomo] caps=[12, 13]
    671: ("那么，今天就先回去咯。\n明天再继续加油吧——。", None),

    # 672 [Sumomo] caps=[14, 15, 13]
    672: ("警告——！偏离导航路线了。\n请尽快回到正确的路线上来。\n正在重新规划修正路线——。", None),

    # 673 [Chi] caps=[4]
    673: ("内裤。", None),

    # 674 [Sumomo] caps=[3, 14, 5]
    674: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 675 [Sumomo] caps=[14, 15, 13]
    675: ("警告——！偏离导航路线了。\n请尽快回到正确的路线上来。\n正在重新规划修正路线——。", None),

    # 676 [Chi] caps=[4]
    676: ("内裤。", None),

    # 677 [Sumomo] caps=[3, 14, 5]
    677: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 678 [Sumomo] caps=[14, 15, 13]
    678: ("警告——！偏离导航路线了。\n请尽快回到正确的路线上来。\n正在重新规划修正路线——。", None),

    # 679 [Chi] caps=[4]
    679: ("内裤。", None),

    # 680 [Sumomo] caps=[3, 14, 5]
    680: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 681 [Sumomo] caps=[14, 15, 13]
    681: ("警告——！偏离导航路线了。\n请尽快回到正确的路线上来。\n正在重新规划修正路线——。", None),

    # 682 [Chi] caps=[4]
    682: ("内裤。", None),

    # 683 [Sumomo] caps=[3, 14, 5]
    683: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 684 [Sumomo] caps=[14, 15, 13]
    684: ("警告——！偏离导航路线了。\n请尽快回到正确的路线上来。\n正在重新规划修正路线——。", None),

    # 685 [Chi] caps=[4]
    685: ("内裤。", None),

    # 686 [Sumomo] caps=[3, 14, 5]
    686: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 687 [Chi] caps=[3, 14, 5]
    687: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 688 [Chi] caps=[6]
    688: ("该怎么办……", None),

    # 689 [Chi] caps=[6]
    689: ("唧，去。", None),

    # 690 [Chi] caps=[8]
    690: ("唧，不去。", None),

    # 691 [Sumomo] caps=[14, 15, 13]
    691: ("警告——！偏离导航路线了。\n请尽快回到正确的路线上来。\n正在重新规划修正路线——。", None),

    # 692 [Chi] caps=[4]
    692: ("内裤。", None),

    # 693 [Sumomo] caps=[3, 14, 5]
    693: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 694 [Chi] caps=[12]
    694: ("内裤、内裤、内裤。", None),

    # 695 [Sumomo] caps=[15]
    695: ("前方直行３０米咯——！", None),

    # 696 [Chi] caps=[15]
    696: ("前方直行３０米咯——！", None),

    # 697 [Chi] caps=[6]
    697: ("该怎么办……", None),

    # 698 [Chi] caps=[6]
    698: ("唧，去。", None),

    # 699 [Chi] caps=[4]
    699: ("内裤。", None),

    # 700 [Sumomo] caps=[5]
    700: ("一二。", None),

    # 701 [Chi] caps=[4]
    701: ("内裤。", None),

    # 702 [Sumomo] caps=[5]
    702: ("一二。", None),

    # 703 [Chi] caps=[8]
    703: ("唧，不去。", None),

    # 704 [Chi] caps=[12]
    704: ("内裤、内裤、内裤。", None),

    # 705 [Sumomo] caps=[11]
    705: ("请在那里左转！", None),

    # 706 [Chi] caps=[11]
    706: ("请在那里左转！", None),

    # 707 [Chi] caps=[6]
    707: ("该怎么办……", None),

    # 708 [Chi] caps=[6]
    708: ("唧，去。", None),

    # 709 [Chi] caps=[8]
    709: ("唧，不去。", None),

    # 710 [Hideki] caps=[7]
    710: ("该不会…唧…", None),

    # 711 [Ms. Shimizu] caps=[6]
    711: ("怎么啦？", None),

    # 712 [Hideki] caps=[13]
    712: ("总有种不祥的预感……欸？", None),

    # 713 [Ms. Shimizu] caps=[15]
    713: ("既然站起来了就从２１页读起。", None),

    # 714 [Hideki] caps=[3]
    714: ("是……", None),

    # 715 [Chi] caps=[16]
    715: ("内裤、内裤、内裤、内裤。", None),

    # 716 [Sumomo] caps=[16]
    716: ("好嘞——下一个路口向右转——！", None),

    # 717 [Chi] caps=[16]
    717: ("好嘞——下一个路口向右转——！", None),

    # 718 [Chi] caps=[6]
    718: ("该怎么办……", None),

    # 719 [Chi] caps=[6]
    719: ("唧，去。", None),

    # 720 [Chi] caps=[8]
    720: ("唧，不去。", None),

    # 721 [Chi] caps=[12]
    721: ("内裤、内裤、内裤。", None),

    # 722 [Sumomo] caps=[15]
    722: ("前方直行３０米咯——！", None),

    # 723 [Chi] caps=[15]
    723: ("前方直行３０米咯——！", None),

    # 724 [Chi] caps=[6]
    724: ("该怎么办……", None),

    # 725 [Chi] caps=[6]
    725: ("唧，去。", None),

    # 726 [Chi] caps=[8]
    726: ("唧，不去。", None),

    # 727 [Chi] caps=[4]
    727: ("内裤。", None),

    # 728 [Sumomo] caps=[5]
    728: ("一二。", None),

    # 729 [Chi] caps=[4]
    729: ("内裤。", None),

    # 730 [Sumomo] caps=[5]
    730: ("一二。", None),

    # 731 [Sumomo] caps=[14, 15, 13]
    731: ("警告——！偏离导航路线了。\n请尽快回到正确的路线上来。\n正在重新规划修正路线——。", None),

    # 732 [Chi] caps=[4]
    732: ("内裤。", None),

    # 733 [Sumomo] caps=[3, 14, 5]
    733: ("好，\n打起精神重新出发吧——！\n向后转！", None),

    # 734 [Hideki] caps=[8]
    734: ("豁出去了！冲啊！", None),

    # 735 [Hideki] caps=[5]
    735: ("那个！", None),

    # 736 [Hideki] caps=[7]
    736: ("内、内内内内……", "内、内内内内…"),

    # 737 [Hideki] caps=[9]
    737: ("请给我内裤！！！", None),

    # 738 [Hideki] caps=[9]
    738: ("啊啊啊啊啊啊啊！！", None),

    # 739 [Chi] caps=[8]
    739: ("欢迎回家。", None),

    # 740 [Hideki] caps=[9, 12, 13]
    740: ("被当成变态了！\n那个内衣店的大姐，\n绝对把当成变态了啊——！", "被当成变态了！\n那个内衣店的大姐，\n绝对当我是变态啊！"),

    # 741 [Hideki] caps=[13, 16]
    741: ("仔细想想，内裤这种东西\n在便利店就能买到啊啊啊！", None),

    # 742 [None] caps=[7, 15, 9]
    742: ("我这个大笨蛋——！\n全怪内裤、全怪内裤害的，\n我现在变成大变态啦——！", "我这个大笨蛋！\n全怪内裤、全怪内裤害的，\n我成大变态啦！"),

    # 743 [Chi] caps=[6]
    743: ("变态……？", None),

    # 744 [None] caps=[6]
    744: ("，变态！", None),

    # 745 [None] caps=[10]
    745: ("变态、变态。", None),

    # 746 [Chi] caps=[6]
    746: ("，变态。", None),

    # 747 [Hideki] caps=[9]
    747: ("才、才不是呢！唧！", None),

    # 748 [Chi] caps=[10]
    748: ("变态、变态。", None),

    # 749 [Hideki] caps=[10]
    749: ("啊啊啊啊啊啊啊！！", None),

    # 750 [Hideki] caps=[14, 4, 15]
    750: ("搬来之后，日比谷太太很温柔，\n真美。\n预备校开课了，也交到了朋友。", None),

    # 751 [None] caps=[16]
    751: ("而且还走运捡到了人形电脑。", None),

    # 752 [Hideki] caps=[14, 12]
    752: ("本以为是顺风顺水的东京生活，\n可还有个致命的大问题。", None),

    # 753 [None] caps=[8, 17]
    753: ("钱啊！Ｍｏｎｅｙ！\n惨了，还没定下打工的地方啊！", "是钱！钞票啊！\n惨了，还没定下打工的地方啊！"),

    # 754 [Hideki] caps=[16, 17]
    754: ("再这样下去的话，可就要完蛋啦。\n无论如何都得赶快决定下来……", None),

    # 755 [Hideki] caps=[9, 14]
    755: ("目标是每月赚十万。\n最好离公寓近一点。", None),

    # 756 [Hideki] caps=[16]
    756: ("今天之内，必须把打工搞定！", None),

    # 757 [Hideki] caps=[10, 4, 14]
    757: ("为了摆脱贫穷生活。\n还有，\n为了美好的人形电脑生活！", None),

    # 758 [Hideki] caps=[11]
    758: ("我要拼命加油啦！！", None),

    # 759 [Hidden/Unknown] caps=[6]
    759: ("妈妈——", None),

    # 760 [Hidden/Unknown] caps=[0, 12]
    760: ("\n别看，快装不认识。", None),

    # 761 [Hideki] caps=[13, 8]
    761: ("总之，先从看起来有希望的\n地方碰碰运气吧……", "总之，先从看起来有希望的\n地方碰碰运气吧…"),

    # 762 [Hideki] caps=[12, 9]
    762: ("就这么走过去行吗……\n一直直走看看？", None),

    # 763 [Hideki] caps=[6]
    763: ("该怎么办……", None),

    # 764 [Hideki] caps=[10]
    764: ("好，去看看吧。", None),

    # 765 [Hideki] caps=[12]
    765: ("不，换个方向吧。", None),

    # 766 [Hideki] caps=[17, 14]
    766: ("沿着这条路走是平时的公交站。\n还是往西板桥车站方向去看看？", None),

    # 767 [Hideki] caps=[6]
    767: ("该怎么办……", None),

    # 768 [Hideki] caps=[10]
    768: ("好，去看看吧。", None),

    # 769 [Hideki] caps=[14]
    769: ("不，还是去坐公交车吧。", None),

    # 770 [Hideki] caps=[3]
    770: ("好！", None),

    # 771 [Hideki] caps=[15]
    771: ("先在这附近到处问问看吧。", None),

    # 772 [Hideki] caps=[6]
    772: ("该怎么办……", None),

    # 773 [Hideki] caps=[10]
    773: ("好，去看看吧。", None),

    # 774 [Hideki] caps=[12]
    774: ("不，还是算了吧。", None),

    # 775 [Hideki] caps=[9, 13, 8]
    775: ("请问有人在吗——？\n那个，听说你们在招兼职，\n所以想来问问……", None),

    # 776 [Hidden/Unknown] caps=[6, 11]
    776: ("啊抱歉啊，\n我们已经招满人了哦。", None),

    # 777 [Hideki] caps=[3, 15]
    777: ("唔，\n果然没那么容易定下来啊……", None),

    # 778 [Hideki] caps=[13]
    778: ("往商业街那边去找找看吧。", None),

    # 779 [Hideki] caps=[7]
    779: ("该怎么办好呢……", "该怎么办好呢…"),

    # 780 [Hideki] caps=[10]
    780: ("好，去看看吧。", None),

    # 781 [Hideki] caps=[12]
    781: ("不，还是算了吧。", None),

    # 782 [Hideki] caps=[16]
    782: ("好！就在这附近四处问问看吧。", None),

    # 783 [Hideki] caps=[9]
    783: ("不好意思，有人吗——", "请问有人在吗——"),

    # 784 [Store Clerk] caps=[9]
    784: ("欢迎光临！", None),

    # 785 [Hideki] caps=[13, 8]
    785: ("那个，听说你们在招兼职，\n所以想来问问……", None),

    # 786 [Store Clerk] caps=[9, 11]
    786: ("啊——真是不好意思，\n我们名额已经招满了。", "真是不好意思，\n我们名额已经招满了。"),

    # 787 [Hideki] caps=[8]
    787: ("这样啊……", None),

    # 788 [Store Clerk] caps=[5]
    788: ("抱歉啦。", None),

    # 789 [Hideki] caps=[14]
    789: ("不、没关系，我去别处看看。", None),

    # 790 [Hideki] caps=[4]
    790: ("不算啥！", None),

    # 791 [Hideki] caps=[13]
    791: ("就这么继续笔直走吧。", None),

    # 792 [Hideki] caps=[6]
    792: ("该怎么办……", None),

    # 793 [Hideki] caps=[10]
    793: ("好，去看看吧。", None),

    # 794 [Hideki] caps=[12]
    794: ("不，还是算了吧。", None),

    # 795 [Hideki] caps=[11]
    795: ("我什么活都能干的！", None),

    # 796 [Hidden/Unknown] caps=[13, 9, 8]
    796: ("打工？哎呀，好可爱的小哥。\n嗯，可以哦。\n雇下你也无所谓啦。", "打工？哎呀，好可爱的小哥。\n嗯，可以哦。\n雇下你也无所谓。"),

    # 797 [Hideki] caps=[13]
    797: ("额，不，我走错店啦——！", None),

    # 798 [Hideki] caps=[10]
    798: ("呜呜……找工作真难啊……", "呜……找工作真难啊…"),

    # 799 [Hideki] caps=[13]
    799: ("往前面左拐去碰碰运气吧。", None),

    # 800 [Hideki] caps=[6]
    800: ("该怎么办……", None),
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
