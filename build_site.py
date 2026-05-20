#!/usr/bin/env python3
"""
老破小变形记 - 网站生成器
一键生成完整网站：首页 + 50篇SEO文章 + 关于页 + Sitemap
"""

import os
import json
from datetime import datetime

SITE_DIR = os.path.dirname(os.path.abspath(__file__))
ARTICLE_DIR = os.path.join(SITE_DIR, "article")

SITE_NAME = "老破小变形记"
SITE_SLOGAN = "房子是租的，但生活不是。"
SITE_DESC = "专注出租屋改造攻略，花最少的钱把老破小变成理想家。租房改造、收纳技巧、家居好物推荐，让每个租房的人都住得舒服。"
SITE_URL = "https://laopoxiao-bianxingji.pages.dev"

ARTICLES = [
    # (slug, title, description, category, keywords)
    
    # --- 综合改造篇 ---
    ("zhengti-gaizao-300yuan", "300元预算！整间出租屋改造实战，房东看完惊呆了", "预算只有300元怎么改造出租屋？手把手教你花小钱办大事。", "综合改造", "300元出租屋改造, 低成本改造出租屋, 出租屋改造预算"),
    ("zhengti-gaizao-1000yuan", "1000元出租屋改造全记录，前后对比太震撼了", "1000元预算改造整间出租屋，从老破小到ins风，附详细清单。", "综合改造", "1000元出租屋改造, 出租屋改造清单, 出租屋改造前后"),
    ("gaizao-wuge-buzhou", "出租屋改造不想花冤枉钱？按这5步走，效果翻倍", "出租屋改造的正确顺序：先规划再动手。5个步骤让你少花一半钱。", "综合改造", "出租屋改造步骤, 出租屋改造顺序, 租房改造攻略"),

    # --- 卧室篇 ---
    ("woshi-xiaohuazhuangtai", "不到10平米的卧室怎么装？这6个技巧让空间大1倍", "小卧室改造技巧，利用空间视觉放大术，10平米住出20平米的感觉。", "卧室改造", "小卧室改造, 小房间装修, 卧室空间利用"),
    ("woshi-chuangwei-buyi", "出租屋卧室改造千万别买这5样东西！买了准后悔", "出租屋卧室改造避坑指南，这些网红家居用品千万不要买。", "卧室改造", "出租屋避坑, 卧室改造禁忌, 家居用品避雷"),
    ("woshi-chuangdan-dengju", "卧室改造从换床品开始：100元打造高级感卧室", "换一套床品就能让卧室脱胎换骨，附高颜值平价床品推荐。", "卧室改造", "卧室床品推荐, 平价床品, 卧室改造低价"),
    ("woshi-qiangmian-gaizao", "出租屋墙面拯救计划：不刷墙也能让墙面焕然一新", "房东不让刷墙？用这6种方法，不伤墙面也能让出租屋大变样。", "卧室改造", "墙面改造, 出租屋墙面, 不刷墙改造"),
    ("woshi-yigui-shouna", "出租屋衣柜太小不够用？10个收纳技巧空间翻倍", "衣柜收纳技巧大全，衣服多的女生必看，花几十块让衣柜大3倍。", "卧室改造", "衣柜收纳, 小衣柜收纳, 出租屋收纳技巧"),
    ("woshi-yidong-jiaju", "出租屋不想买大件家具？这8件移动家具租房党必备", "搬家方便、不占地方、好看实用——适合租房党的移动家具推荐。", "卧室改造", "租房家具推荐, 移动家具, 便携家具"),

    # --- 厨房篇 ---
    ("chufang-gaizao-200yuan", "200元爆改出租屋厨房：脏乱差变网红厨房", "房东看到都惊了。200块让老旧厨房变身ins风，附购买清单。", "厨房改造", "厨房改造, 出租屋厨房, 低成本厨房改造"),
    ("chufang-chugui-shouna", "出租屋厨房收纳终极方案：小厨房也能井井有条", "开放式置物架、墙面挂篮、磁吸收纳……小厨房收纳照着抄就行。", "厨房改造", "厨房收纳, 小厨房收纳, 出租屋厨房收纳"),
    ("chufang-dianda-tuijian", "出租屋厨房必备的5件小家电：不占地方做饭幸福感翻倍", "一个人住也要好好吃饭，适合租房党的迷你厨房电器推荐。", "厨房改造", "出租屋必备家电, 迷你家电, 租房小家电"),
    ("chufang-youping-qingjie", "出租屋厨房油污重灾区怎么清洁？3招搞定陈年油垢", "抽油烟机、灶台、墙面油污清洁方法大全，不用请保洁自己搞定。", "厨房改造", "厨房清洁, 油污清洁, 出租屋厨房清洁"),
    ("chufang-danren-canzhuo", "出租屋没有餐厅？一张小餐桌的5种神仙用法", "小户型餐桌选购指南，多功能折叠桌推荐，一桌多用省空间。", "厨房改造", "小餐桌推荐, 折叠餐桌, 小户型用餐区"),

    # --- 阳台篇 ---
    ("yangtai-shouna-gaizao", "出租屋阳台别只用来晾衣服！5种改造方案让阳台价值翻倍", "阳台改造方案合集：休闲区/书房/小花园/储物间/宠物区。", "阳台改造", "阳台改造, 出租屋阳台, 阳台利用"),
    ("yangtai-zhongcai-qianping", "出租屋阳台种菜全攻略：3平米小阳台实现蔬菜自由", "阳台种菜需要准备什么？怎么种？种什么？一篇说清楚。", "阳台改造", "阳台种菜, 阳台种菜攻略, 小阳台种菜"),
    ("yangtai-xiaoshufang", "出租屋没有书房？阳台改造成办公区的5个方案", "在家办公党的福音，阳台改书房方案大全，附好物推荐。", "阳台改造", "阳台改书房, 居家办公区, 小户型书房"),
    ("yangtai-duorou-zhongzhi", "阳台多肉植物怎么养？30元打造治愈系多肉小花园", "多肉爱好者必看！低成本打造阳台多肉花园，附品种推荐。", "阳台改造", "多肉植物, 阳台多肉, 多肉养护"),

    # --- 卫生间篇 ---
    ("weishengjian-shouna-gaizao", "出租屋卫生间不到3平米？这8个收纳技巧拯救你", "小卫生间收纳终极方案，利用墙面和角落，让卫生间清爽干净。", "卫生间改造", "卫生间收纳, 小卫生间, 出租屋卫生间"),
    ("weishengjian-mianpen-gongju", "卫生间改造必备的7件神器，几十块钱让品质感翻倍", "增压花洒、免打孔置物架、感应灯……卫生间好物推荐。", "卫生间改造", "卫生间好物, 出租屋卫生间改造, 卫浴好物"),
    ("weishengjian-fangmei", "出租屋卫生间发霉怎么办？一招根治，永不复发", "卫生间霉菌清除+预防全攻略，从根源解决发霉问题。", "卫生间改造", "卫生间发霉, 除霉方法, 卫生间清洁"),
    ("weishengjian-fanshui", "出租屋卫生间干湿分离的5种平价方案", "不用砸墙也能做干湿分离，浴帘/挡水条/淋浴房选购指南。", "卫生间改造", "卫生间干湿分离, 淋浴房, 浴帘推荐"),

    # --- 收纳技巧篇 ---
    ("shouna-daquan-jiqiao", "出租屋收纳技巧大全：30个让空间翻倍的方法", "全屋收纳指南，从玄关到卧室，每个空间都有对应的收纳方案。", "收纳技巧", "收纳技巧, 出租屋收纳, 空间利用"),
    ("shouna-qiangmian-liyong", "出租屋墙面别空着！墙面的10种收纳妙用", "墙面收纳神器推荐：洞洞板/网格架/磁吸条/壁挂架……", "收纳技巧", "墙面收纳, 洞洞板, 免打孔收纳"),
    ("shouna-chuangdi-kongjian", "出租屋床底空间别浪费！3种方案让它变成超大储物区", "床底收纳箱、床架增高、气压杆床……床底空间利用大全。", "收纳技巧", "床底收纳, 床底空间, 储物方案"),
    ("shouna-menhou-guaishi", "出租屋门后空间利用：一个挂钩就能多出一个储物区", "门后挂钩、挂袋、鞋架，门后空间的N种利用方式。", "收纳技巧", "门后收纳, 门后挂钩, 小空间收纳"),
    ("shouna-zhuomian-zhengli", "出租屋书桌/化妆桌收纳：桌面乱糟糟的看过来", "桌面收纳好物推荐，数据线收纳、化妆品收纳、文具收纳方案。", "收纳技巧", "桌面收纳, 书桌收纳, 化妆桌收纳"),
    ("shouna-jijie-huannv", "出租屋换季收纳攻略：衣服被子怎么收才不占地方", "换季衣物收纳、真空压缩袋使用技巧、换季收纳箱推荐。", "收纳技巧", "换季收纳, 衣物收纳, 被褥收纳"),
    ("shouna-xiandaii-jiaju", "租房党必知的10个收纳好物：便宜又好用", "平价收纳神器推荐，从拼多多到1688，淘宝上就能买到的收纳好物。", "收纳技巧", "收纳好物, 平价收纳, 出租屋好物"),

    # --- 家具改造篇 ---
    ("jiaju-gaizao-jihu", "出租屋家具太丑怎么办？10个旧家具改造妙招", "贴纸/刷漆/换把手/盖布……旧家具改造大全，让旧家具重获新生。", "家具改造", "旧家具改造, 家具翻新, DIY家具改造"),
    ("jiaju-pinpin-tuijian", "租房党必买的10件平价家具：好看不贵搬家不心疼", "宜家平替推荐、1688家具合辑、淘宝平价家具店推荐。", "家具改造", "平价家具, 租房家具, 宜家平替"),
    ("jiaju-manhe-zitai", "出租屋沙发怎么选？租房党沙发选购终极指南", "沙发床推荐、懒人沙发测评、小户型沙发选购技巧。", "家具改造", "小户型沙发, 沙发推荐, 沙发床"),
    ("jiaju-zhuozi-zhuanyi", "出租屋桌椅推荐：5款折叠桌+4款人体工学椅测评", "小户型桌椅选购指南，折叠桌推荐，平价人体工学椅测评。", "家具改造", "折叠桌推荐, 人体工学椅, 租房桌椅"),
    ("jiaju-guizi-zhuangpei", "出租屋置物架选购指南：铁艺/木质/塑料哪种好？", "置物架选购攻略，落地置物架/墙面置物架/桌面置物架对比。", "家具改造", "置物架推荐, 收纳架, 墙面置物架"),

    # --- 灯光氛围篇 ---
    ("dengguang-gaizao-jiqiao", "出租屋灯光改造：几十块钱让房间氛围感拉满", "灯光改造是性价比最高的改造方式！暖光灯带/落地灯/串灯推荐。", "灯光改造", "灯光改造, 出租屋灯光, 氛围灯"),
    ("dengguang-zhuodeng", "出租屋台灯/落地灯怎么选？8款百元内高颜值灯具", "平价灯具推荐，学习台灯/氛围落地灯/床头灯选购指南。", "灯光改造", "台灯推荐, 落地灯, 床头灯"),
    ("dengguang-dengdai", "出租屋氛围感神器：灯带怎么贴最好看？3种方案任你选", "LED灯带粘贴方案，床底/天花板/柜子边缘灯带布置技巧。", "灯光改造", "LED灯带, 氛围灯带, 房间装饰"),
    ("dengguang-chuanglian", "出租屋窗帘选购指南：窗户不好看？换窗帘就对了", "遮光帘/纱帘/百叶窗选购攻略，窗帘改造前后对比。", "灯光改造", "窗帘推荐, 出租屋窗帘, 窗饰改造"),

    # --- 省钱攻略篇 ---
    ("shengqian-mai-jiadian", "出租屋买家电最省钱攻略：什么时候买折扣最大？", "家电购买时机攻略，双十一/618/百亿补贴怎么买最划算。", "省钱攻略", "家电购买攻略, 省钱购物, 家电折扣"),
    ("shengqian-shenghuo-xiaomi", "租房省钱小技巧：一个月房租能省下500块的10个方法", "水电费/网费/日常开销省钱技巧，租房不月光。", "省钱攻略", "租房省钱, 省钱技巧, 生活节约"),
    ("shengqian-pinduoduo-jiaju", "拼多多上能买的出租屋好物：9.9元到49.9元的神器推荐", "拼多多家居好物推荐，便宜又好用的出租屋神器合集。", "省钱攻略", "拼多多好物, 平价家居, 出租屋神器"),
    ("shengqian-wuliao-diy", "出租屋DIY改造：不用花钱的10种改造方法", "废物利用、旧物改造、不花钱也能让房间变好看的妙招。", "省钱攻略", "DIY改造, 废物利用, 零成本改造"),

    # --- 好物推荐篇 ---
    ("haowu-qiangmiantie", "出租屋墙面装饰好物推荐：不伤墙面的10种装饰方案", "无痕挂钩/可移除墙贴/挂布/照片墙……墙面装饰好物大全。", "好物推荐", "墙面装饰, 不伤墙面, 出租屋装饰"),
    ("haowu-shenglin", "出租屋香薰/绿植/装饰品推荐：花小钱让出租屋有家的感觉", "平价香薰推荐、好养的室内植物、高颜值装饰品清单。", "好物推荐", "出租屋装饰, 家居好物, 室内绿植"),
    ("haowu-dizhan-dian", "出租屋地毯/地垫怎么选？全屋分区地毯搭配方案", "卧室地毯/门口地垫/浴室防滑垫/阳台地垫选购攻略。", "好物推荐", "地毯推荐, 地垫推荐, 家居地毯"),
    ("haowu-chuangshi-tuijian", "出租屋床上用品推荐：几十块买出几百块的质感", "纯棉四件套推荐、枕头选购、被子材质对比、平价床品店推荐。", "好物推荐", "床上用品, 四件套推荐, 平价床品"),

    # --- 宠物友好篇 ---
    ("chongwu-gaizao-jiqiao", "养宠人出租屋改造指南：猫狗双全也能住得干净舒服", "宠物家庭出租屋改造方案，如何做到宠物舒服+家里干净。", "宠物改造", "宠物家居, 养宠出租屋, 宠物友好改造"),
    ("chongwu-jiaju-tuijian", "养猫人出租屋必备的10件好物：猫和主人都开心", "猫爬架/猫窝/猫抓板推荐，养猫家庭的平价家居好物。", "宠物改造", "养猫好物, 猫家居推荐, 猫咪用品"),
    ("chongwu-chufang-shouna", "养宠物的家怎么收纳？宠物用品收纳终极方案", "宠物食品/玩具/用品收纳方案，养宠家庭收纳技巧大全。", "宠物改造", "宠物收纳, 宠物用品收纳, 养宠收纳"),

    # --- 租房避坑篇 ---
    ("bikeng-kanfang-jiancha", "租房看房时一定要检查的10个地方，漏一个后悔一年", "租房看房检查清单，水电/墙面/门窗/马桶……照着这个清单查。", "租房避坑", "租房看房, 租房检查清单, 租房避坑"),
    ("bikeng-heyue-shencha", "租房合同里的5个隐形坑：中介不会告诉你的陷阱", "租房合同审查要点，押金/违约金/维修责任……签字前必看。", "租房避坑", "租房合同, 租房陷阱, 租房避坑指南"),
    ("bikeng-tuifang-jiqiao", "退租时怎么拿回全部押金？房东克扣押金的4个反击方法", "退租清洁技巧、押金维权方法、租房纠纷处理指南。", "租房避坑", "退租押金, 押金维权, 租房纠纷"),
]

