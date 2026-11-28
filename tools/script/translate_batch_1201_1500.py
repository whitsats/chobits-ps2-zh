"""Translate batch 1201 to 1500 (300 lines):
- Shinbo dictionary & respect grammar (1201-1240)
- Prep study & exam victory (1241-1293)
- Morning vocabulary lesson (1294-1316)
- Prep school history lecture with Ms. Shimizu (1317-1354)
- Persocom charging revelation (1355-1382)
- Work at Izakaya Yorokonde & power outage (1383-1449)
- Carrying collapsing Chi race (1450-1500)
"""

import json
from pathlib import Path

TRANSLATIONS = {
    # 1201 [Sumomo] caps=[2]
    1201: ("嗯？", None),

    # 1202 [Hideki] caps=[12, 4]
    1202: ("啊、没什么事啦。\n新保大人。", "啊、没事啦。\n新保大人"),

    # 1203 [Shinbo] caps=[16]
    1203: ("好啦，总之先到我房间来吧。", None),

    # 1204 [Hideki] caps=[5]
    1204: ("太感谢啦～", None),

    # 1205 [Chi] caps=[3]
    1205: ("唧…", None),

    # 1206 [Hideki] caps=[14]
    1206: ("别担心，我马上就回来！", None),

    # 1207 [Chi] caps=[3]
    1207: ("唧…", None),

    # 1208 [Shinbo] caps=[3]
    1208: ("给。", None),

    # 1209 [Hideki] caps=[6, 16]
    1209: ("多谢啦。\n…那个…「ｒｅｓｐｅｃｔ」是…", "多谢啦。\n…那个…「ｒｅｓｐｅｃｔ」…"),

    # 1210 [None] caps=[15]
    1210: ("啊，对啦。「尊敬」的意思。", None),

    # 1211 [Hideki] caps=[2]
    1211: ("嗯？", None),

    # 1212 [Shinbo] caps=[5]
    1212: ("怎么啦？", None),

    # 1213 [Hideki] caps=[14]
    1213: ("这个单词…平时该怎么用啊？", None),

    # 1214 [Shinbo] caps=[7, 9]
    1214: ("啊～这个啊…\n你看，这里。这里。", None),

    # 1215 [None] caps=[16, 5]
    1215: ("这是作动词用和作形容词用时的\n区别啦。", "动词与形容词用法\n的区别。"),

    # 1216 [Hideki] caps=[5, 12]
    1216: ("原来如此…\n那，比如形容词是？", None),

    # 1217 [Shinbo] caps=[7, 13]
    1217: ("那当然就是\n「ｒｅｓｐｅｃｔａｂｌｅ」啦", "那当然是\n「ｒｅｓｐｅｃｔａｂｌｅ」"),

    # 1218 [Hidden/Unknown] caps=[11]
    1218: ("是我哦…是我……", None),

    # 1219 [Hidden/Unknown] caps=[14, 12]
    1219: ("嗯，感觉渐渐明白了。\n剩下的我自己试着做做看。", "嗯，总算明白了。\n剩下我试着自己做。"),

    # 1220 [Shinbo] caps=[3]
    1220: ("哦。", None),

    # 1221 [Sumomo] caps=[9, 7]
    1221: ("冲冲冲、出发咯！\n本～须～和！", "冲冲冲、加油！\n本～须～和！"),

    # 1222 [Hideki] caps=[10]
    1222: ("谢谢你！丝茉茉。", None),

    # 1223 [Hideki] caps=[6]
    1223: ("我回来啦～", None),

    # 1224 [Hideki] caps=[5]
    1224: ("啊，唧？", None),

    # 1225 [Hideki] caps=[4]
    1225: ("唧…？", None),

    # 1226 [Chi] caps=[2]
    1226: ("唧？", None),

    # 1227 [Hideki] caps=[6, 7]
    1227: ("喂，唧…\n你不要紧吧？", None),

    # 1228 [Chi] caps=[4]
    1228: ("唧…？？", None),

    # 1229 [Shinbo] caps=[4, 15, 6]
    1229: ("嗯……\n至少肉眼可见的外表部分并没有\n什么异常。", "嗯……\n至少表面上看起来\n没有异常。"),

    # 1230 [Hideki] caps=[6]
    1230: ("这样啊～。", None),

    # 1231 [Shinbo] caps=[15, 8]
    1231: ("…虽然这么说，但毕竟是台\n构造特殊的电脑呢。", "…即便如此，毕竟是\n怪电脑呢。"),

    # 1232 [Shinbo] caps=[13, 9]
    1232: ("到底发生了什么事，\n老实说我也完全摸不着头脑。", "到底发生什么事，\n我也完全不清楚。"),

    # 1233 [None] caps=[15]
    1233: ("到底是为什么变成这样也不清楚。", "变成这样的原因也不明。"),

    # 1234 [Hideki] caps=[7]
    1234: ("连你都…这样吗…", "连你也没辙吗…"),

    # 1235 [Shinbo] caps=[9, 15, 7]
    1235: ("嘛，别太担心啦。\n观察一阵子要是没什么异状，\n应该就没问题了。", "别太担心。\n再观察看看，没异常的话\n应该就没事。"),

    # 1236 [None] caps=[13]
    1236: ("现在不是也好端端运转着嘛…", "现在不是运转正常嘛…"),

    # 1237 [Hideki] caps=[6, 14]
    1237: ("谢谢你。\n多亏有你陪着，真是帮大忙了。", "谢谢你。\n有你在真是帮大忙了。"),

    # 1238 [Shinbo] caps=[9]
    1238: ("哈哈！别放在心上！", None),

    # 1239 [None] caps=[13]
    1239: ("那我先走啦。好好加油复习吧。", "那我走啦。好好加油。"),

    # 1240 [Hideki] caps=[10]
    1240: ("啊啊，太感谢了。", None),

    # 1241 [Chi] caps=[1, 4]
    1241: ("。\n不要紧？", "。\n没事吧？"),

    # 1242 [Hideki] caps=[11]
    1242: ("什么事都没有，放心吧。", None),

    # 1243 [Chi] caps=[3]
    1243: ("唧。", None),

    # 1244 [Hideki] caps=[6, 17]
    1244: ("哇啊啊～！！\n怎么不知不觉就到了这个时间啦～！", "哇啊啊～！\n不知不觉居然这么晚了～！"),

    # 1245 [None] caps=[13, 14]
    1245: ("原本还打算在晚饭之前，\n把教材解决掉一半的说——！", "本打算晚饭前解决一半教材，\n这下全泡汤啦——！"),

    # 1246 [Hideki] caps=[9]
    1246: ("根本完全没动嘛～！！", "完全没有进展啊～！"),

    # 1247 [Chi] caps=[4]
    1247: ("唧～。", None),

    # 1248 [Hideki] caps=[4, 11]
    1248: ("呼…\n现在可不是沮丧的时候。", None),

    # 1249 [Hideki] caps=[11, 11]
    1249: ("啊～啊，现在才开始学，\n根本来不及了啊～。", None),

    # 1250 [None] caps=[13]
    1250: ("英语果然还是不行吗～。", None),

    # 1251 [Chi] caps=[3]
    1251: ("唧…", None),

    # 1252 [Hideki] caps=[9, 3]
    1252: ("已经没事了哦…\n唧。", None),

    # 1253 [Chi] caps=[6]
    1253: ("…加油…", None),

    # 1254 [Hideki] caps=[3]
    1254: ("诶…？", None),

    # 1255 [Chi] caps=[6]
    1255: ("。加油。", None),

    # 1256 [Hideki] caps=[3]
    1256: ("唧…", None),

    # 1257 [Chi] caps=[3]
    1257: ("唧。", None),

    # 1258 [Hideki] caps=[13, 16, 3]
    1258: ("噗嗤。我知道啦，唧。\n面对这种程度的困难绝不能轻言放弃！\n嗯！", "噗嗤。我知道了，唧。\n这点困难我绝不会放弃的！\n嗯！"),

    # 1259 [Chi] caps=[4]
    1259: ("唧！", None),

    # 1260 [Hideki] caps=[5, 6]
    1260: ("呜咕咕…\n嗯嗯嗯～～", None),

    # 1261 [Chi] caps=[6]
    1261: ("。加油。", None),

    # 1262 [Hideki] caps=[12]
    1262: ("好嘞！干劲涌上来啦！", None),

    # 1263 [Chi] caps=[3]
    1263: ("唧。", None),

    # 1264 [Hidden/Unknown] caps=[9]
    1264: ("不行啦～唧～！", None),

    # 1265 [Chi] caps=[6]
    1265: ("。加油。", None),

    # 1266 [Hideki] caps=[4]
    1266: ("好嘞！", None),

    # 1267 [Hideki] caps=[10, 7]
    1267: ("…呜，完全搞不懂。\n唧～拜托啦！", None),

    # 1268 [Chi] caps=[6]
    1268: ("。加油。", None),

    # 1269 [Hideki] caps=[9]
    1269: ("好——再接再厉！", None),

    # 1270 [Hideki] caps=[8]
    1270: ("唧～拜托啦～", None),

    # 1271 [Chi] caps=[6]
    1271: ("。加油。", None),

    # 1272 [Ms. Shimizu] caps=[9, 10]
    1272: ("好啦，考试结束——！！\n从后往前收试卷～", "好，考试结束！\n从后往前收卷～"),

    # 1273 [Hideki] caps=[7]
    1273: ("啊～累瘫了～", None),

    # 1274 [Shinbo] caps=[5]
    1274: ("待会干嘛？", None),

    # 1275 [Hideki] caps=[7]
    1275: ("打工打工。", None),

    # 1276 [Hideki] caps=[11]
    1276: ("早上好——！", None),

    # 1277 [Yumi] caps=[13, 4]
    1277: ("啊，早上好呀。\n…前辈…", None),

    # 1278 [Hideki] caps=[3]
    1278: ("啊…。", None),

    # 1279 [Hideki] caps=[12]
    1279: ("嗯！状态超级完美哦！", None),

    # 1280 [Yumi] caps=[3]
    1280: ("嘿嘿。", None),

    # 1281 [Hideki] caps=[6]
    1281: ("我回来啦——", None),

    # 1282 [Chi] caps=[6]
    1282: ("，欢迎回来！", None),

    # 1283 [Hideki] caps=[9]
    1283: ("唧，多亏了你啊！", None),

    # 1284 [Chi] caps=[2]
    1284: ("唧？", None),

    # 1285 [Hideki] caps=[10, 9, 14]
    1285: ("考试虽然谈不上极度完美，\n但感觉应该能\n拿到相当不错的分数哦。", "考试虽然谈不上完美，\n但感觉应该能\n拿到相当不错的分数哦。"),

    # 1286 [Chi] caps=[2]
    1286: ("唧？", None),

    # 1287 [Hideki] caps=[14, 5]
    1287: ("这也是多亏了唧一直给我鼓励，\n加油打气啊…", "多亏唧一直鼓励我，\n给我打气…"),

    # 1288 [Hideki] caps=[13]
    1288: ("真的太谢谢你啦，唧。", None),

    # 1289 [Chi] caps=[4]
    1289: ("唧～。", None),

    # 1290 [Hideki] caps=[17, 12, 10]
    1290: ("啊，对了。等下次拿到打工费，\n我再给你买礼物哦，\n好好期待着吧。", "等拿到打工费，\n我再买礼物给你，\n好好期待吧。"),

    # 1291 [Chi] caps=[7]
    1291: ("唧，好期待…", None),

    # 1292 [Hideki] caps=[3]
    1292: ("嗯。", None),

    # 1293 [Chi] caps=[2]
    1293: ("唧…", None),

    # 1294 [Hideki] caps=[8]
    1294: ("醒了吗，唧。", None),

    # 1295 [Hideki] caps=[17, 14, 8]
    1295: ("只有早晨阳光才会这么猛烈照进来呢，\n这个房间。果然还是得去买副\n遮光窗帘啊——", "这个房间只有早晨阳光很晒，\n果然还是得买副\n遮光窗帘啊——"),

    # 1296 [Chi] caps=[8]
    1296: ("、【早上好】…", None),

    # 1297 [Hideki] caps=[6, 13]
    1297: ("好嘞，答对啦！\n唧已经把问候语记牢了呢。", "好，答对了！\n唧已经把问候语记牢了呢。"),

    # 1298 [Chi] caps=[14]
    1298: ("唧，还记住了好多好多其他的东西。", "唧，还记住了好多别的东西。"),

    # 1299 [Chi] caps=[1, 10]
    1299: ("、\n教给唧的…电灯。", None),

    # 1300 [Hideki] caps=[4]
    1300: ("答对了。", None),

    # 1301 [Chi] caps=[6]
    1301: ("【电视机】。", None),

    # 1302 [Hideki] caps=[3]
    1302: ("正确！", None),

    # 1303 [Chi] caps=[4]
    1303: ("配菜…", None),

    # 1304 [Hideki] caps=[5]
    1304: ("大满分！！", None),

    # 1305 [Chi] caps=[7]
    1305: ("这个也是配菜…", None),

    # 1306 [Hideki] caps=[4, 15]
    1306: ("…嗯。\n某种意义上确实是啦…", None),

    # 1307 [Chi] caps=[7]
    1307: ("不是配菜吗？", None),

    # 1308 [Hideki] caps=[16]
    1308: ("倒也不是不算啦…", None),

    # 1309 [Hideki] caps=[9]
    1309: ("？怎么了？唧…", None),

    # 1310 [Hideki] caps=[8, 12]
    1310: ("有点奇怪哦，\n身体哪里不舒服吗？", None),

    # 1311 [Chi] caps=[4, 15]
    1311: ("身体？\n唧还没学会「身体状况」。", None),

    # 1312 [Hideki] caps=[9, 11, 15]
    1312: ("呃，也就是说，\n头痛啊、肚子难受、\n或者胸口喘不上气之类的…", None),

    # 1313 [Chi] caps=[3]
    1313: ("头…？", None),

    # 1314 [Hideki] caps=[9]
    1314: ("看来不是呢。", None),

    # 1315 [Chi] caps=[4]
    1315: ("肚子？", None),

    # 1316 [Hideki] caps=[5]
    1316: ("不要紧吧…", None),

    # 1317 [Shinbo] caps=[5, 12, 9]
    1317: ("本须和！\n我有点急事，\n今天就先走一步啦。", None),

    # 1318 [Sumomo] caps=[6]
    1318: ("先走一步啦。", None),

    # 1319 [Hideki] caps=[0, 13, 7, 15]
    1319: ("\n新保这家伙怎么了…\n啊、糟了。\n刚才该顺便问他唧的事…", None),

    # 1320 [Hideki] caps=[6, 13]
    1320: ("算啦，\n到了预备校再问他吧…", None),

    # 1321 [Hideki] caps=[11, 6]
    1321: ("啊我也得赶紧了，\n要迟到了…", None),

    # 1322 [Hideki] caps=[7, 12, 7]
    1322: ("抱歉啊，唧。\n我必须要去预备校\n上课了。", None),

    # 1323 [None] caps=[15, 10]
    1323: ("问过新保后，打完工\n我就马上赶回来。", None),

    # 1324 [Chi] caps=[9]
    1324: ("路上小心。", None),

    # 1325 [Hideki] caps=[7]
    1325: ("啊糟了…", None),

    # 1326 [Hideki] caps=[15, 15]
    1326: ("我会尽快赶回来的，\n总之你乖乖在家里呆着哦。", None),

    # 1327 [Chi] caps=[4]
    1327: ("唧—。", None),

    # 1328 [Hideki] caps=[5, 9, 8]
    1328: ("啊，什么？\n哇是催缴账单…\n电话费和电费啊…", None),

    # 1329 [Hidden/Unknown] caps=[16]
    1329: ("本须和先生，早上好。", None),

    # 1330 [Hideki] caps=[12, 7]
    1330: ("啊，日比谷小姐早上好。\n我出发了。", None),

    # 1331 [Ms. Hibiya] caps=[1]
    1331: ("…", None),

    # 1332 [Ms. Shimizu] caps=[16, 15, 13]
    1332: ("足利幕府权威丧失，铁炮传入\n导致的军事力量平衡改变，\n让日本中世走向终结…", None),

    # 1333 [None] caps=[16, 16]
    1333: ("取而代之的是织田信长在政经上\n拉开近代序幕，但是呢…", None),

    # 1334 [Ms. Shimizu] caps=[14, 15]
    1334: ("如果开了教室的门，\n希望能顺手关上哦，本须和君…", None),

    # 1335 [Hideki] caps=[15]
    1335: ("是、是的。老师早上好！", None),

    # 1336 [Ms. Shimizu] caps=[16]
    1336: ("不过看起来好像一点也不早呢。", None),

    # 1337 [Hideki] caps=[15]
    1337: ("啊，对不起，我迟到了。", None),

    # 1338 [Ms. Shimizu] caps=[9]
    1338: ("罚跑操场１０圈！", None),

    # 1339 [Hideki] caps=[2]
    1339: ("啊！", None),

    # 1340 [Ms. Shimizu] caps=[5]
    1340: ("跑起来！！", None),

    # 1341 [Hideki] caps=[3]
    1341: ("是！", None),

    # 1342 [Ms. Shimizu] caps=[10]
    1342: ("骗你的，开玩笑啦！", None),

    # 1343 [Hideki] caps=[9]
    1343: ("诶？可以吗？", None),

    # 1344 [Ms. Shimizu] caps=[12, 6]
    1344: ("预备校里哪来的\n操场嘛。", None),

    # 1345 [Hideki] caps=[2]
    1345: ("啊。", None),

    # 1346 [Ms. Shimizu] caps=[12, 12]
    1346: ("看在你反应有趣的份上…\n这次就饶过你啦。", None),

    # 1347 [Hideki] caps=[1]
    1347: ("…", None),

    # 1348 [Ms. Shimizu] caps=[11, 15]
    1348: ("好啦，快回座位。\n待会儿第一个提问你哦！", None),

    # 1349 [Hideki] caps=[12, 7]
    1349: ("诶，刚才不是说\n原谅我了吗？", None),

    # 1350 [Hideki] caps=[3]
    1350: ("呼。", None),

    # 1351 [Shinbo] caps=[11, 10, 8]
    1351: ("大清早干嘛去了。\n今天来这么晚，\n出什么事了吗？", None),

    # 1352 [Hideki] caps=[5, 11, 7]
    1352: ("！对了，\n等下我有事情\n想向你请教…", None),

    # 1353 [Ms. Shimizu] caps=[16]
    1353: ("本须和君，翻到教材４３页！！", None),

    # 1354 [Hideki] caps=[5]
    1354: ("是、是的！", None),

    # 1355 [Shinbo] caps=[9]
    1355: ("诶？电脑很奇怪？", None),

    # 1356 [Hideki] caps=[16, 15, 15]
    1356: ("嗯。到昨天为止都还很正常，\n但今天起床之后，\n怎么跟她搭话都不怎么理我。", None),

    # 1357 [None] caps=[13, 6]
    1357: ("感觉像感冒了一样\n懒洋洋的…", None),

    # 1358 [Hideki] caps=[4, 14, 4]
    1358: ("唉——\n我是不是搞砸了什么啊。\n…我…", None),

    # 1359 [Shinbo] caps=[7]
    1359: ("你充电了吗？", None),

    # 1360 [Hideki] caps=[2]
    1360: ("哈？", None),

    # 1361 [Shinbo] caps=[12]
    1361: ("果然…压根没充过啊…", None),

    # 1362 [Hideki] caps=[15]
    1362: ("充电这种事，不是会自动充的吗？", "充电不是会自动充的吗？"),

    # 1363 [Shinbo] caps=[15]
    1363: ("我说你啊，对方可是家用电器！", None),

    # 1364 [None] caps=[11, 11, 12]
    1364: ("没有主人的允许，\n她能去哪偷偷吃饭啊？\n你以为她是这种生物吗？", None),

    # 1365 [Hideki] caps=[7]
    1365: ("这倒也是…", None),

    # 1366 [Shinbo] caps=[13]
    1366: ("那孩子可是电脑啊…", None),

    # 1367 [Hideki] caps=[5]
    1367: ("是、是的…", None),

    # 1368 [Shinbo] caps=[14, 16]
    1368: ("而且你小子，平时根本没怎么\n带电脑出门散步过吧？", None),

    # 1369 [Hideki] caps=[3, 16]
    1369: ("那个，\n我到傍晚前都忙着打工…", None),

    # 1370 [None] caps=[12, 6]
    1370: ("让唧一个人出门行动\n又不太放心…", None),

    # 1371 [None] caps=[10, 7]
    1371: ("光是去买内裤\n就折腾得够呛…", None),

    # 1372 [Shinbo] caps=[13, 16]
    1372: ("丝茉茉，教教本须和\n电脑充电的具体方法。", None),

    # 1373 [Sumomo] caps=[12]
    1373: ("好嘞！丝茉茉明白啦！", None),

    # 1374 [Shinbo] caps=[8, 16]
    1374: ("说起来你啊，\n该不会连适配器都没有吧…", None),

    # 1375 [Hideki] caps=[5]
    1375: ("啊、啊啊…", None),

    # 1376 [Shinbo] caps=[12]
    1376: ("还有，你家是多少安培的？", None),

    # 1377 [Hideki] caps=[8]
    1377: ("不知道啊…", None),

    # 1378 [Shinbo] caps=[7, 16, 8]
    1378: ("小心点哦，\n电脑充电一口气全负荷充，\n电费可是很贵的…", None),

    # 1379 [None] caps=[12, 7, 9]
    1379: ("我家有调高安培容量\n所以没问题…\n啊、找到了，拿去。", None),

    # 1380 [Shinbo] caps=[11, 11, 8]
    1380: ("总之先试着充上电，\n要是这样还没好转，\n我再替你检查吧。", None),

    # 1381 [Hideki] caps=[12, 5]
    1381: ("抱歉啊新保，帮大忙了。\n多谢啦！", None),

    # 1382 [Chi] caps=[2]
    1382: ("唧…", None),

    # 1383 [Hideki] caps=[5, 13]
    1383: ("唔——\n今天打工该怎么办呢…", None),

    # 1384 [None] caps=[8, 9, 12]
    1384: ("好担心唧啊，\n能不能想想办法\n就今天向店里请个假呢…", None),

    # 1385 [Yumi] caps=[6]
    1385: ("本须和前辈！", None),

    # 1386 [Hideki] caps=[2]
    1386: ("…！", None),

    # 1387 [Yumi] caps=[16, 11, 10]
    1387: ("总算赶上你了。太好了，\n没有跟你擦肩而过。\n我是一路跑过来的哦。", None),

    # 1388 [Hideki] caps=[6]
    1388: ("裕美。", None),

    # 1389 [Yumi] caps=[16]
    1389: ("前辈，今天有排你的班吧。", None),

    # 1390 [Hideki] caps=[16]
    1390: ("啊、嗯。关于今天的兼职…", None),

    # 1391 [Hideki] caps=[11, 13]
    1391: ("说来这还是第一次\n看到裕美穿制服的样子呢。", None),

    # 1392 [Yumi] caps=[3]
    1392: ("前辈？", None),

    # 1393 [Hideki] caps=[2]
    1393: ("诶？", None),

    # 1394 [Yumi] caps=[8, 9]
    1394: ("看我们店的制服\n是第一次吗？", None),

    # 1395 [Hideki] caps=[11, 6]
    1395: ("啊呜！不是啦我…\n又自言自语…", None),

    # 1396 [Yumi] caps=[4, 15]
    1396: ("嘿嘿…\n我们店的制服很受欢迎的哦。", None),

    # 1397 [Hideki] caps=[9, 14]
    1397: ("哈哈哈…那、那个…\n关于今天兼职的事…", None),

    # 1398 [Yumi] caps=[16, 13, 10]
    1398: ("啊对对，兼职的事，\n今天其他兼职的店员\n突然有事来不了，", None),

    # 1399 [None] caps=[11, 7, 10]
    1399: ("所以店里联系我们\n提早过去顶班。\n前辈今天也有班吧。", None),

    # 1400 [Hideki] caps=[5]
    1400: ("啊、不是…", None),

    # 1401 [Yumi] caps=[11, 13, 10]
    1401: ("今天难得有社团活动的…\n我们店使唤人真是不客气呢。\n前辈也这么觉得吧。", None),

    # 1402 [None] caps=[9, 11]
    1402: ("前辈，我们一起去\n找店长抱怨抗议吧！", None),

    # 1403 [Hideki] caps=[3, 6, 14]
    1403: ("哈哈…\n（说不出口…\n　根本开不了口说想请假啊…）", None),

    # 1404 [Hideki] caps=[14, 12, 10]
    1404: ("欢迎光临！里面请～\n７号桌点了两杯生啤！\n空盘帮您收走咯…", None),

    # 1405 [Hideki] caps=[13]
    1405: ("（唧…现在怎么样了呢…）", None),

    # 1406 [Chi] caps=[2]
    1406: ("唧…", None),

    # 1407 [Yumi] caps=[15, 12]
    1407: ("今天店里人真是超级多呢～\n前辈，辛苦您啦。", None),

    # 1408 [Hideki] caps=[10]
    1408: ("裕美也是，回见啦。", None),

    # 1409 [Yumi] caps=[11]
    1409: ("好的，前辈晚安。", None),

    # 1410 [Hideki] caps=[10, 4]
    1410: ("唧，我回来了…！！\n唧！！", None),

    # 1411 [Hideki] caps=[9, 3]
    1411: ("唧！你没事吧！？\n唧…", None),

    # 1412 [Chi] caps=[1]
    1412: ("…", None),

    # 1413 [Hideki] caps=[8, 8, 12]
    1413: ("对不起啊唧…\n不用担心了哦。\n我现在马上就给你充电。", None),

    # 1414 [Hideki] caps=[9, 12, 11]
    1414: ("好嘞，准备完毕！\n现在就通电开启电源！\n３、２、１…走起！", None),

    # 1415 [Hideki] caps=[7, 5, 12]
    1415: ("这样就…搞定。\n！！…哈？\n…诶？…咦？诶——！？", None),

    # 1416 [Hideki] caps=[15, 13]
    1416: ("什…什么鬼啊！！这到底\n是发生了什么事情啊！？", None),

    # 1417 [Hideki] caps=[9, 13]
    1417: ("跳闸…停电了吗？\n果然，是因为充这个电吗…", None),

    # 1418 [Hidden/Unknown] caps=[1, 9]
    1418: ("…\n…欢迎回家…", None),

    # 1419 [Hideki] caps=[11]
    1419: ("唧…唧，你没事吧？", None),

    # 1420 [Chi] caps=[5]
    1420: ("没事…？", None),

    # 1421 [Hideki] caps=[10, 10]
    1421: ("（冷静点、快想、\n　快动脑子想啊！！）", None),

    # 1422 [Shinbo] caps=[15, 8]
    1422: ("小心点哦，电脑可是超级\n耗电费电的。", None),

    # 1423 [Hidden/Unknown] caps=[11, 14]
    1423: ("（对了，电闸！\n　是总电闸跳掉了啊。）", None),

    # 1424 [Hideki] caps=[15]
    1424: ("等等我哦，马上就能恢复通电了。", None),

    # 1425 [Hideki] caps=[13]
    1425: ("奇怪？怎么推上去还是没电？", None),

    # 1426 [Hideki] caps=[6, 12, 11]
    1426: ("推上这个\n不就能恢复通电了吗？\n…是有哪里坏掉了吗？", None),

    # 1427 [Hideki] caps=[11]
    1427: ("没办法了，去找新保。", None),

    # 1428 [Hideki] caps=[13, 14]
    1428: ("新保！你睡了吗！？新保！\n…该不会他还没回来吧。", None),

    # 1429 [Hideki] caps=[6, 14, 6]
    1429: ("日比谷小姐！\n我是本须和，深夜打扰了。\n日比谷小姐！", None),

    # 1430 [Hideki] caps=[10, 8]
    1430: ("偏偏赶上这种节骨眼\n连房东都不在…", None),

    # 1431 [Hideki] caps=[16, 11]
    1431: ("总之先联系别人…新保不行的话，\n稔君…或者裕美…", None),

    # 1432 [Hideki] caps=[9, 4]
    1432: ("诶？…电话没声音…\n难道说…", None),

    # 1433 [Hideki] caps=[3, 15]
    1433: ("糟了…\n电话费的缴费截止日是今天…", None),

    # 1434 [Hideki] caps=[13, 9]
    1434: ("也就是说…推上电闸之后\n也没恢复通电是…", None),

    # 1435 [Hideki] caps=[7]
    1435: ("…！果然停电…", None),

    # 1436 [Hideki] caps=[9, 13]
    1436: ("总之得打电话！！\n附近有公用电话亭吗…", None),

    # 1437 [Hideki] caps=[8, 14]
    1437: ("…只、只有这些…\n贫穷居然这么让人痛苦无助…", None),

    # 1438 [Hidden/Unknown] caps=[4]
    1438: ("钱包…", None),

    # 1439 [Hideki] caps=[3]
    1439: ("…！？", None),

    # 1440 [Chi] caps=[12]
    1440: ("钱包…在包里…答对了…？", None),

    # 1441 [Hideki] caps=[11, 8]
    1441: ("…啊……啊啊，答对了。\n真了不起，唧…", None),

    # 1442 [Chi] caps=[11]
    1442: ("唧，记住了好多好多…", None),

    # 1443 [None] caps=[8]
    1443: ("，教给唧的…", None),

    # 1444 [Hideki] caps=[16, 15, 12]
    1444: ("…好了，不用再说话了。\n放心吧，我一定会想办法的。\n…我绝对会救你的…", None),

    # 1445 [None] caps=[13]
    1445: ("所以不要再勉强说话了。", None),

    # 1446 [Hideki] caps=[14, 14, 10]
    1446: ("（乐意轩开到深夜２点…！\n　店里一定还有人在值班…！\n　一定有人在…）", None),

    # 1447 [Hideki] caps=[4]
    1447: ("哈…！！", None),

    # 1448 [Chi] caps=[1]
    1448: ("？", None),

    # 1449 [Hideki] caps=[12, 11]
    1449: ("没、没事…听好，唧，\n一定要抓紧我哦。", None),

    # 1450 [Chi] caps=[3]
    1450: ("嗯…", None),

    # 1451 [Hideki] caps=[8]
    1451: ("好，冲啊——！", None),

    # 1452 [Hideki] caps=[9]
    1452: ("哈啊哈啊…咕…！！", None),

    # 1453 [Chi] caps=[6]
    1453: ("唧，很重吗？", None),

    # 1454 [Hideki] caps=[13, 16]
    1454: ("比捡到你时轻多啦…\n！穿过这里的话…会更近吧…", None),

    # 1455 [Hideki] caps=[12, 9]
    1455: ("就这么走应该可以吧…\n要笔直走过去吗？", None),

    # 1456 [Hideki] caps=[6]
    1456: ("该怎么办…", None),

    # 1457 [Hideki] caps=[10]
    1457: ("好，去看看吧。", None),

    # 1458 [Hideki] caps=[12]
    1458: ("不，还是算了吧。", None),

    # 1459 [Hideki] caps=[13]
    1459: ("到前面往左转看看吗？", None),

    # 1460 [Hideki] caps=[6]
    1460: ("该怎么办…", None),

    # 1461 [Hideki] caps=[10]
    1461: ("好，去看看吧。", None),

    # 1462 [Hideki] caps=[12]
    1462: ("不，还是算了吧。", None),

    # 1463 [Hideki] caps=[7, 8]
    1463: ("没事吧唧。\n振作一点啊！", None),

    # 1464 [Chi] caps=[3]
    1464: ("唧…", None),

    # 1465 [Hideki] caps=[12, 9]
    1465: ("就这么走应该可以吧…\n要笔直走过去吗？", None),

    # 1466 [Hideki] caps=[6]
    1466: ("该怎么办…", None),

    # 1467 [Hideki] caps=[10]
    1467: ("好，去看看吧。", None),

    # 1468 [Hideki] caps=[12]
    1468: ("不，还是算了吧。", None),

    # 1469 [Hideki] caps=[11]
    1469: ("要穿到马路对面吗？", None),

    # 1470 [Hideki] caps=[6]
    1470: ("该怎么办…", None),

    # 1471 [Hideki] caps=[10]
    1471: ("好，去看看吧。", None),

    # 1472 [Hideki] caps=[12]
    1472: ("不，还是算了吧。", None),

    # 1473 [Hideki] caps=[12, 10, 9]
    1473: ("！…施工中…怎么会…\n没时间犹豫多想了。\n那个，该走哪边？", None),

    # 1474 [Hideki] caps=[11, 10, 12]
    1474: ("呃…从这里过去的话…\n前面邮筒往左拐…\n横竖都得稍微绕远路吗…", None),

    # 1475 [Hideki] caps=[12, 9]
    1475: ("就这么走应该可以吧…\n要笔直走过去吗？", None),

    # 1476 [Hideki] caps=[6]
    1476: ("该怎么办…", None),

    # 1477 [Hideki] caps=[10]
    1477: ("好，去看看吧。", None),

    # 1478 [Hideki] caps=[12]
    1478: ("不，还是算了吧。", None),

    # 1479 [Hideki] caps=[7, 8]
    1479: ("没事吧唧。\n振作一点啊！", None),

    # 1480 [Hideki] caps=[13]
    1480: ("到前面往左转看看吗？", None),

    # 1481 [Hideki] caps=[6]
    1481: ("该怎么办…", None),

    # 1482 [Hideki] caps=[10]
    1482: ("好，去看看吧。", None),

    # 1483 [Hideki] caps=[12]
    1483: ("不，还是算了吧。", None),

    # 1484 [Hideki] caps=[15, 15]
    1484: ("！那栋大楼是…太好了，唧！\n乐意轩就在那大楼旁边！", None),

    # 1485 [Hideki] caps=[14]
    1485: ("好像走错了。往回走吧。", None),

    # 1486 [Hideki] caps=[13]
    1486: ("到前面往右拐看看吗？", None),

    # 1487 [Hideki] caps=[6]
    1487: ("该怎么办…", None),

    # 1488 [Hideki] caps=[10]
    1488: ("好，去看看吧。", None),

    # 1489 [Hideki] caps=[12]
    1489: ("不，还是算了吧。", None),

    # 1490 [Hideki] caps=[13]
    1490: ("到前面往右拐看看吗？", None),

    # 1491 [Hideki] caps=[6]
    1491: ("该怎么办…", None),

    # 1492 [Hideki] caps=[10]
    1492: ("好，去看看吧。", None),

    # 1493 [Hideki] caps=[12]
    1493: ("不，还是算了吧。", None),

    # 1494 [Hideki] caps=[14, 3]
    1494: ("没有时间在这里绕远路了…\n唧…", None),

    # 1495 [Chi] caps=[1]
    1495: ("…", None),

    # 1496 [Hideki] caps=[11, 9]
    1496: ("穿过这里就到了。\n怎么样？很难受吗？", None),

    # 1497 [Chi] caps=[8]
    1497: ("唧不难受。", None),

    # 1498 [Hidden/Unknown] caps=[9]
    1498: ("咕…咕呜呜——！！", None),

    # 1499 [Chi] caps=[1]
    1499: ("…", None),

    # 1500 [Hideki] caps=[10, 12, 13]
    1500: ("唧…没事吧…唔…\n唧？喂，唧…唧！\n你没事吧！？振作一点！！", None),
}


