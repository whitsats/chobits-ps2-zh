"""Translate batch 951 to 1050 (100 lines): Izakaya hiring, Yumi resume instruction, E-cup teasing, Chi welcoming."""

import json
from pathlib import Path

TRANSLATIONS = {
    # 951 [Mr. Omura] caps=[11]
    951: ("说来你是学生吗？", None),

    # 952 [Hideki] caps=[8, 9]
    952: ("额、嗯算是吧…\n不过是预备校生…", None),

    # 953 [Mr. Omura] caps=[13]
    953: ("所以正在找打工是吧。", None),

    # 954 [Hideki] caps=[5, 9]
    954: ("啊、嗯…\n确实是这样…", None),

    # 955 [None] caps=[6, 12]
    955: ("可找了好久，\n一直都找不太到合适的。", None),

    # 956 [Mr. Omura] caps=[9, 10]
    956: ("哼嗯……既然这样……\n你身上穿的那套制服。", "哼嗯…既然这样…\n你身上穿的那套制服。"),

    # 957 [None] caps=[12, 9]
    957: ("要不要考虑暂时就这么\n继续穿下去呢？", None),

    # 958 [Hideki] caps=[2]
    958: ("欸？", None),

    # 959 [Mr. Omura] caps=[8, 9, 9]
    959: ("我说的是，\n要不要直接来我这打工？\n这个意思啦……", "我说的是，\n要不要来这打工？\n这个意思啦……"),

    # 960 [Hideki] caps=[3, 8]
    960: ("欸！\n真的可以吗？！", None),

    # 961 [Mr. Omura] caps=[11, 14]
    961: ("其实是一个打工的孩子\n刚好刚辞职不干了呢。", None),

    # 962 [None] caps=[10, 13, 16]
    962: ("虽然读高中的女儿裕美\n也过来帮忙店里打理，\n但人手无论如何还是远远不够呢……", None),

    # 963 [Hideki] caps=[3]
    963: ("一定！", None),

    # 964 [Hideki] caps=[15, 6, 14]
    964: ("我总之无论如何都要赶紧赚钱\n才行……\n倒不如说我才该拜托您雇我呢！", None),

    # 965 [Mr. Omura] caps=[15, 5, 13]
    965: ("那咱们俩可算赶上好时机了呢。\n就是这么回事啦。\n今后就拜托你多关照咯！", "那咱们俩可算赶上好时机了呢。\n就这么定啦\n今后就拜托你多关照咯！"),

    # 966 [Hideki] caps=[6]
    966: ("非常乐意！", None),

    # 967 [Mr. Omura] caps=[16]
    967: ("嘿——这么快就记住店名啦。", None),

    # 968 [Hideki] caps=[3]
    968: ("…啊？", None),

    # 969 [Yumi] caps=[17, 8]
    969: ("这家店的名字就叫「乐意轩居酒屋」\n呢！", None),

    # 970 [Hideki] caps=[7]
    970: ("…是这样啊。", None),

    # 971 [Hidden/Unknown] caps=[11]
    971: ("店长，麻烦来一下。", None),

    # 972 [Mr. Omura] caps=[6]
    972: ("哦，马上来。", None),

    # 973 [None] caps=[5, 14, 13]
    973: ("啊对了，\n形式上能交一份简历过来吗？\n没啥，走个规矩流程而已。", None),

    # 974 [Hideki] caps=[3]
    974: ("好！", None),

    # 975 [Yumi] caps=[13, 7, 16]
    975: ("啊，重新自我介绍一下。\n我叫大村裕美。\n今后还请前辈多多关照哦！", None),

    # 976 [None] caps=[4]
    976: ("…嗯？！", None),

    # 977 [Hideki] caps=[14, 6, 16]
    977: ("（太好了！终于找到打工了！\n太棒啦！\n　这样总算能生活下去了。）", None),

    # 978 [Hideki] caps=[15, 9]
    978: ("（电脑生活也能够充实起来啦——）\n高兴起来吧，唧！！", "（电脑生活也充实起来啦——）\n高兴起来吧，唧！！"),

    # 979 [Yumi] caps=[3]
    979: ("唧？", None),

    # 980 [Hideki] caps=[13, 6]
    980: ("欸？啊，是我家那台电脑的\n名字啦。", None),

    # 981 [Yumi] caps=[4, 13]
    981: ("嘿——，\n前辈也拥有人形电脑吗？", None),

    # 982 [Hideki] caps=[12]
    982: ("嗯…虽然是捡来的。", None),

    # 983 [Yumi] caps=[9]
    983: ("欸？在哪捡到的呀？", None),

    # 984 [Hideki] caps=[6]
    984: ("垃圾堆里。", None),

    # 985 [Yumi] caps=[13]
    985: ("大概是比较旧的型号吧——。", None),

    # 986 [Hideki] caps=[15]
    986: ("这个嘛，其实我也不太清楚。", None),

    # 987 [Hideki] caps=[14, 6]
    987: ("说起来，店里也配有人形电脑\n呢。", None),

    # 988 [Yumi] caps=[3]
    988: ("是呀。", None),

    # 989 [Hideki] caps=[9]
    989: ("那个，大村同学……", None),

    # 990 [Yumi] caps=[13]
    990: ("啊，请直接叫我裕美就好啦。", None),

    # 991 [Hideki] caps=[11, 12]
    991: ("啊、嗯裕美……姑娘。\n也、拥有电脑吗？", None),

    # 992 [Yumi] caps=[11]
    992: ("有啊，我用的是这个。", None),

    # 993 [Hideki] caps=[14]
    993: ("欸？这是什么？这也是电脑？", None),

    # 994 [Yumi] caps=[15, 10, 10]
    994: ("是呀，这是便携型电脑哦。\n平时处理些小事的话，\n用这个就完全足够了。", None),

    # 995 [None] caps=[11, 11, 11]
    995: ("既能收发各种邮件，\n又能存计算器和简易文件，\n放里面真的很方便呢。", "既能收发各种邮件，\n能存简易文件和工具，\n放里面真的很方便呢。"),

    # 996 [None] caps=[13, 10]
    996: ("啊，说起来我的个人简历\n也保存在这里面呢。", None),

    # 997 [Hideki] caps=[4]
    997: ("啊！！", None),

    # 998 [Yumi] caps=[3]
    998: ("欸？！", None),

    # 999 [Hideki] caps=[12, 8]
    999: ("说起来，我还从没写过\n求职简历呢……", None),

    # 1000 [Yumi] caps=[4]
    1000: ("诶嘿。", None),

    # 1001 [Hideki] caps=[5]
    1001: ("啊、不是。", None),

    # 1002 [None] caps=[12, 10, 12]
    1002: ("虽然在家里经常帮忙干农活，\n但去外面打工，\n仔细想想这还是头一回……", "虽然在家里帮干农活，\n但去外面打工，\n仔细想想这还是头一回……"),

    # 1003 [Yumi] caps=[6, 17]
    1003: ("这样啊。\n不嫌弃的话要不要我来教前辈写？", None),

    # 1004 [Hideki] caps=[3, 15]
    1004: ("真的？\n太感谢了，那就拜托你教我吧。", None),

    # 1005 [Yumi] caps=[6]
    1005: ("乐意效劳！", None),

    # 1006 [Yumi] caps=[7]
    1006: ("听明白了吗？", None),

    # 1007 [Hideki] caps=[5]
    1007: ("嗯、嗯……", None),

    # 1008 [Yumi] caps=[10, 8]
    1008: ("诶——原来前辈的老家是\n北海道的牧场啊。", "原来前辈的老家是\n北海道的牧场啊。"),

    # 1009 [Hideki] caps=[14, 7]
    1009: ("嘛、也就只是占地面积大而已，\n没啥特别的啦。", None),

    # 1010 [Yumi] caps=[13]
    1010: ("啊，对的。那一栏填学历。", None),

    # 1011 [None] caps=[10]
    1011: ("好啦，大功告成咯。", None),

    # 1012 [Hideki] caps=[16, 6]
    1012: ("多谢啦。多亏了裕美的细心指导，\n帮大忙了。", None),

    # 1013 [Yumi] caps=[14, 7]
    1013: ("哪里哪里，举手之劳而已啦。\n本须和前辈！", None),

    # 1014 [Hideki] caps=[3]
    1014: ("前辈？", None),

    # 1015 [Yumi] caps=[9]
    1015: ("对！本须和前辈！", None),

    # 1016 [Hideki] caps=[11]
    1016: ("为什么我是前辈啊？", None),

    # 1017 [Yumi] caps=[11, 10, 14]
    1017: ("怎么说呢，毕竟年龄更大，\n算是人生阅历的前辈嘛……\n所以当然是本须和前辈啦！", "怎么说呢毕竟年长，\n是人生前辈嘛…\n所以当然是本须和前辈啦！"),

    # 1018 [Hideki] caps=[16, 5]
    1018: ("既然裕美都这么说了的话……\n那就这样吧", None),

    # 1019 [Hideki] caps=[15]
    1019: ("（现、现在的女孩子发育真好…）", None),

    # 1020 [Yumi] caps=[9]
    1020: ("人家可是Ｅ罩杯哦。", None),

    # 1021 [Hideki] caps=[11, 5, 14]
    1021: ("欸、欸！怎么突然提！\n这种事情！\n难道我刚才不小心说出声了？", None),

    # 1022 [Yumi] caps=[9]
    1022: ("因为前辈刚才在看嘛。", "因为前辈刚才在看。"),

    # 1023 [Hideki] caps=[11, 11, 8]
    1023: ("才没有！我并没有带着——\n什么邪念偷偷看你啦，\n并不是那种意思，", "才没！我并没带着——\n什么邪念偷偷看你啦，\n并不是那种意思，"),

    # 1024 [Hideki] caps=[3]
    1024: ("那个…", None),

    # 1025 [Yumi] caps=[5]
    1025: ("完全没有？", None),

    # 1026 [Hideki] caps=[2]
    1026: ("呃…", None),

    # 1027 [Yumi] caps=[3]
    1027: ("完全？", None),

    # 1028 [Hideki] caps=[11, 11]
    1028: ("不是！要是说完全没有，\n那确实有点撒谎啦。", None),

    # 1029 [Hideki] caps=[15]
    1029: ("可我也不是真有那种意图……", None),

    # 1030 [Hideki] caps=[15]
    1030: ("嗯？我到底有什么意图啊！！", None),

    # 1031 [Hideki] caps=[15, 8]
    1031: ("啊——！搞得我自己也完全\n稀里糊涂啦——！！", "啊——！搞得我自己也完全\n稀里糊涂啦！！"),

    # 1032 [Yumi] caps=[7]
    1032: ("前辈真可爱～", None),

    # 1033 [Hideki] caps=[8]
    1033: ("非、非常乐意……", None),

    # 1034 [Hideki] caps=[9, 12]
    1034: ("难道说我刚才被那姑娘\n给狠狠戏弄了一番吗。", "难道我被那姑娘\n给狠狠戏弄了一番吗。"),

    # 1035 [Hideki] caps=[6, 10, 11]
    1035: ("嘛算了。\n反正兼职也找到了，\n而且裕美确实挺可爱的。", None),

    # 1036 [Chi] caps=[3]
    1036: ("唧！", None),

    # 1037 [Hideki] caps=[7, 11]
    1037: ("呜哇、慢点慢点，\n就那么值得高兴吗？", "慢点慢点，\n就那么值得高兴吗？"),

    # 1038 [Chi] caps=[9]
    1038: ("路上请慢走。", None),

    # 1039 [Hideki] caps=[9, 16]
    1039: ("哈哈，不对哦唧。\n那是出门离开的时候说的问候啦。", None),

    # 1040 [None] caps=[7, 11]
    1040: ("这种时候，\n要说「欢迎回来」才对。", None),

    # 1041 [Chi] caps=[10, 8]
    1041: ("欢…迎…回来？\n欢迎回来。", None),

    # 1042 [Hideki] caps=[11]
    1042: ("没错，唧。回答得真好。", None),

    # 1043 [Chi] caps=[10]
    1043: ("【欢迎回来】。", None),

    # 1044 [Hideki] caps=[10, 6, 16]
    1044: ("果然真的很可爱呢。\n高兴吧，唧。\n今天我终于把打工给定下来啦。", None),

    # 1045 [Chi] caps=[6]
    1045: ("打・工？", None),

    # 1046 [Hideki] caps=[12, 11]
    1046: ("打工这种东西啊，\n嗯——该怎么解释呢……", None),

    # 1047 [Hideki] caps=[10, 14, 8]
    1047: ("嘛，总之以后也能给唧\n买各种各样想要的东西了，\n你就安心吧。", None),

    # 1048 [Chi] caps=[6]
    1048: ("唧，安心？", None),

    # 1049 [Hideki] caps=[11]
    1049: ("是啊，感觉很开心吧？", None),

    # 1050 [Chi] caps=[7, 13]
    1050: ("开……心……\n开心是什么，唧还不懂。", None),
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
