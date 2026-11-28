"""Translate batch 128 to 200 (73 lines): Shinbo, Sumomo, persocom diagnostics."""

import json
from pathlib import Path

# Translation data: index -> (zh_hans, ps2_short)
# Rule: Line breaks must match orig_ja exactly.
# For each line, len(ps2_short or zh_hans) <= capacity (orig_len_bytes // 2)

TRANSLATIONS = {
    # 128 [Shinbo] caps=[14, 14, 9]
    # モバイルだからな。そりゃあ、\nすももで電話もかけられるし、\nメールはとれるし。
    128: ("这可是便携型的啊。当然了，\n用丝茉茉既能打电话，\n还能收发邮件。", None),

    # 129 [Hideki] caps=[13]
    # くぅー！インターネットも？
    129: ("呜哇——！还能上网？", None),

    # 130 [Hidden/Unknown] caps=[14]
    # おう！もち、ヤバイサイトも！
    130: ("嗯！当然，不可描述的网站也能看！", "当然，黄色网站也能看！"),

    # 131 [Hideki] caps=[15]
    # そうかー、ヤバイサイトもかー！
    131: ("这样啊——黄色网站也能看啊——！", "这样啊——黄色网站也能看啊！"),

    # 132 [Shinbo] caps=[13]
    # 基本だろヤバイサイトはー！
    132: ("上那种网站可是基本功能！", None),

    # 133 [Sumomo] caps=[8, 8]
    # ヤーバイサイト！\nヤーバイサイト！
    133: ("黄色网站！\n黄色网站！", None),

    # 134 [Hideki] caps=[4]
    # へえー。
    134: ("嘿——。", None),

    # 135 [Shinbo] caps=[10]
    # すもも、あいさつだ！
    135: ("丝茉茉，打个招呼！", None),

    # 136 [Sumomo] caps=[3]
    # あい！
    136: ("到！", None),

    # 137 [Sumomo] caps=[13]
    # すももです。よろしくです。
    137: ("我是丝茉茉。请多关照啦。", None),

    # 138 [Hideki] caps=[10]
    # すっげー！すっげー！
    138: ("太厉害了！太厉害了！", None),

    # 139 [Sumomo] caps=[7]
    # こーわーいー！
    139: ("好——可——怕！", "好——可怕！"),

    # 140 [Hidden/Unknown] caps=[15, 15, 2]
    # なんだ、リアクションでかいな。\nモバイル持ってないのか？って、\nん？
    140: ("搞什么啊，反应也太大了吧。\n你以前没用过便携电脑吗？等等，\n嗯？", None),

    # 141 [Chi] caps=[3]
    # ちぃ。
    141: ("唧。", None),

    # 142 [Hideki] caps=[7, 7]
    # あっ…いやぁ…\nあのーこれは…
    142: ("啊……不……\n那个——这是……", "啊……不……\n那个，这是……"),

    # 143 [Shinbo] caps=[17, 13, 8]
    # いやぁー、本須和君！これはこれは。\n引っ越してきた早々なかなか\nやるじゃないか！
    143: ("哎呀——本须和同学！真有你的。\n刚搬过来没多久，\n挺能干的嘛！", None),

    # 144 [Sumomo] caps=[12, 8]
    # なかなかやるじゃないか。\nやるじゃないか！
    144: ("挺能干的嘛。\n真能干！", None),

    # 145 [Hideki] caps=[10]
    # ち、ちがうっつーの！
    145: ("都、都说了不是啦！", None),

    # 146 [Shinbo] caps=[11]
    # ？…何が違うっつうの？
    146: ("？……哪里不是了？", None),

    # 147 [Hideki] caps=[11, 9]
    # だからよく見て見ろよ。\nあの子はパソコン！
    147: ("所以说你仔细看看啊。\n那个孩子是电脑！", None),

    # 148 [Shinbo] caps=[11]
    # ん！？…。ありゃ本当だ
    148: ("嗯！？……还真是啊。", None),

    # 149 [Hideki] caps=[11, 8]
    # な、どっからどう見ても\nパソコンじゃん。
    149: ("对吧，横看竖看\n都是台电脑嘛。", None),

    # 150 [Shinbo] caps=[14, 10, 12]
    # へぇ…。しっかし、またえらい\n可愛いパソコンだな。\nすごいの持ってんじゃん。
    150: ("嘿……不过，这还真是台\n超可爱的电脑啊。\n你小子挺有本事的嘛。", None),

    # 151 [Hideki] caps=[11]
    # それが実は、昨日………
    151: ("其实那是昨晚……", None),

    # 152 [Shinbo] caps=[11, 9, 15]
    # へぇー。こんなパソコン\nタダで拾うなんて、\nラッキーとしか言い様がないよ。
    152: ("嘿——捡到这种电脑\n而且还分文没花，\n只能说你运气太逆天了。", None),

    # 153 [Hideki] caps=[5]
    # そっかぁ？
    153: ("是吗？", None),

    # 154 [Shinbo] caps=[15]
    # ああ、それにすっげぇ可愛いし。
    154: ("是啊，而且还这么可爱。", None),

    # 155 [Hideki] caps=[16, 14]
    # ま、それはラッキーだと思うけどさ\nパソコンって何が出来るんだ？
    155: ("嘛，虽然我也觉得挺走运的，\n但人形电脑到底能干什么啊？", None),

    # 156 [Shinbo] caps=[11]
    # まさか、パソコンの事…
    156: ("难道说，关于电脑……", None),

    # 157 [Hideki] caps=[11]
    # うん、何もわからない。
    157: ("嗯，我完全一窍不通。", None),

    # 158 [Shinbo] caps=[13, 11, 10]
    # へぇー、今時めずらしいな。\nってゆうか、とりあえず\nしたい事とかないの？
    158: ("嘿——现在可真少见啊。\n话说回来，难道你\n就没有想做的事吗？", None),

    # 159 [Hideki] caps=[9, 14, 13]
    # え！？…。えーと、\nその、インターネットとかさ、\n色々やってみようかなって…
    159: ("咦！？……那个，\n就是上上网之类的，\n想尝试各种各样的事……", None),

    # 160 [Shinbo] caps=[10, 10]
    # じゃあ説明すっから、\nあがらしてもらうよ。
    160: ("那我给你讲解一下，\n先打扰进屋了啊。", None),

    # 161 [Shinbo] caps=[9]
    # ネットやるにはね、
    161: ("要想上网的话呢，", None),

    # 162 [Shinbo] caps=[12]
    # ここんところの接続にー、
    162: ("得在这个接口连接上——", None),

    # 163 [Chi] caps=[3]
    # ちー。
    163: ("唧——", None),

    # 164 [Shinbo] caps=[3]
    # ん！？
    164: ("嗯！？", None),

    # 165 [Hideki] caps=[13]
    # ちぃ、しか言わないんだよ。
    165: ("她只会说「唧」啦。", None),

    # 166 [Shinbo] caps=[4]
    # ふーん。
    166: ("哼——。", None),

    # 167 [Hideki] caps=[16, 11, 7]
    # 壊れてんじゃないかなって思って…\nオレ、パソコンの事全然\nわかんないし。
    167: ("我就想她是不是坏掉了……\n因为我对电脑的事情\n一无所知嘛。", None),

    # 168 [Shinbo] caps=[14]
    # そこのディスプレイかりるぞ。
    168: ("借用一下那边的显示屏啊。", None),

    # 169 [Hideki] caps=[9]
    # ん？ディスプレイ？
    169: ("嗯？显示屏？", None),

    # 170 [Shinbo] caps=[7]
    # モニターだよ。
    170: ("就是监视器啦。", None),

    # 171 [Hideki] caps=[12]
    # おぉ！テレビのことか！？
    171: ("喔！你说的是电视机吗！？", None),

    # 172 [Shinbo] caps=[10, 9, 12]
    # ディスプレイの方に、\nＲＧＢのアナログは\n付いているから大丈夫か…
    172: ("这显示屏上面带了\nＲＧＢ模拟端子，\n应该没问题吧……", None),

    # 173 [Shinbo] caps=[15, 13]
    # そのテレビの端子と、パソコンの\n耳の中の端子を接続すると、
    173: ("只要把电视的接口，和电脑\n耳朵里的接口接起来，", None),

    # 174 [] caps=[11, 13, 13]
    # デフォルトのスペックや\nＯＳのバージョン、ＣＰＵの\n速度とか表示されるんだよ。
    174: ("就能显示出初始规格、\n操作系统版本、还有ＣＰＵ\n的处理速度之类的哦。", None),

    # 175 [Hideki] caps=[9, 10]
    # そうだったのか…。\n全然知らなかった…。
    175: ("原来是这样啊……\n我完全不知道……", None),

    # 176 [Hideki] caps=[11, 9]
    # というか、新保の奴…\n何言ってんの？？？
    176: ("话说回来，新保这家伙\n到底在讲啥啊？？？", None),

    # 177 [Shinbo] caps=[13]
    # それじゃ、つないでみっか…
    177: ("那好，连上试试看吧……", None),

    # 178 [Hideki] caps=[11, 9]
    # おおっー！でたぁー！！\nノーデーターって？
    178: ("喔喔——！显示出来了！\n「无数据」是什么意思？", "喔喔——！显示出来了！\n无数据是什么意思？"),

    # 179 [Shinbo] caps=[14, 12, 14]
    # ノーデーターとなった場合は、\nデータが失われているか、\nインストール前って事なんだ。
    179: ("如果显示「无数据」的话，\n说明数据要么已经丢失，\n要么就是还没安装软件。", None),

    # 180 [Hideki] caps=[15]
    # なるほど…。さっぱりわからん。
    180: ("原来如此……完全听不懂。", None),

    # 181 [Shinbo] caps=[5]
    # わからん…
    181: ("搞不懂……", None),

    # 182 [Hideki] caps=[2]
    # え？
    182: ("咦？", None),

    # 183 [Shinbo] caps=[7, 12, 9]
    # どういう事だ？\nＯＳもなんにもないのに、\nなんで動くんだよ？
    183: ("怎么回事？\n连操作系统都没有，\n她怎么可能动得起来？", "怎么回事？\n连操作系统都没有，\n怎么可能动得起来？"),

    # 184 [Hideki] caps=[14]
    # ＯＳがないと、動かないのか？
    184: ("没有系统就动不起来吗？", None),

    # 185 [Shinbo] caps=[3, 15]
    # うん。\nＯＳ、オペレーションシステム。
    185: ("嗯。\nＯＳ，也就是操作系统。", None),

    # 186 [] caps=[15, 16]
    # ソフトがインストされてなきゃ、\nただのマネキンだよ。パソコンは…
    186: ("电脑要是没安装软件的话，\n充其量就只是个人体模型罢了……", None),

    # 187 [Hideki] caps=[9, 15, 15]
    # そ、そうなのか…。\nやっぱソフトとか買わなきゃなら\nないのか？…。た、高いんだろ？
    187: ("是、是这样吗……\n果然还是必须去买软件\n才行吗？很、很贵对吧？", None),

    # 188 [Shinbo] caps=[14, 17]
    # うん。でも、どのバージョンの\nＯＳをインストしたらいいものやら…
    188: ("嗯。不过，到底该装哪个版本的\n操作系统才合适呢……", None),

    # 189 [Shinbo] caps=[14]
    # な、ちょっといじっていいか？
    189: ("喂，能让我稍微摆弄一下吗？", None),

    # 190 [Hideki] caps=[13]
    # い、いじるって、どこを！？
    190: ("摆、摆弄是指碰哪里啊！？", None),

    # 191 [Shinbo] caps=[7]
    # よいしょっと。
    191: ("好——嘞。", None),

    # 192 [Hideki] caps=[4]
    # うわー！
    192: ("哇啊——！", "哇啊！"),

    # 193 [Shinbo] caps=[16, 13]
    # この子、どこの製品だ？ＰＣＮだと\nここに型番があるんだけど…
    193: ("这孩子是哪家的产品啊？ＰＣＮ的话\n通常这里会有型号代码才对……", "这孩子是哪家的产品啊？ＰＣＮ的话\n这里该有型号代码才对……"),

    # 194 [Hideki] caps=[9]
    # なっ、なっ、なっ。
    194: ("你、你、你干嘛！", None),

    # 195 [Shinbo] caps=[7]
    # 確か、えーと。
    195: ("我记得，那个……", "我记得，呃……"),

    # 196 [Hideki] caps=[5]
    # うわー！！
    196: ("哇啊——！", None),

    # 197 [Chi] caps=[3]
    # ちー。
    197: ("唧——", None),

    # 198 [Shinbo] caps=[9]
    # な、なにすんだよ…
    198: ("你、你干什么啊……", None),

    # 199 [Hideki] caps=[13]
    # そっちこそ、何してんだよ。
    199: ("这话该我问你才对吧！", None),

    # 200 [Shinbo] caps=[8]
    # 何って、型番を…
    200: ("看型号啊……", None),
}