def main():
    inv_path = Path("local/script/translation-inventory.jsonl")
    trans_path = Path("data/translation.jsonl")

    with inv_path.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    errors = []
    records = []

    for idx, (zh_hans, ps2_short) in sorted(TRANSLATIONS.items()):
        item = inv[idx]
        orig_ja = item.get("ja") or ""
        old_lines = orig_ja.split("\n")
        chinese = ps2_short or zh_hans
        new_lines = chinese.split("\n")

        if len(old_lines) != len(new_lines):
            errors.append(f"#{idx} line count mismatch: orig={len(old_lines)}, new={len(new_lines)}")
            continue

        for l_idx, (old_l, new_l) in enumerate(zip(old_lines, new_lines), 1):
            cap = len(old_l.encode("shift_jis")) // 2
            if len(new_l) > cap:
                errors.append(f"#{idx} line {l_idx} overflow: cap={cap}, len={len(new_l)} ({new_l})")

        rec = {
            "id": item["id"],
            "upstream_id": item["upstream_id"],
            "source_sha256": item["source_sha256"],
            "character_hint": item.get("character_hint"),
            "translation_status": "draft_review_pending",
            "zh_hans": zh_hans,
            "ps2_short": ps2_short,
        }
        records.append((idx, rec))

    if errors:
        print(f"Validation FAILED with {len(errors)} errors:")
        for e in errors[:30]:
            print(f"  {e}")
        return 1

    print(f"All {len(records)} records passed budget validation 100%!")

    # Merge into data/translation.jsonl
    existing = []
    if trans_path.exists():
        with trans_path.open(encoding="utf-8") as f:
            existing = [json.loads(line) for line in f if line.strip()]

    existing_ids = {r["id"] for r in existing}
    appended = 0
    for idx, rec in records:
        if rec["id"] in existing_ids:
            continue
        existing.append(rec)
        existing_ids.add(rec["id"])
        appended += 1

    with trans_path.open("w", encoding="utf-8") as f:
        for r in existing:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"Appended {appended} new records to {trans_path} (Total now: {len(existing)})")
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())

