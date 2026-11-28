"""Translate batch 1501 to 1800 (300 lines):
- Taxi rescue by Ms. Hibiya & charging Chi (1501-1559)
- Study pressure, nightmare, Chi checks Hideki's health (1560-1580)
- Financial crisis & bunny girl flyer panic (1581-1604)
- Izakaya shift, Yumi's smile & home-cooked meal offer (1605-1643)
- Chi meets peep-show scout (1644-1651)
- Hideki at Izakaya & Persocom sensitivity (1652-1682)
- Minoru & Shinbo track Chi to peep show parlor (1683-1763)
- Hideki furious sprint with Sumomo GPS to rescue Chi (1764-1800)
"""

import json
from pathlib import Path

TRANSLATIONS = {
    # 1501 [None] caps=[14, 14]
    1501: ("唧…怎么了…？坚持住，\n我现在马上带你去充电！！", None),

    # 1502 [Hideki] caps=[16, 6]
    1502: ("怎么回事，身体又变重了——\n可恶啊——！", None),

    # 1503 [Ms. Hibiya] caps=[6]
    1503: ("本须和先生？", None),

    # 1504 [Hideki] caps=[10]
    1504: ("！！日、日比谷小姐？", None),

    # 1505 [Ms. Hibiya] caps=[3]
    1505: ("是的。", None),

    # 1506 [Hideki] caps=[11]
    1506: ("…啊、那个…怎么会？", None),

    # 1507 [Ms. Hibiya] caps=[9, 10, 10]
    1507: ("刚才从车窗往外看，\n看到有人好像\n快要跌倒的样子呢。", None),

    # 1508 [Hideki] caps=[3]
    1508: ("车窗…？", None),

    # 1509 [Ms. Hibiya] caps=[10]
    1509: ("是的…出租车的车窗…", None),

    # 1510 [Hideki] caps=[10]
    1510: ("您刚从哪里回来吗？", None),

    # 1511 [Ms. Hibiya] caps=[13, 12, 13]
    1511: ("嗯…原本打算更早回来的，\n结果碰上了很多事情，\n耽搁到现在…", None),

    # 1512 [Hideki] caps=[11, 12, 11]
    1512: ("多亏您路过救了我们。\n要是日比谷小姐没经过，\n我可就真的…", None),

    # 1513 [Ms. Hibiya] caps=[8]
    1513: ("哪有那么夸张…", None),

    # 1514 [Hideki] caps=[11, 12, 8]
    1514: ("一点都不夸张哦。\n结果到头来，还是靠\n日比谷小姐救了命…", None),

    # 1515 [Hideki] caps=[6, 13, 14]
    1515: ("我却只是…\n手忙脚乱瞎折腾一通…\n唧…唧，没事吧，唧…", None),

    # 1516 [Chi] caps=[1]
    1516: ("…", None),

    # 1517 [Hideki] caps=[9, 8, 15]
    1517: ("唧，太好了呢。\n已经没事了哦…\n等下要好好向日比谷小姐道谢哦。", None),

    # 1518 [Chi] caps=[4]
    1518: ("好温暖…", None),

    # 1519 [Hideki] caps=[1]
    1519: ("…", None),

    # 1520 [Chi] caps=[5, 14]
    1520: ("，好温暖…\n非常温暖…唧，好高兴。", None),

    # 1521 [Hideki] caps=[3]
    1521: ("唧…", None),

    # 1522 [Chi] caps=[1]
    1522: ("…", None),

    # 1523 [Ms. Hibiya] caps=[1]
    1523: ("…", None),

    # 1524 [Shinbo] caps=[5]
    1524: ("…哎呀。", None),

    # 1525 [Hideki] caps=[12, 16]
    1525: ("总之，真的太感谢了。\n用掉的电费我一定会照付的。", None),

    # 1526 [Ms. Hibiya] caps=[12]
    1526: ("不用那么介意的啦。", None),

    # 1527 [Hideki] caps=[16]
    1527: ("不给的话我心里会过意不去…", None),

    # 1528 [Hideki] caps=[12, 14]
    1528: ("无论什么事都向您撒娇依赖\n那可绝对说不过去啊。", None),

    # 1529 [Ms. Hibiya] caps=[12]
    1529: ("那个，先不说这个…", None),

    # 1530 [Shinbo] caps=[5]
    1530: ("你好呀～", None),

    # 1531 [Hideki] caps=[3]
    1531: ("新保…", None),

    # 1532 [Ms. Hibiya] caps=[13]
    1532: ("新保先生，欢迎回来。", None),

    # 1533 [Shinbo] caps=[14]
    1533: ("本须和，你在干什么呢？", None),

    # 1534 [Hideki] caps=[10]
    1534: ("没有，在给唧充电…", None),

    # 1535 [Shinbo] caps=[3, 11]
    1535: ("充电？\n哇！这、这是什么啊！", None),

    # 1536 [None] caps=[7, 13, 7]
    1536: ("喂，本须和！\n电表正以极其吓人的势头\n在飞转啊！！", None),

    # 1537 [Hideki] caps=[6]
    1537: ("极其吓人？", None),

    # 1538 [Shinbo] caps=[6, 11]
    1538: ("照这个势头\n起码要破两万日元啊！！", None),

    # 1539 [Hideki] caps=[6, 16]
    1539: ("真的假的！？\n电脑居然要耗这么多电吗？", None),

    # 1540 [Shinbo] caps=[3, 13, 10]
    1540: ("不是…\n能吃电吃到这个地步的\n也是相当罕见吧…", None),

    # 1541 [Hideki] caps=[7, 13, 14]
    1541: ("…对不起。\n电费我一定会还给您的，\n能请您通融等到月底吗？", None),

    # 1542 [Ms. Hibiya] caps=[12, 7, 8]
    1542: ("不用啦，电费就免了。\n比起这个…那个…\n这个月的房租…", None),

    # 1543 [Hideki] caps=[15]
    1543: ("啊！！说起来…房、房租…", None),

    # 1544 [Ms. Hibiya] caps=[9]
    1544: ("是的…这个月还没…", None),

    # 1545 [Hideki] caps=[15, 11, 10]
    1545: ("那个…房租等打工薪水发下来，\n我马上就送过来…\n实在非常抱歉！！", None),

    # 1546 [Chi] caps=[2]
    1546: ("唧？", None),

    # 1547 [Hideki] caps=[16, 10]
    1547: ("我一定会付的。就算豁出这条命，\n我也一定会把钱准备好的。", None),

    # 1548 [Ms. Hibiya] caps=[15, 15]
    1548: ("请不要那么在意啦。\n房租什么时候交都没关系的…", None),

    # 1549 [Hideki] caps=[9, 13]
    1549: ("电费也会一起，\n下次我一定会亲自奉上的。", None),

    # 1550 [Chi] caps=[3]
    1550: ("唧。", None),

    # 1551 [Hideki] caps=[16]
    1551: ("哦哦！这样下去不就糟糕了吗？", None),

    # 1552 [None] caps=[17]
    1552: ("电量不是已经大幅下降了吗？", None),

    # 1553 [Hideki] caps=[12, 16]
    1553: ("日比谷小姐，对不起。\n唧又开始动弹不得了…", None),

    # 1554 [Ms. Hibiya] caps=[6]
    1554: ("哎呀，糟糕。", None),

    # 1555 [Hideki] caps=[17, 14, 7]
    1555: ("在我房间要是全功率充，怕又会跳闸，\n能再借用一下您房间的电吗！\n麻烦您了！", None),

    # 1556 [Ms. Hibiya] caps=[12]
    1556: ("请用吧，不用客气的。", None),

    # 1557 [Hideki] caps=[9, 15]
    1557: ("实在太抱歉了。\n没想到唧居然疲惫到这种程度…", None),

    # 1558 [Ms. Hibiya] caps=[13, 14]
    1558: ("本须和先生，请一定要\n好好珍惜重视小唧哦。", None),

    # 1559 [Hideki] caps=[10, 10, 10]
    1559: ("结果，这天的充电费\n≪２１４５０円≫，\n如数付给了日比谷小姐。", None),

    # 1560 [Hideki] caps=[9]
    1560: ("完全看不懂啊。", None),

    # 1561 [Hideki] caps=[16, 3]
    1561: ("唔呃！这样下去真的没问题吗？\n我！", None),

    # 1562 [Hideki] caps=[11]
    1562: ("再复读一年可就惨了！我！", None),

    # 1563 [Chi] caps=[2]
    1563: ("…。", None),

    # 1564 [Hideki] caps=[5]
    1564: ("嗯？啊啊…", None),

    # 1565 [Chi] caps=[9, 12]
    1565: ("。一直在哼哼叫，\n还翻来覆去的。没事吧？", None),

    # 1566 [Hideki] caps=[5, 15, 3]
    1566: ("翻来覆去？\n啊，哈哈。我那是被梦魇住了吗，\n我…", None),

    # 1567 [Chi] caps=[6]
    1567: ("梦…魇…？", None),

    # 1568 [Hideki] caps=[15, 15, 6]
    1568: ("呃，那个，做梦的时候，\n像刚才那样手脚乱蹬乱动，\n就是这么回事。", None),

    # 1569 [Chi] caps=[6]
    1569: ("。很害怕吗？", None),

    # 1570 [Hideki] caps=[0, 11, 15]
    1570: ("\n诶，没事没事啦。\n就算再可怕，也只是个梦而已嘛。", None),

    # 1571 [Chi] caps=[11]
    1571: ("唧…不懂什么是梦…", None),

    # 1572 [Hideki] caps=[14, 8]
    1572: ("也是呢…唧是电脑，\n平时不会做梦嘛。", None),

    # 1573 [Hideki] caps=[6, 13, 11]
    1573: ("没事的啦，\n梦境又不是真实发生的事情。\n看！我现在不也很精神嘛！", None),

    # 1574 [Chi] caps=[3]
    1574: ("精神？", None),

    # 1575 [Hideki] caps=[2]
    1575: ("哈？", None),

    # 1576 [Chi] caps=[6]
    1576: ("这里也很有精神。", None),

    # 1577 [Hideki] caps=[9]
    1577: ("呜哇啊啊啊啊——！", None),

    # 1578 [Chi] caps=[2]
    1578: ("唧？", None),

    # 1579 [Hideki] caps=[15, 11]
    1579: ("呜呜…大清早的怎么就闹成这样了啊。", "大清早就闹成这样，\n真是受不了啊。"),

    # 1580 [Hideki] caps=[12, 7]
    1580: ("而且，还做了个异常绝妙的梦。", "而且还做了个绝妙的美梦。"),

    # 1581 [Hideki] caps=[14, 9]
    1581: ("啊！现在可不是回味的时候！\n那个，接下来是…", None),

    # 1582 [Hideki] caps=[12, 4, 4]
    1582: ("找到了，钱包钱包…\n唉～…\n唉～…", None),

    # 1583 [Chi] caps=[6]
    1583: ("。在做什么？", None),

    # 1584 [Hideki] caps=[15]
    1584: ("看多少次钱包里也是空空如也啊…", None),

    # 1585 [Chi] caps=[3, 10]
    1585: ("钱？\n有了那个，就会很好吗？", None),

    # 1586 [Hideki] caps=[15, 11, 15]
    1586: ("是啊。有了钱，想要的东西\n就都能买得到了。\n比如面包、参考书、还有衣服。", None),

    # 1587 [Hideki] caps=[14, 13, 6]
    1587: ("唉～。不过这也是没办法的事。\n兼职再怎么增加，\n也到了极限啦。", None),

    # 1588 [Chi] caps=[4]
    1588: ("兼职？", None),

    # 1589 [Hideki] caps=[12, 10]
    1589: ("就是去工作哦。只要劳动，\n就可以拿到报酬报销啦。", "就是去工作哦。劳动之后\n就可以拿到钱啦。"),

    # 1590 [Hideki] caps=[16, 12, 14]
    1590: ("总之，参考书还是要买，\n伙食就缩减成每天一顿，\n那种工口书…唉…只能去求店长…", "参考书还是要买的，\n伙食就改成每天吃一顿，\n工口书只能去向店长…"),

    # 1591 [Chi] caps=[9, 12]
    1591: ("唧，要去打工！\n唧，能做这个兼职吗？", None),

    # 1592 [Hideki] caps=[11, 10]
    1592: ("目标月薪２００万！？\n招募：兔女郎…", None),

    # 1593 [Hideki] caps=[9]
    1593: ("绝对不行——！！", None),

    # 1594 [Chi] caps=[10]
    1594: ("打工的话…不行吗…", None),

    # 1595 [Hideki] caps=[14, 13, 15]
    1595: ("诶！…啊不是那个意思，\n如果唧自己想去打工的话，\n去打工倒也不是不可以啦。", None),

    # 1596 [None] caps=[11]
    1596: ("那个～问题在于工作内容。", None),

    # 1597 [Chi] caps=[16]
    1597: ("那么，唧可以去打工了吗？", None),

    # 1598 [Hideki] caps=[15]
    1598: ("诶！？唔～要是正经好工作的话啦。", None),

    # 1599 [Chi] caps=[11]
    1599: ("唧，要做正经好工作。", None),

    # 1600 [Hideki] caps=[13, 15, 12]
    1600: ("唉～真拿你没办法。\n危险的工作可绝对绝对不行哦。\n这事等我回来再细说吧。", None),

    # 1601 [None] caps=[7]
    1601: ("我出发了。", None),

    # 1602 [Chi] caps=[9]
    1602: ("路上小心。", None),

    # 1603 [Chi] caps=[13, 12, 7]
    1603: ("【危险工作】不行。\n【好的工作】可以。\n唧，记住了。", None),

    # 1604 [Chi] caps=[6]
    1604: ("去打工…", None),

    # 1605 [Hideki] caps=[3]
    1605: ("呼。", None),

    # 1606 [Hideki] caps=[9]
    1606: ("果然好沉啊。", None),

    # 1607 [Hideki] caps=[11, 9]
    1607: ("哎呀呀。呼～\n唧去打工啊…", None),

    # 1608 [Hideki] caps=[11]
    1608: ("果然还是太勉强了吧。", None),

    # 1609 [Yumi] caps=[6]
    1609: ("什么太勉强？", None),

    # 1610 [Hideki] caps=[8]
    1610: ("裕、裕美！", None),

    # 1611 [Yumi] caps=[11, 5]
    1611: ("是的呀。等下正准备\n去买点东西。", None),

    # 1612 [Yumi] caps=[15]
    1612: ("那个，要我帮忙一起搬吗？", None),

    # 1613 [Hideki] caps=[13]
    1613: ("裕美！千万不行啊——！！", None),

    # 1614 [Yumi] caps=[3]
    1614: ("不行？", None),

    # 1615 [Hideki] caps=[11]
    1615: ("不、不是…因为太沉了。", None),

    # 1616 [Yumi] caps=[6]
    1616: ("是这样吗？", None),

    # 1617 [Yumi] caps=[9, 14]
    1617: ("啊，话说回来前辈，\n刚才说打工怎么了吗？", None),

    # 1618 [Hideki] caps=[11]
    1618: ("诶！你怎么知道的？", None),

    # 1619 [Yumi] caps=[12, 7]
    1619: ("因为刚才前辈好大声\n说出来了嘛。", None),

    # 1620 [Hideki] caps=[13]
    1620: ("唉～我又说漏嘴了吗…", None),

    # 1621 [Yumi] caps=[9]
    1621: ("你不会辞职的吧。", None),

    # 1622 [Hideki] caps=[3]
    1622: ("诶？", None),

    # 1623 [Yumi] caps=[10, 14]
    1623: ("难道说，该不会\n是要辞掉这边的打工吧。", None),

    # 1624 [Hideki] caps=[10, 6]
    1624: ("啊…不是！不是啦！\n才不会辞呢！", None),

    # 1625 [None] caps=[12, 14]
    1625: ("要是辞了这份打工，\n我可就完全生活不下去了。", None),

    # 1626 [Yumi] caps=[9]
    1626: ("啊，太好啦——。", None),

    # 1627 [Hideki] caps=[11, 14]
    1627: ("（哇！太好了…\n　太好了…太好了…）", None),

    # 1628 [None] caps=[14, 8]
    1628: ("（呜哇——！裕美的笑容\n　太棒啦——！）", None),

    # 1629 [Hideki] caps=[13, 16, 9]
    1629: ("（哈！等等。刚才的表情…\n　绝对是在真心实意担心\n　我会不会辞职吧）", None),

    # 1630 [Hideki] caps=[11, 7]
    1630: ("（难不成这就是…\n　这就是…）", None),

    # 1631 [Yumi] caps=[15]
    1631: ("那，前辈刚才是为什么发愁呢？", None),

    # 1632 [Hideki] caps=[9]
    1632: ("啊，其实是唧啦。", None),

    # 1633 [Yumi] caps=[3]
    1633: ("唧？", None),

    # 1634 [Hideki] caps=[3]
    1634: ("嗯。", None),

    # 1635 [Yumi] caps=[11, 8]
    1635: ("啊，是前辈那台电脑\n的名字对吧？", None),

    # 1636 [Hideki] caps=[8, 10, 11]
    1636: ("对，她突然\n吵着说要去打工，\n搞得我很头疼啊，", None),

    # 1637 [None] caps=[11]
    1637: ("稍微有点不知所措。", None),

    # 1638 [Yumi] caps=[13, 10]
    1638: ("电脑啊…前辈的电脑，\n肯定也很可爱吧。", None),

    # 1639 [Hideki] caps=[8]
    1639: ("裕美…诶，", None),

    # 1640 [Hidden/Unknown] caps=[9, 13]
    1640: ("哎呀，我这是在干嘛。\n真是太不帅气太逊啦～", None),

    # 1641 [Yumi] caps=[14]
    1641: ("前辈，肚子饿了吗？", None),

    # 1642 [Hideki] caps=[13, 15, 11]
    1642: ("没有啦～不省伙食费，\n这个月就危险了。啊没事没事…\n好，开店，开门迎客咯！", None),

    # 1643 [Yumi] caps=[2]
    1643: ("啊…", None),

    # 1644 [Chi] caps=[9]
    1644: ("好工作…没有…", None),

    # 1645 [Peep Show Guy] caps=[9, 11, 13]
    1645: ("小妹！在干嘛呢？\n嗯？原来是电脑啊。\n不过长得可真够可爱的呢。", None),

    # 1646 [None] caps=[14]
    1646: ("主人呢？一个人在这干嘛呢？", None),

    # 1647 [Chi] caps=[5, 11]
    1647: ("，是主人。\n唧在找打工。", None),

    # 1648 [Peep Show Guy] caps=[14, 15, 5]
    1648: ("打工…啊哈哈，真巧啊。\n我这正好有时间短又赚得多的\n好兼职哦。", None),

    # 1649 [Chi] caps=[6]
    1649: ("好工作？", None),

    # 1650 [Peep Show Guy] caps=[11, 11]
    1650: ("对对。超级好的工作。\n我给你说明，快来快来！", None),

    # 1651 [None] caps=[14, 9, 14]
    1651: ("要走一段路，没关系吧？\n我带你去店里。\n别担心，是很轻松的工作啦。", None),

    # 1652 [Hidden/Unknown] caps=[14]
    1652: ("两杯柠檬沙瓦点单！", None),

    # 1653 [Hideki] caps=[9, 12]
    1653: ("乐意效劳！等等，\n我现在腾不出手来啊。", None),

    # 1654 [Store Clerk] caps=[11, 8]
    1654: ("这个可以交给我\n来端过去吗？", None),

    # 1655 [Hideki] caps=[6]
    1655: ("啊，嗯啊。", None),

    # 1656 [Store Clerk] caps=[9]
    1656: ("那么，失礼了。", None),

    # 1657 [Hideki] caps=[12, 11]
    1657: ("啊，果然好厉害啊。\n最新型的电脑就是强。", None),

    # 1658 [None] caps=[12, 9]
    1658: ("该说是很机灵呢，\n还是能干呢…", None),

    # 1659 [Hideki] caps=[12, 12]
    1659: ("不过…要是换成唧，\n肯定做不到那样吧。", None),

    # 1660 [Yumi] caps=[3]
    1660: ("前辈！", None),

    # 1661 [Hideki] caps=[11]
    1661: ("嗯，哎呀，裕美。", None),

    # 1662 [Yumi] caps=[14, 15, 4]
    1662: ("前辈马上就要下班了吧，\n不介意的话要不要吃完再走？\n晚饭。", None),

    # 1663 [Hideki] caps=[6]
    1663: ("诶？我吗？", None),

    # 1664 [Yumi] caps=[17, 18]
    1664: ("看前辈好像很饿的样子，\n我特地多买了些食材做饭呢。", None),

    # 1665 [Yumi] caps=[11, 8]
    1665: ("省掉伙食费什么的，\n对身体可不好哦。", None),

    # 1666 [Yumi] caps=[13, 14, 6]
    1666: ("复习也是很耗费体力的。\n我等下也要吃晚饭，\n不嫌弃的话…", None),

    # 1667 [Hideki] caps=[14]
    1667: ("（裕、裕美亲手做的饭菜…）", None),

    # 1668 [Yumi] caps=[7]
    1668: ("来，啊～嗯。", None),

    # 1669 [Hideki] caps=[4]
    1669: ("啊～嗯。", None),

    # 1670 [Yumi] caps=[5]
    1670: ("啊，但是。", None),

    # 1671 [None] caps=[16, 11, 16]
    1671: ("前辈家里既然有电脑的话，\n难不成她已经\n做好晚饭在等前辈回去了吗？", None),

    # 1672 [Hideki] caps=[11, 15]
    1672: ("啊，没啦。唧现在\n还几乎什么都不会做呢。", None),

    # 1673 [None] caps=[14, 13, 12]
    1673: ("所以刚才说起兼职的事，\n我也在担心会不会\n遇上什么危险的事情。", None),

    # 1674 [Yumi] caps=[8]
    1674: ("你在担心吗？", None),

    # 1675 [Hideki] caps=[11, 9, 7]
    1675: ("比起担心，怎么说呢，\n毕竟她能做什么\n我也完全不懂嘛。", None),

    # 1676 [Yumi] caps=[7, 15, 9]
    1676: ("没事的啦。\n电脑什么事情都办得到的…\n不论什么样的兼职…", None),

    # 1677 [Hideki] caps=[6]
    1677: ("裕美…", None),

    # 1678 [Yumi] caps=[14]
    1678: ("啊，前辈会留下来吃饭的对吧？", None),

    # 1679 [Hideki] caps=[5]
    1679: ("啊、嗯。", None),

    # 1680 [Yumi] caps=[13, 5]
    1680: ("那我先去事务所办公室\n那边等你哦。", None),

    # 1681 [Hideki] caps=[15, 13, 14]
    1681: ("裕美只要一提到电脑的话题，\n情绪就会低落下去呢。\n是有过什么不愉快的经历吗…", None),

    # 1682 [None] caps=[15]
    1682: ("嗯。以后聊天得注意这个话题。", None),

    # 1683 [Minoru] caps=[9]
    1683: ("那试着说几句看看。", None),

    # 1684 [Hidden/Unknown] caps=[5, 11, 12]
    1684: ("啊、好的。\n关东地区明天的天气是，\n阴天转多云。局部地区有…", None),

    # 1685 [Minoru] caps=[12, 14]
    1685: ("好，对话功能测试完毕。\n接下来是ＣＰＵ的检测…", None),

    # 1686 [Hidden/Unknown] caps=[7]
    1686: ("怎么了吗？", None),

    # 1687 [Minoru] caps=[9]
    1687: ("是小唧的情报。", None),

    # 1688 [None] caps=[15, 12, 9]
    1688: ("之前设置的网络搜索，\n好像在网上搜到了什么。\n柚姬，切换画面。", None),

    # 1689 [Hidden/Unknown] caps=[5]
    1689: ("啊、好的。", None),

    # 1690 [Hidden/Unknown] caps=[3]
    1690: ("……", None),

    # 1691 [Minoru] caps=[5, 7]
    1691: ("诶？这个…\n到底是怎么回事？", None),

    # 1692 [Peep Show Guy] caps=[10, 15, 6]
    1692: ("果然很可爱呢。\n这声音只有你一个人听得见，\n放心好啦。", None),

    # 1693 [None] caps=[15, 16, 11]
    1693: ("这段画面会在网络上实时直播，\n根据访问点击人数的多少，\n兼职费可是会很丰厚的哦。", None),

    # 1694 [None] caps=[6]
    1694: ("要加油哦。", None),

    # 1695 [Chi] caps=[3]
    1695: ("唧？", None),

    # 1696 [Peep Show Guy] caps=[16, 13, 15]
    1696: ("不过话说回来，我平时也阅机无数，\n但长得这么可爱的电脑，\n还真的是头一回遇到呢。", None),

    # 1697 [None] caps=[12]
    1697: ("呐，你是哪家厂牌的电脑啊？", None),

    # 1698 [Chi] caps=[3]
    1698: ("哪家？", None),

    # 1699 [Peep Show Guy] caps=[13, 11]
    1699: ("唔～果然是自制组装机吗。\n那么，是谁做出来的呢？", None),

    # 1700 [Chi] caps=[15]
    1700: ("唧，不知道是谁制作出来的。", None),

    # 1701 [Peep Show Guy] caps=[10]
    1701: ("诶，主人是谁来着？", None),

    # 1702 [Chi] caps=[1]
    1702: ("。", None),

    # 1703 [Peep Show Guy] caps=[8, 10]
    1703: ("呃，不是那个\n男生做出来的吗？", None),

    # 1704 [Chi] caps=[1, 10, 9]
    1704: ("、\n把唧捡了回家。\n但是，没有制作。", None),

    # 1705 [Peep Show Guy] caps=[5]
    1705: ("捡来的？？", None),

    # 1706 [Peep Show Guy] caps=[13, 10, 11]
    1706: ("诶～那你的主人，\n等于是白白捡到了\n像你这么棒的电脑啊。", None),

    # 1707 [None] caps=[8]
    1707: ("真是走运呢～", None),

    # 1708 [Chi] caps=[5]
    1708: ("走运？", None),

    # 1709 [Peep Show Guy] caps=[6]
    1709: ("就是很幸福。", None),

    # 1710 [Chi] caps=[5]
    1710: ("幸福…", None),

    # 1711 [Chi] caps=[6]
    1711: ("，幸福吗？", None),

    # 1712 [Peep Show Guy] caps=[14]
    1712: ("那当然超级幸福啦。", None),

    # 1713 [Chi] caps=[10]
    1713: ("，因为唧而幸福…？", None),

    # 1714 [Peep Show Guy] caps=[10]
    1714: ("那么，接下来脱掉衣服…", None),

    # 1715 [Chi] caps=[5]
    1715: ("脱掉衣服？", None),

    # 1716 [Peep Show Guy] caps=[11]
    1716: ("对对。慢慢脱哦。", None),

    # 1717 [Chi] caps=[1]
    1717: ("…", None),

    # 1718 [Chi] caps=[6]
    1718: ("好工作…", None),

    # 1719 [Peep Show Guy] caps=[9]
    1719: ("没错，是好工作。", None),

    # 1720 [Chi] caps=[6]
    1720: ("唧，脱掉。", None),

    # 1721 [Peep Show Guy] caps=[10, 5]
    1721: ("啊哈哈哈，对对。\n真棒呢。", None),

    # 1722 [Minoru] caps=[12, 10]
    1722: ("柚姬，能追踪这段\n画面的直播源吗？", None),

    # 1723 [Hidden/Unknown] caps=[3]
    1723: ("可以。", None),

    # 1724 [Minoru] caps=[4]
    1724: ("动作快！", None),

    # 1725 [Shinbo] caps=[9, 10]
    1725: ("哟，国分寺！\n之前那件事怎么样了？", None),

    # 1726 [Minoru] caps=[12, 5]
    1726: ("新保先生！现在根本\n顾不上啦！", None),

    # 1727 [Shinbo] caps=[2]
    1727: ("诶？", None),

    # 1728 [Minoru] caps=[10]
    1728: ("快联系本须和先生！", None),

    # 1729 [Shinbo] caps=[5]
    1729: ("找本须和？", None),

    # 1730 [Hideki] caps=[10]
    1730: ("多谢款待！", None),

    # 1731 [Yumi] caps=[9]
    1731: ("招待不周啦。", None),

    # 1732 [Hideki] caps=[12, 16]
    1732: ("哎呀，真的太好吃了。\n裕美的手艺可真厉害呢。", None),

    # 1733 [Yumi] caps=[10]
    1733: ("嘿嘿，是这样吗？", None),

    # 1734 [Hideki] caps=[7]
    1734: ("嗯，超级美味！", None),

    # 1735 [Hideki] caps=[13, 13]
    1735: ("（居然还有这么贤惠的一面…\n　…真棒啊…裕美…）", None),

    # 1736 [Yumi] caps=[9]
    1736: ("刚才…说了什么吗？", None),

    # 1737 [Hideki] caps=[9, 13]
    1737: ("没、没有，没事！\n（呼，好险好险）", None),

    # 1738 [Yumi] caps=[6]
    1738: ("那个，前辈…", None),

    # 1739 [Hideki] caps=[2]
    1739: ("嗯？", None),

    # 1740 [Yumi] caps=[16, 12]
    1740: ("那台电脑…叫小唧对吧。\n小唧她，很可爱吗？", None),

    # 1741 [Hideki] caps=[7]
    1741: ("诶？啊，嗯。", None),

    # 1742 [None] caps=[15]
    1742: ("要说可爱的话，确实挺可爱…", None),

    # 1743 [Yumi] caps=[6]
    1743: ("这样啊…", None),

    # 1744 [Hideki] caps=[6]
    1744: ("裕美？", None),

    # 1745 [Yumi] caps=[11]
    1745: ("果然很可爱啊…", None),

    # 1746 [Hideki] caps=[16]
    1746: ("裕美，很讨厌电脑吗？", None),

    # 1747 [Yumi] caps=[11]
    1747: ("不是…讨厌…", None),

    # 1748 [None] caps=[3]
    1748: ("只是…", None),

    # 1749 [Hideki] caps=[3]
    1749: ("只是？", None),

    # 1750 [Yumi] caps=[15]
    1750: ("啊，没、没什么啦！", None),

    # 1751 [Hideki] caps=[12]
    1751: ("（绝对有什么隐情吧…）", None),

    # 1752 [Yumi] caps=[13]
    1752: ("谢谢前辈赏光。", None),

    # 1753 [Hideki] caps=[10]
    1753: ("嗯，下次再做给我吃哦。", None),

    # 1754 [Yumi] caps=[3]
    1754: ("好的！", None),

    # 1755 [Shinbo] caps=[9]
    1755: ("喂喂，本须和！", None),

    # 1756 [Shinbo] caps=[14]
    1756: ("你现在没和小唧在一起吧？", None),

    # 1757 [Hideki] caps=[6]
    1757: ("诶？没有啊。", None),

    # 1758 [Shinbo] caps=[13, 13]
    1758: ("果然，刚才国分寺发来\n邮件通知了…丝茉茉！", None),

    # 1759 [Sumomo] caps=[4, 7]
    1759: ("在——！\n开始播放～", None),

    # 1760 [Minoru] caps=[14, 16, 9]
    1760: ("小唧现在在一处叫\n「偷窥可爱小猫咪喵喵屋」\n的场所里面。", None),

    # 1761 [Hideki] caps=[8, 11]
    1761: ("偷·窥·屋…\n怎么会跑到那里啊！", None),

    # 1762 [Hideki] caps=[14, 15, 7]
    1762: ("唧明明对社会上的事情\n和常识都还一窍不通啊。\n万一出了事…", None),

    # 1763 [Hideki] caps=[16, 5, 6]
    1763: ("我都跟她强调过那么多遍了！\n强调过啊！！\n为什么啊！", None),

    # 1764 [Chi] caps=[3, 10]
    1764: ("钱？\n有了那个，会很好吗？", None),

    # 1765 [Hideki] caps=[4, 13]
    1765: ("难道说！\n在哪！那家店到底在哪啊！", None),

    # 1766 [Shinbo] caps=[9]
    1766: ("冷、冷静点啊！", None),

    # 1767 [Shinbo] caps=[17, 8]
    1767: ("我把地址数据输进丝茉茉体内了，\n让她带路！", None),

    # 1768 [Hideki] caps=[5]
    1768: ("走哪边！", None),

    # 1769 [Sumomo] caps=[12, 7]
    1769: ("哇啊～主人这个人好可怕，\n好吓人呀～！", None),

    # 1770 [Hidden/Unknown] caps=[9]
    1770: ("少废话，拜托你了！", None),

    # 1771 [Sumomo] caps=[4, 15]
    1771: ("好～的。\n那么，导航模式开启咯～", None),

    # 1772 [Sumomo] caps=[14]
    1772: ("首先请从这里笔直往前走～", None),

    # 1773 [Sumomo] caps=[10]
    1773: ("请继续笔直前进～", None),

    # 1774 [Hideki] caps=[10]
    1774: ("笔直前进是吧！", None),

    # 1775 [Hideki] caps=[6]
    1775: ("该怎么办…", None),

    # 1776 [Hideki] caps=[11]
    1776: ("好，冲啊。丝茉茉。", None),

    # 1777 [Hideki] caps=[7]
    1777: ("往左拐！丝茉茉！", None),

    # 1778 [Peep Show Guy] caps=[15, 7, 12]
    1778: ("好啦，差不多到预定时间了。\n准备好了吗？\n那么，试着摆动作看看吧。", None),

    # 1779 [Chi] caps=[8]
    1779: ("唧，要做什么？", None),

    # 1780 [Peep Show Guy] caps=[8, 8]
    1780: ("站在那里，慢慢\n展示给大家看哦。", None),

    # 1781 [None] caps=[9, 9]
    1781: ("摆成这样，或者那样\n摆摆各种姿势哦。", None),

    # 1782 [Peep Show Guy] caps=[14, 9]
    1782: ("墙上开着好多小孔对吧。\n喂、等等啊…", None),

    # 1783 [Peep Show Guy] caps=[14]
    1783: ("啊不行不行！快回椅子上坐好！", None),

    # 1784 [Chi] caps=[2]
    1784: ("唧？", None),

    # 1785 [Sumomo] caps=[16]
    1785: ("请在３米前方左转弯～", None),

    # 1786 [Hideki] caps=[16]
    1786: ("３米前面左拐是吧！", None),

    # 1787 [Hideki] caps=[6]
    1787: ("该怎么办…", None),

    # 1788 [Hideki] caps=[11]
    1788: ("好，冲啊。丝茉茉。", None),

    # 1789 [Hideki] caps=[10]
    1789: ("笔直冲！丝茉茉！", None),

    # 1790 [Sumomo] caps=[10]
    1790: ("请继续笔直前进～", None),

    # 1791 [Hideki] caps=[10]
    1791: ("继续笔直前进！", None),

    # 1792 [Hideki] caps=[6]
    1792: ("该怎么办…", None),

    # 1793 [Hideki] caps=[11]
    1793: ("好，冲啊。丝茉茉。", None),

    # 1794 [Hideki] caps=[8]
    1794: ("回头跑！丝茉茉！", None),

    # 1795 [Peep Show Guy] caps=[11]
    1795: ("那么，脱下一件吧。", None),

    # 1796 [Hideki] caps=[11, 12, 11]
    1796: ("到底搞什么鬼啊。\n危险的工作我明明那么\n千叮咛万嘱咐过…", None),

    # 1797 [None] caps=[13, 12]
    1797: ("果然放她一个人在外乱跑\n是彻底的大失策啊。", None),

    # 1798 [Hideki] caps=[14]
    1798: ("看起来不像在这一带附近啊…", None),

    # 1799 [Sumomo] caps=[10]
    1799: ("请在下一个巷口左转～", None),

    # 1800 [Hideki] caps=[10]
    1800: ("下个巷口左拐！", None),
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