def main():
    batch = json.loads(Path("local/tmp/batch_128_200.json").read_text(encoding="utf-8"))
    out_records = []
    errors = []
    
    for item in batch:
        idx = item["index"]
        if idx not in TRANSLATIONS:
            errors.append(f"Missing translation for #{idx}")
            continue
        zh_hans, ps2_short = TRANSLATIONS[idx]
        chinese = ps2_short or zh_hans
        old_lines = item["ja"].split("\n")
        new_lines = chinese.split("\n")
        caps = item["caps"]
        
        if len(old_lines) != len(new_lines):
            errors.append(f"#{idx}: Line count mismatch ({len(old_lines)} vs {len(new_lines)})")
            continue
            
        for line_no, (n_line, cap) in enumerate(zip(new_lines, caps), 1):
            if len(n_line) > cap:
                errors.append(f"#{idx} line {line_no} overflow: cap={cap}, len={len(n_line)} ({n_line})")
                
        out_records.append({
            "id": item["id"],
            "source_sha256": item["source_sha256"],
            "zh_hans": zh_hans,
            "ps2_short": ps2_short,
            "translation_status": "draft_review_pending"
        })
        
    if errors:
        print(f"Validation FAILED with {len(errors)} errors:")
        for err in errors:
            print(" ", err)
        return False
        
    print(f"All {len(out_records)} records passed budget validation 100%!")
    
    # Append to data/translation.jsonl
    trans_file = Path("data/translation.jsonl")
    existing_lines = [json.loads(l) for l in trans_file.read_text(encoding="utf-8").splitlines() if l.strip()]
    existing_ids = {r["id"] for r in existing_lines}
    
    added = 0
    for r in out_records:
        if r["id"] not in existing_ids:
            existing_lines.append(r)
            existing_ids.add(r["id"])
            added += 1
            
    with trans_file.open("w", encoding="utf-8") as f:
        for r in existing_lines:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            
    print(f"Appended {added} new records to data/translation.jsonl (Total now: {len(existing_lines)})")
    return True

if __name__ == "__main__":
    import sys
    if not main():
        sys.exit(1)