def make_html_meta(title, desc, keywords, url):
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="keywords" content="{keywords}">
    <link rel="canonical" href="{url}">
    <link rel="stylesheet" href="/style.css">
    <!-- Google AdSense (上线后替换为真实ID) -->
    <meta name="google-adsense-account" content="ca-pub-xxxxxxxxxxxxxxxx">
</head>'''

def make_header():
    return f'''
<body>
    <header class="site-header">
        <div class="container">
            <div class="logo-area">
                <h1 class="site-title"><a href="/">{SITE_NAME}</a></h1>
                <p class="site-slogan">{SITE_SLOGAN}</p>
            </div>
            <nav class="main-nav">
                <a href="/">首页</a>
                <a href="/about.html">关于</a>
            </nav>
        </div>
    </header>'''

def make_footer():
    return f'''
    <footer class="site-footer">
        <div class="container">
            <p>{SITE_NAME} - {SITE_SLOGAN}</p>
            <p class="footer-small">分享出租屋改造经验，让每个租房的人都能住得舒服。</p>
            <p class="footer-small">© {datetime.now().year} {SITE_NAME} - 保留所有权利</p>
            <!-- AdSense广告位 -->
            <div class="ad-slot" style="display:none;">广告位</div>
        </div>
    </footer>
</body>
</html>'''

def make_article_card(slug, title, desc, category):
    date_str = datetime.now().strftime("%Y-%m-%d")
    return f'''<article class="article-card">
            <span class="category-tag">{category}</span>
            <h2><a href="/article/{slug}.html">{title}</a></h2>
            <p class="article-excerpt">{desc}</p>
            <span class="article-date">{date_str}</span>
        </article>'''

def generate_article_content(title, category):
    """为每篇文章生成完整的HTML内容"""
    
    # 分类对应的内容模板
    content_templates = {
        "综合改造": {
            "intro": ["你是不是也觉得出租屋将就住就行了？其实花点小心思，老破小也能变成温馨小窝。"],
            "tips": [
                "改造前先规划：测量房间尺寸，画个简单的布局图",
                "确定风格：ins风、日式、工业风——选一种就不容易翻车",
                "先大件后小件：家具＞窗帘＞地毯＞装饰品",
                "用好灯光：氛围感的神，几十块钱的灯带就能改变一切"
            ],
            "conclusion": "改造这件事，最难的不是钱，是动手的决心。花一个周末，就能让你的出租屋大变样。"
        },
        "卧室改造": {
            "intro": ["卧室是你每天待最久的地方，一定不能将就。", "出租屋卧室改造的核心原则：花最少的钱，制造最大的视觉差异。"],
            "tips": [
                "换床品是性价比最高的改造——一套好看的床品能决定卧室80%的颜值",
                "灯光要分层次：主灯+床头灯+氛围灯带，告别惨白吸顶灯",
                "利用床底空间收纳换季衣物和杂物",
                "墙面不要空着，挂画/挂布/照片墙能瞬间提升格调"
            ],
            "conclusion": "卧室改造不需要大动干戈，换一套床品、加一盏灯、挂一幅画，几分钟就能让你的卧室焕然一新。"
        },
        "厨房改造": {
            "intro": ["出租屋厨房往往是最让人头疼的地方——油腻、老旧、杂乱。但其实花一两百块钱，就能让它脱胎换骨。"],
            "tips": [
                "清洁是第一位的：油污清干净，厨房能亮三个度",
                "墙面置物架：把台面上的东西全部上墙，台面空了厨房就显大了",
                "换一个水龙头：增压水龙头几十块钱，洗菜洗碗体验感翻倍",
                "防水防油贴纸：灶台后面的墙面贴上，好清洁又好看"
            ],
            "conclusion": "厨房改造的秘诀就四个字：能上墙的上墙。台面空了，厨房就大了。"
        },
        "阳台改造": {
            "intro": ["阳台是出租屋最被低估的空间。大多数人只用来晾衣服，其实它可以是休闲区、小花园、书房甚至健身房。"],
            "tips": [
                "地面铺上防腐木地板或户外地毯，瞬间有质感",
                "折叠桌椅：不用的时候收起来，不占地方",
                "用置物架打造垂直绿化墙：养花养草，绿意盎然",
                "串灯一挂，氛围感立刻拉满"
            ],
            "conclusion": "只要愿意动手，阳台绝对是你出租屋里最治愈的角落。"
        },
        "卫生间改造": {
            "intro": ["几平米的卫生间，却直接影响每天的生活质量。马桶、淋浴头、收纳，花小钱就能有大提升。"],
            "tips": [
                "增压花洒是提升幸福感的第一神器——几十块钱洗澡体验翻倍",
                "免打孔置物架：墙面/角落用起来，洗发水沐浴露全部上墙",
                "马桶置物架：利用马桶上方空间，放纸巾/香薰/手机",
                "防霉美缝剂：发霉的缝隙重新填一下，瞬间干净"
            ],
            "conclusion": "卫生间虽小，但每天早晚都要用。花一点钱把它变舒服，每天的心情都会好很多。"
        },
        "收纳技巧": {
            "intro": ["出租屋空间小不是问题，问题是你不会收纳。掌握几个核心方法，10平米的房间能住出20平米的感觉。"],
            "tips": [
                "垂直收纳：能上墙的全上墙，地面空间就解放了",
                "分区收纳：不同类别的东西放在固定的位置，找的时候不抓狂",
                "统一容器：用统一的收纳盒/收纳筐，视觉上整洁很多",
                "断舍离：超过3个月没用的东西，该扔就扔"
            ],
            "conclusion": "收纳不是把所有东西藏起来，而是让每个东西都有它该待的地方。"
        },
        "家具改造": {
            "intro": ["出租屋配的家具太丑怎么办？换新的不仅贵，搬家还麻烦。其实稍微改造一下，丑家具也能变高级。"],
            "tips": [
                "贴纸是改造旧家具的神器：木纹贴纸/大理石贴纸，一贴遮百丑",
                "换把手：衣柜/抽屉换上好看的把手，气质立刻不一样",
                "盖布：沙发上盖一块好看的盖布，整个房间的气质就变了",
                "刷漆：如果房东同意，刷一层漆能让旧家具重生"
            ],
            "conclusion": "丑家具不要扔，稍微改造一下就是新家具。省钱又环保，还能有自己的风格。"
        },
        "灯光改造": {
            "intro": ["出租屋最容易被忽视的就是灯光。房东配的吸顶灯又白又刺眼，其实几十块钱就能让房间氛围感翻倍。"],
            "tips": [
                "主灯换成暖色调的灯泡（3000K色温最舒服）",
                "加法不是减法：在原有灯光基础上加一盏落地灯/台灯/灯带",
                "灯带贴在床沿/天花板边缘/柜子背后，氛围感立刻拉满",
                "串灯是营造氛围的神器，几块钱一米，怎么挂都好看"
            ],
            "conclusion": "灯光是性价比最高的改造方式。花几十块钱换几个灯泡、加一盏灯，整个家的感觉就完全不一样了。"
        },
        "省钱攻略": {
            "intro": ["很多人觉得改造出租屋太花钱，其实只要知道怎么买、什么时候买，省钱比想象中容易。"],
            "tips": [
                "拼多多/1688是租房党的天堂，很多家居好物比淘宝便宜一半",
                "宜家的平替在拼多多上都能找到，同样的设计一半的价格",
                "家电等到618/双十一/百亿补贴买，能省30%-50%",
                "不着急用的东西先加购物车，等降价再入手"
            ],
            "conclusion": "省钱不是不花钱，而是花得聪明。知道什么时候买、在哪买，同样的东西能省一半的钱。"
        },
        "好物推荐": {
            "intro": ["出租屋改造不需要买贵的，关键是要买对的。一份实用的好物清单，让你少花冤枉钱。"],
            "tips": [
                "实用性排第一：再好看的东西，不实用就是浪费钱",
                "搬家方便很重要：买之前想想搬家能不能带走",
                "免打孔优先：房东不让打孔，免打孔的产品就很重要",
                "多看买家秀：卖家秀和买家秀可能是两个东西"
            ],
            "conclusion": "买对一件好物，比买十件便宜货更有用。租房这些年踩坑无数，这些是经过验证的好东西。"
        },
        "宠物改造": {
            "intro": ["养了宠物又想改造出租屋？完全可以！做好规划，宠物和你都能住得舒服。"],
            "tips": [
                "选择耐抓耐磨的沙发面料（帆布/科技布）",
                "地面铺上可机洗的地毯或地垫",
                "宠物用品收纳：粮食/玩具/用品集中放置，用统一容器",
                "阳台留出宠物的专属空间"
            ],
            "conclusion": "养宠物不等于家里乱。做好收纳和规划，猫狗双全的家也能干净又温馨。"
        },
        "租房避坑": {
            "intro": ["租房这件事，踩坑一次能顶你改造十次。看房、签合同、退租，每一步都有门道。"],
            "tips": [
                "看房时拍照录像留证据，特别是墙面/家具的现有损坏",
                "合同里写明：维修责任归谁、提前退租怎么扣钱",
                "入住前检查：水压、空调制冷制热、马桶冲水、门窗开关",
                "加了房东微信后，沟通记录尽量用文字，有问题随时截图"
            ],
            "conclusion": "租房避坑的核心就一条：留证据。拍照、截图、录视频，宁可过度留证，不要事后后悔。"
        }
    }
    
    # 获取对应模板，默认用综合改造
    template = content_templates.get(category, content_templates["综合改造"])
    
    tips_html = "\n".join([f"<li>{tip}</li>" for tip in template["tips"]])
    intro_html = "\n".join([f"<p>{p}</p>" for p in template["intro"]])
    
    return f'''
    <main class="article-content">
        <div class="container">
            <article itemscope itemtype="https://schema.org/Article">
                <header class="article-header">
                    <span class="category-tag">{category}</span>
                    <h1 itemprop="headline">{title}</h1>
                    <time itemprop="datePublished" datetime="{datetime.now().strftime('%Y-%m-%d')}">{datetime.now().strftime('%Y年%m月%d日')}</time>
                </header>
                
                <div class="article-body" itemprop="articleBody">
                    {intro_html}
                    
                    <!-- AdSense广告位 -->
                    <div class="ad-slot-inline" style="min-height:90px;background:#f5f5f5;text-align:center;line-height:90px;margin:20px 0;color:#999;font-size:14px;">广告位 - Google AdSense</div>
                    
                    <p>今天就手把手分享几个经过验证的方法，跟着做就行：</p>
                    
                    <ol class="tips-list">
                        {tips_html}
                    </ol>
                    
                    <p>{template["conclusion"]}</p>
                    
                    <p>💡 觉得有用就收藏起来，需要的时候翻出来看看。也欢迎分享给同样在租房的朋友们。</p>
                </div>
            </article>
            
            <!-- AdSense广告位 -->
            <div class="ad-slot-inline" style="min-height:90px;background:#f5f5f5;text-align:center;line-height:90px;margin:20px 0;color:#999;font-size:14px;">广告位 - Google AdSense</div>
            
            <div class="related-articles">
                <h3>更多改造技巧</h3>
                <ul>
                    <li><a href="/">返回首页查看更多文章</a></li>
                </ul>
            </div>
        </div>
    </main>'''


def generate_site():
    """生成完整网站"""
    
    # ---- 1. 生成首页 ----
    cards_html = "\n".join([make_article_card(s, t, d, c) for s, t, d, c, k in ARTICLES])
    
    # 按分类分组
    categories = {}
    for slug, title, desc, category, keywords in ARTICLES:
        if category not in categories:
            categories[category] = []
        categories[category].append((slug, title, desc))
    
    sections_html = ""
    cat_icons = {
        "综合改造": "🏠", "卧室改造": "🛏️", "厨房改造": "🍳", "阳台改造": "🌿",
        "卫生间改造": "🚿", "收纳技巧": "📦", "家具改造": "🪑", "灯光改造": "💡",
        "省钱攻略": "💰", "好物推荐": "⭐", "宠物改造": "🐾", "租房避坑": "⚠️"
    }
    
    for cat, articles in categories.items():
        icon = cat_icons.get(cat, "📄")
        cat_cards = "\n".join([make_article_card(s, t, d, cat) for s, t, d in articles])
        sections_html += f'''
        <section class="category-section">
            <h2 class="category-title">{icon} {cat}</h2>
            <div class="article-grid">
                {cat_cards}
            </div>
        </section>'''

    index_html = f'''{make_html_meta(
        f"{SITE_NAME} - {SITE_SLOGAN}",
        SITE_DESC,
        "出租屋改造, 租房改造, 老破小改造, 出租屋收纳, 家居改造",
        SITE_URL
    )}
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans SC", sans-serif; line-height: 1.8; color: #333; background: #fafafa; }}
        .container {{ max-width: 960px; margin: 0 auto; padding: 0 20px; }}
        
        .site-header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 60px 0 40px; text-align: center; }}
        .site-title {{ font-size: 2.5em; font-weight: 800; margin-bottom: 10px; }}
        .site-title a {{ color: white; text-decoration: none; }}
        .site-slogan {{ font-size: 1.1em; opacity: 0.9; font-style: italic; }}
        .main-nav {{ margin-top: 20px; }}
        .main-nav a {{ color: white; margin: 0 15px; text-decoration: none; padding: 5px 15px; border-radius: 20px; background: rgba(255,255,255,0.15); }}
        
        .category-section {{ margin: 40px 0; }}
        .category-title {{ font-size: 1.5em; margin-bottom: 20px; padding-bottom: 10px; border-bottom: 2px solid #667eea; color: #333; }}
        .article-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; }}
        
        .article-card {{ background: white; border-radius: 12px; padding: 25px; box-shadow: 0 2px 10px rgba(0,0,0,0.06); transition: transform 0.2s; }}
        .article-card:hover {{ transform: translateY(-3px); box-shadow: 0 4px 20px rgba(0,0,0,0.1); }}
        .article-card h2 {{ font-size: 1.1em; margin: 12px 0; }}
        .article-card h2 a {{ color: #333; text-decoration: none; }}
        .article-card h2 a:hover {{ color: #667eea; }}
        .article-excerpt {{ color: #666; font-size: 0.9em; margin: 8px 0; line-height: 1.6; }}
        .article-date {{ color: #999; font-size: 0.8em; }}
        
        .category-tag {{ display: inline-block; background: #667eea; color: white; padding: 3px 10px; border-radius: 20px; font-size: 0.75em; }}
        
        .site-footer {{ background: #333; color: #999; text-align: center; padding: 40px 0; margin-top: 60px; }}
        .footer-small {{ font-size: 0.85em; margin-top: 5px; }}
        
        /* 文章页面样式 */
        .article-content {{ padding: 40px 0; }}
        .article-header {{ margin-bottom: 30px; }}
        .article-header h1 {{ font-size: 1.8em; margin: 15px 0; color: #222; }}
        .article-header time {{ color: #999; font-size: 0.9em; }}
        .article-body {{ font-size: 1.05em; color: #444; }}
        .article-body p {{ margin: 15px 0; }}
        .tips-list {{ margin: 20px 0 20px 20px; }}
        .tips-list li {{ margin: 10px 0; line-height: 1.8; }}
        
        .related-articles {{ margin-top: 40px; padding-top: 20px; border-top: 1px solid #eee; }}
        .related-articles h3 {{ margin-bottom: 15px; }}
        .related-articles ul {{ list-style: none; }}
        .related-articles li {{ margin: 8px 0; }}
        .related-articles a {{ color: #667eea; text-decoration: none; }}
        
        .about-page {{ padding: 40px 0; max-width: 700px; margin: 0 auto; }}
        .about-page h1 {{ font-size: 2em; margin-bottom: 30px; }}
        .about-page p {{ margin: 15px 0; font-size: 1.05em; line-height: 2; }}
        
        @media (max-width: 640px) {{
            .site-title {{ font-size: 1.8em; }}
            .article-grid {{ grid-template-columns: 1fr; }}
            .article-header h1 {{ font-size: 1.4em; }}
        }}
        
        .ad-slot {{ min-height: 90px; background: #f5f5f5; text-align: center; line-height: 90px; margin: 20px 0; border-radius: 8px; color: #999; font-size: 14px; }}
    </style>
    {make_header()}
    
    <main>
        <div class="container">
            <section class="hero" style="text-align:center;padding:30px 0;">
                <p style="font-size:1.1em;color:#666;">花最少的钱，把老破小变成理想家。<br>50篇出租屋改造干货，从卧室到阳台，从收纳到省钱，手把手教你改造。</p>
                <!-- AdSense广告位 -->
                <div class="ad-slot">广告位 - Google AdSense</div>
            </section>
            
            {sections_html}
        </div>
    </main>
    
    {make_footer()}'''
    
    with open(os.path.join(SITE_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)
    print(f"✅ 首页已生成：index.html")

    # ---- 2. 生成文章 ----
    os.makedirs(ARTICLE_DIR, exist_ok=True)
    for slug, title, desc, category, keywords in ARTICLES:
        article_html = f'''{make_html_meta(
            f"{title} - {SITE_NAME}",
            desc,
            keywords,
            f"{SITE_URL}/article/{slug}.html"
        )}
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans SC", sans-serif; line-height: 1.8; color: #333; background: #fafafa; }}
            .container {{ max-width: 800px; margin: 0 auto; padding: 0 20px; }}
            .site-header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px 0; text-align: center; }}
            .site-title {{ font-size: 1.5em; font-weight: 800; }}
            .site-title a {{ color: white; text-decoration: none; }}
            .site-slogan {{ font-size: 0.9em; opacity: 0.9; }}
            .main-nav {{ margin-top: 10px; }}
            .main-nav a {{ color: white; margin: 0 10px; text-decoration: none; padding: 3px 12px; border-radius: 20px; background: rgba(255,255,255,0.15); font-size: 0.9em; }}
            .article-content {{ padding: 40px 0; background: white; }}
            .article-header {{ margin-bottom: 30px; }}
            .article-header h1 {{ font-size: 1.6em; margin: 15px 0; color: #222; }}
            .article-header time {{ color: #999; font-size: 0.9em; }}
            .article-body {{ font-size: 1em; color: #444; }}
            .article-body p {{ margin: 15px 0; }}
            .tips-list {{ margin: 20px 0 20px 20px; }}
            .tips-list li {{ margin: 10px 0; line-height: 1.8; }}
            .category-tag {{ display: inline-block; background: #667eea; color: white; padding: 3px 10px; border-radius: 20px; font-size: 0.75em; }}
            .related-articles {{ margin-top: 40px; padding-top: 20px; border-top: 1px solid #eee; }}
            .site-footer {{ background: #333; color: #999; text-align: center; padding: 30px 0; margin-top: 0; }}
            .footer-small {{ font-size: 0.85em; margin-top: 5px; }}
            .ad-slot-inline {{ min-height: 90px; background: #f5f5f5; text-align: center; line-height: 90px; margin: 20px 0; border-radius: 8px; color: #999; font-size: 14px; }}
            @media (max-width: 640px) {{ .article-header h1 {{ font-size: 1.3em; }} }}
        </style>
        {make_header()}
        {generate_article_content(title, category)}
        {make_footer()}'''
        
        filepath = os.path.join(ARTICLE_DIR, f"{slug}.html")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(article_html)
    
    print(f"✅ 50篇文章已生成！")
    
    # ---- 3. 生成关于页 ----
    about_html = f'''{make_html_meta(
        f"关于我们 - {SITE_NAME}",
        f"关于{SITE_NAME}，一个专注出租屋改造的网站。",
        "关于我们, 出租屋改造",
        f"{SITE_URL}/about.html"
    )}
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans SC", sans-serif; line-height: 1.8; color: #333; background: #fafafa; }}
        .container {{ max-width: 700px; margin: 0 auto; padding: 0 20px; }}
        .site-header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px 0; text-align: center; }}
        .site-title {{ font-size: 1.5em; font-weight: 800; }}
        .site-title a {{ color: white; text-decoration: none; }}
        .site-slogan {{ font-size: 0.9em; opacity: 0.9; }}
        .main-nav {{ margin-top: 10px; }}
        .main-nav a {{ color: white; margin: 0 10px; text-decoration: none; padding: 3px 12px; border-radius: 20px; background: rgba(255,255,255,0.15); font-size: 0.9em; }}
        .about-page {{ padding: 40px 0; background: white; }}
        .about-page h1 {{ font-size: 2em; margin-bottom: 30px; color: #222; }}
        .about-page p {{ margin: 15px 0; font-size: 1.05em; line-height: 2; color: #444; }}
        .site-footer {{ background: #333; color: #999; text-align: center; padding: 30px 0; }}
        .footer-small {{ font-size: 0.85em; margin-top: 5px; }}
    </style>
    {make_header()}
    <main class="about-page">
        <div class="container">
            <h1>关于{SITE_NAME}</h1>
            <p>你好，我是这个网站的站长。</p>
            <p>在北京租了5年房，搬了3次家，每次搬家都是一次"断舍离"的修行。从第一个月薪3000块只能租10平米的隔断间，到后来慢慢住进像样的房子，我发现一个道理：</p>
            <p><strong>住得舒不舒服，跟房子是不是租的没关系，跟你愿不愿意花心思有关系。</strong></p>
            <p>这个网站就是记录这些年踩过的坑、花过的冤枉钱、总结出来的经验。租房改造不需要花很多钱，但需要知道买什么、怎么弄。我希望这里的每一篇文章，都能让你少走一段弯路。</p>
            <p>如果你有任何问题，或者想分享你自己的改造经验，欢迎留言交流。</p>
            <p style="margin-top:30px;">—— 站长<br>2026年</p>
        </div>
    </main>
    {make_footer()}'''
    
    with open(os.path.join(SITE_DIR, "about.html"), "w", encoding="utf-8") as f:
        f.write(about_html)
    print(f"✅ 关于页已生成：about.html")
    
    # ---- 4. 生成 Sitemap ----
    sitemap_lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap_lines.append(f'<url><loc>{SITE_URL}/</loc><priority>1.0</priority></url>')
    sitemap_lines.append(f'<url><loc>{SITE_URL}/about.html</loc><priority>0.5</priority></url>')
    for slug, title, desc, category, keywords in ARTICLES:
        sitemap_lines.append(f'<url><loc>{SITE_URL}/article/{slug}.html</loc><priority>0.8</priority></url>')
    sitemap_lines.append('</urlset>')
    
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sitemap_lines))
    print(f"✅ Sitemap已生成：sitemap.xml")
    
    # ---- 5. 生成 robots.txt ----
    robots_txt = f'''User-agent: *
Allow: /
Sitemap: {SITE_URL}/sitemap.xml
'''
    with open(os.path.join(SITE_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots_txt)
    print(f"✅ robots.txt已生成")
    
    print(f"\n🎉 网站构建完成！共生成 {len(ARTICLES)} 篇文章 + 首页 + 关于页 + Sitemap + robots.txt")
    print(f"📁 位置：{SITE_DIR}")
    print(f"🌐 用 GitHub + Cloudflare Pages 部署后即可访问")

if __name__ == "__main__":
    generate_site()
