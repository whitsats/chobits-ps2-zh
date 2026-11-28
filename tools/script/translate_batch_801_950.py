"""Translate batch 801 to 950 (150 lines): Job hunting rejections, Yumi water spill, Izakaya misunderstanding."""

import json
from pathlib import Path

TRANSLATIONS = {
    # 801 [Hideki] caps=[10]
    801: ("好，去看看吧。", None),

    # 802 [Hideki] caps=[12]
    802: ("不，还是算了吧。", None),

    # 803 [Hideki] caps=[7]
    803: ("哦，是这里啊。", None),

    # 804 [Hideki] caps=[13]
    804: ("我对自己的体力很有自信。", None),

    # 805 [Hidden/Unknown] caps=[7, 12, 8]
    805: ("是学生吗？\n我们店里只招全职员工，\n真是不好意思啦。", None),

    # 806 [None] caps=[4]
    806: ("抱歉啦。", None),

    # 807 [Hideki] caps=[3, 15]
    807: ("唔，\n果然没那么容易定下来啊……", None),

    # 808 [Hideki] caps=[11]
    808: ("好，继续笔直走吧。", None),

    # 809 [Hideki] caps=[6]
    809: ("该怎么办……", None),

    # 810 [Hideki] caps=[10]
    810: ("好，去看看吧。", None),

    # 811 [Hideki] caps=[12]
    811: ("不，还是算了吧。", None),

    # 812 [Hideki] caps=[15, 11]
    812: ("打扰了——我是看了招聘\n广告才找过来的——！", None),

    # 813 [Hidden/Unknown] caps=[12, 9]
    813: ("那个……我们这里是卖\n女性内衣的店铺哦……", "那个……我们这里是卖\n女性内衣的店铺哦…"),

    # 814 [Hideki] caps=[13]
    814: ("额，不，我走错店啦——！", None),

    # 815 [Hideki] caps=[9, 13, 8]
    815: ("请问有人在吗——？\n那个，听说你们在招兼职，\n所以想来问问……", None),

    # 816 [Store Clerk] caps=[11, 10]
    816: ("招聘已经结束了。\n实在非常抱歉。", None),

    # 817 [Hideki] caps=[14]
    817: ("不、没关系，我去别处看看。", None),

    # 818 [Store Clerk] caps=[3, 17, 14]
    818: ("那个。\n我们现在正好在派发免费试用品，\n如果不嫌弃的话请收下吧。", None),

    # 819 [Hideki] caps=[7]
    819: ("得到了洗涤剂。", None),

    # 820 [Hideki] caps=[8]
    820: ("得到了洗澡木盆。", None),

    # 821 [Hideki] caps=[1]
    821: ("…", None),

    # 822 [Hideki] caps=[13]
    822: ("往商业街那边去找找看吧。", None),

    # 823 [Hideki] caps=[6]
    823: ("该怎么办……", None),

    # 824 [Hideki] caps=[10]
    824: ("好，去看看吧。", None),

    # 825 [Hideki] caps=[12]
    825: ("不，还是算了吧。", None),

    # 826 [Hideki] caps=[16, 4]
    826: ("怎么又走回车站附近来了啊……\n往回走吧…", "怎么又走回车站附近来了啊……\n回吧。"),

    # 827 [Hideki] caps=[16]
    827: ("呼哧呼哧，刚才太难为情了——", None),

    # 828 [Hideki] caps=[7, 10]
    828: ("嗯，是公交站。\n坐公交车试试看吧。", None),

    # 829 [Hideki] caps=[6]
    829: ("该怎么办……", None),

    # 830 [Hideki] caps=[10]
    830: ("好，去看看吧。", None),

    # 831 [Hideki] caps=[12]
    831: ("不，还是算了吧。", None),

    # 832 [Hideki] caps=[12, 14]
    832: ("到处都找不到啊。\n不过，还是再四处找找看吧。", None),

    # 833 [Hideki] caps=[4, 15]
    833: ("唉——\n居然已经这么晚了啊。", None),

    # 834 [Hideki] caps=[13, 9]
    834: ("世道果然很艰难啊。\n这就是所谓不景气吗…", "世道果然很艰难啊。\n这就是不景气吗…"),

    # 835 [Hideki] caps=[3, 14, 12]
    835: ("唉……\n但……要是就这么两手空空，\n来东京可就毫无意义了啊……", "唉……\n但……要是就这么两手空空，\n来东京可就毫无意义了啊…"),

    # 836 [None] caps=[11, 17]
    836: ("不赶紧找份工作的话，\n别说买电脑零件了甚至要饿肚子。", None),

    # 837 [Hideki] caps=[8, 10, 10]
    837: ("不行，绝对不行！\n总之事到如今，\n我可没资格挑三拣四了。", "不行，绝对不行！\n总之事到如今，\n我可没资格挑三拣四。"),

    # 838 [Hideki] caps=[16, 13]
    838: ("就算离得远、不管是多苦的工作，\n明天我都一定要把它找出来！", None),

    # 839 [Hidden/Unknown] caps=[13]
    839: ("那么，沿着这里往下走走看吧。", "沿着这里往下走走看吧。"),

    # 840 [Hideki] caps=[6]
    840: ("该怎么办……", None),

    # 841 [Hideki] caps=[10]
    841: ("好，去看看吧。", None),

    # 842 [Hideki] caps=[12]
    842: ("不，还是算了吧。", None),

    # 843 [Hideki] caps=[7, 10]
    843: ("嗯，是公交站。\n坐公交车试试看吧。", None),

    # 844 [Hideki] caps=[9, 10]
    844: ("到达东板桥了。\n就在这附近找找看吧。", None),

    # 845 [Hideki] caps=[12]
    845: ("从车站前开始找起吧。", None),

    # 846 [Hideki] caps=[6]
    846: ("该怎么办……", None),

    # 847 [Hideki] caps=[10]
    847: ("好，去看看吧。", None),

    # 848 [Hideki] caps=[12]
    848: ("不，还是算了吧。", None),

    # 849 [Hidden/Unknown] caps=[7, 12, 8]
    849: ("是学生吗？\n我们店里只招全职员工，\n真是不好意思啦。", None),

    # 850 [None] caps=[4]
    850: ("抱歉啦。", None),

    # 851 [Hideki] caps=[3, 15]
    851: ("唔，\n果然没那么容易定下来啊……", None),

    # 852 [Hideki] caps=[16]
    852: ("再在这附近周围到处问问看吧。", None),

    # 853 [Hideki] caps=[6]
    853: ("该怎么办……", None),

    # 854 [Hideki] caps=[10]
    854: ("好，去看看吧。", None),

    # 855 [Hideki] caps=[12]
    855: ("不，还是算了吧。", None),

    # 856 [Hideki] caps=[13]
    856: ("不管多辛苦我都愿意做！", None),

    # 857 [Hidden/Unknown] caps=[16]
    857: ("我们店里只要女孩子哦。", None),

    # 858 [Hideki] caps=[10]
    858: ("呜……找工作真难啊…", None),

    # 859 [Hideki] caps=[16]
    859: ("再在这附近周围到处问问看吧。", None),

    # 860 [Hideki] caps=[6]
    860: ("该怎么办……", None),

    # 861 [Hideki] caps=[10]
    861: ("好，去看看吧。", None),

    # 862 [Hideki] caps=[12]
    862: ("不，还是算了吧。", None),

    # 863 [Hideki] caps=[9]
    863: ("请问有人在吗——", None),

    # 864 [Store Clerk] caps=[7]
    864: ("欢迎光临！", None),

    # 865 [Hideki] caps=[13, 8]
    865: ("那个，听说你们在招兼职，\n所以想来问问……", None),

    # 866 [Store Clerk] caps=[9, 11]
    866: ("真是不好意思，\n我们名额已经招满了。", None),

    # 867 [Hideki] caps=[8]
    867: ("这样啊……", None),

    # 868 [Store Clerk] caps=[5]
    868: ("抱歉啦。", None),

    # 869 [Hideki] caps=[14]
    869: ("不、没关系，我去别处看看。", None),

    # 870 [Store Clerk] caps=[6, 12]
    870: ("啊，对了。\n虽然算不上赔礼道歉，", None),

    # 871 [None] caps=[16]
    871: ("要是不介意的话，把这个带走吧。", None),

    # 872 [Hideki] caps=[8]
    872: ("得到了毛巾。", None),

    # 873 [Hideki] caps=[15]
    873: ("不知为何，得到了盒装抽纸。", None),

    # 874 [Hideki] caps=[11]
    874: ("沿着河边去碰碰运气吧。", None),

    # 875 [Hideki] caps=[6]
    875: ("该怎么办……", None),

    # 876 [Hideki] caps=[10]
    876: ("好，去看看吧。", None),

    # 877 [Hideki] caps=[12]
    877: ("不，还是算了吧。", None),

    # 878 [Hideki] caps=[7, 15, 11]
    878: ("哦，是这里啊。\n打扰了——我是看了招聘\n广告才找过来的——！", None),

    # 879 [Store Clerk] caps=[6, 11]
    879: ("啊抱歉啊，\n我们已经招满人了哦。", None),

    # 880 [Hideki] caps=[15, 11]
    880: ("打扰了——我是看了招聘\n广告才找过来的——！", None),

    # 881 [Hidden/Unknown] caps=[12, 9]
    881: ("那个……我们这里是卖\n女性内衣的店铺哦……", "那个……我们这里是卖\n女性内衣的店铺哦…"),

    # 882 [Hideki] caps=[13]
    882: ("额，不，我走错店啦——！", None),

    # 883 [Hideki] caps=[13]
    883: ("我对自己的体力很有自信。", None),

    # 884 [Hidden/Unknown] caps=[7, 12, 8]
    884: ("是学生吗？\n我们店里只招全职员工，\n真是不好意思啦。", None),

    # 885 [None] caps=[4]
    885: ("抱歉啦。", None),

    # 886 [Hideki] caps=[15, 11, 11]
    886: ("打扰了——我是看了招聘\n广告才找过来的——！\n等等，这不是稔君家嘛！", None),

    # 887 [Hideki] caps=[4]
    887: ("回去吧。", None),

    # 888 [Hideki] caps=[13]
    888: ("再怎么想也不可能是这里吧。", None),

    # 889 [Hideki] caps=[4]
    889: ("回去吧。", None),

    # 890 [Hideki] caps=[13]
    890: ("呜……虽然工资好像挺高……", None),

    # 891 [Hideki] caps=[4]
    891: ("回去吧。", None),

    # 892 [Hideki] caps=[13]
    892: ("再怎么想也不可能是这里吧。", None),

    # 893 [Hideki] caps=[4]
    893: ("回去吧。", None),

    # 894 [Hideki] caps=[9]
    894: ("欸？怎么凉凉的…", None),

    # 895 [Yumi] caps=[12]
    895: ("啊、那个……真对不起！", None),

    # 896 [Hideki] caps=[9, 11]
    896: ("啊、没、其实不用那么\n放在心上啦……", "其实不用那么\n放在心上啦……"),

    # 897 [Yumi] caps=[4, 10, 12]
    897: ("不行……\n绝对不能就这么算了！\n我真是太粗心大意了。", None),

    # 898 [Yumi] caps=[3]
    898: ("来……", None),

    # 899 [Hideki] caps=[12]
    899: ("欸…（手…被牵住了…）", None),

    # 900 [Yumi] caps=[9, 10]
    900: ("真的非常对不起。\n请跟我往这边来！", None),

    # 901 [Hideki] caps=[3]
    901: ("欸？", None),

    # 902 [Yumi] caps=[5]
    902: ("快点快点。", None),

    # 903 [Hideki] caps=[8]
    903: ("等等、等一下……", None),

    # 904 [Yumi] caps=[15, 13]
    904: ("不好意思，这是我们店里的制服，\n总之请您先换上吧。", None),

    # 905 [Hideki] caps=[3]
    905: ("啊……", None),

    # 906 [Yumi] caps=[11, 7]
    906: ("您的裤子，我这就送去\n干洗店清洗。", None),

    # 907 [Hideki] caps=[13]
    907: ("不用，没必要做到那种程度……", "不用，没必要做到那程度…"),

    # 908 [Yumi] caps=[11, 8, 16]
    908: ("那我用熨斗来烘干！\n在这之前，\n请您在这里稍等一下！", None),

    # 909 [Hideki] caps=[9]
    909: ("啊、不……真的不用。", "啊、不…真的不用。"),

    # 910 [Yumi] caps=[7]
    910: ("马上就好的！", None),

    # 911 [Hideki] caps=[4]
    911: ("…那个…", None),

    # 912 [Hideki] caps=[7, 13]
    912: ("真头疼啊……\n不过真是个可爱的女孩啊…", None),

    # 913 [Hideki] caps=[12]
    913: ("手、软乎乎的……", None),

    # 914 [Hideki] caps=[12, 17, 8]
    914: ("（难道说，从初次相遇的\n　那一天起，恋爱的花朵就此绽放\n　开来了吗～）", None),

    # 915 [Yumi] caps=[6]
    915: ("本须和同学……", "本须和君…"),

    # 916 [Hideki] caps=[11, 13]
    916: ("呃、那个……叫什么来着，\n刚才应该问一下名字的呢。", "呃那个…叫什么来着，\n刚才应该问一下名字的呢。"),

    # 917 [Hidden/Unknown] caps=[13]
    917: ("喂——！里面有没有人在啊？", None),

    # 918 [Hideki] caps=[6]
    918: ("嗯？怎么了？", None),

    # 919 [Hidden/Unknown] caps=[15, 8]
    919: ("裕美——！有点事情想请你\n来帮一下忙！", None),

    # 920 [None] caps=[7, 11]
    920: ("真是倒霉，\n啊啊忙死了，真是的……", None),

    # 921 [Hideki] caps=[14]
    921: ("嗯——，过去看看情况吧。", None),

    # 922 [Hideki] caps=[7, 8]
    922: ("打扰了——\n嘿…是居酒屋…", None),

    # 923 [Hideki] caps=[2]
    923: ("嗯？", None),

    # 924 [Hideki] caps=[10, 10]
    924: ("是电脑啊。哇——。\n真是无所不能啊——。", None),

    # 925 [Hideki] caps=[10, 12]
    925: ("唧以后不知道\n也能做到这程度吗。", None),

    # 926 [Hideki] caps=[14, 14]
    926: ("啊，那个我是被水泼湿了，\n绝对不是什么可疑人物……", None),

    # 927 [None] caps=[14, 5]
    927: ("那个，我在这等熨裤子，\n听到有人喊……", "那个，我在这等熨裤子，\n听到声音…"),

    # 928 [Hideki] caps=[10, 4]
    928: ("欸？啊，这身制服吗……\n嘿嘿……", "欸？啊这身制服吗…\n嘿嘿……"),

    # 929 [Hidden/Unknown] caps=[11, 14]
    929: ("哎呀，这不是在嘛。\n店里忙成这样你跑哪去啦——。", None),

    # 930 [None] caps=[7, 11]
    930: ("再不搞快点的话，\n可就赶不上开门营业了哦！", "再不快点的话，\n可赶不上开门营业了哦！"),

    # 931 [Hideki] caps=[5]
    931: ("啊、是吗？", None),

    # 932 [Hidden/Unknown] caps=[6, 13, 11]
    932: ("总之，\n能帮忙做下准备工作吗？\n先把桌子擦擦。", None),

    # 933 [Mr. Omura] caps=[9]
    933: ("哟，准备妥当了吗？", None),

    # 934 [Hidden/Unknown] caps=[10]
    934: ("差不多了。店长！", None),

    # 935 [Mr. Omura] caps=[13, 2]
    935: ("今天一天也拜托各位咯。\n嗯？", None),

    # 936 [Hidden/Unknown] caps=[8, 8]
    936: ("啊，那个新来的小伙子\n干活很卖力呢！", "那个新来的小伙\n干活很卖力呢！"),

    # 937 [Hideki] caps=[12]
    937: ("啊？在！有什么吩咐！", None),

    # 938 [Mr. Omura] caps=[4]
    938: ("你……哪位？", "你是？"),

    # 939 [Yumi] caps=[15, 11]
    939: ("啊——原来您在这边店里呀。\n害我到处找呢——。", None),

    # 940 [Mr. Omura] caps=[4]
    940: ("裕美……", None),

    # 941 [Yumi] caps=[11]
    941: ("怎么啦？爸爸。", None),

    # 942 [Hideki] caps=[4]
    942: ("那个——", None),

    # 943 [Mr. Omura] caps=[9, 12, 15]
    943: ("哎呀——真是不好意思。\n我们店里的员工好像把你\n当成了新来的兼职工了……", "真是不好意思。\n我们店里的员工好像把你\n当成了新来的兼职工了……"),

    # 944 [Mr. Omura] caps=[6]
    944: ("额、那个。", None),

    # 945 [Hideki] caps=[6]
    945: ("我叫本须和。", None),

    # 946 [Mr. Omura] caps=[5, 11]
    946: ("本须和同学。\n啊、不，实在对不住。", "本须和君。\n啊、不，实在对不住。"),

    # 947 [Yumi] caps=[12, 9]
    947: ("我也把水泼到您身上了，\n真是太对不起了。", None),

    # 948 [Hideki] caps=[9, 12]
    948: ("啊、不——哪里的话。\n我完全没有放在心上……", "啊、哪里的话。\n我完全没有放在心上……"),

    # 949 [Hideki] caps=[14, 12]
    949: ("我刚才也是因为找打工的事\n有些心不在焉走神了……", None),

    # 950 [Mr. Omura] caps=[10]
    950: ("这样啊，谢谢你。", None),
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
