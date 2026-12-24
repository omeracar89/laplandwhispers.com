"""Käännökset: englanti -> (fi, ja, zh, ko, ar).

Avain on sivun tekstisolmu tai attribuutti täsmälleen sellaisena kuin se on englanninkielisellä sivulla.
"tagi|teksti" ohittaa pelkän tekstin, jos sama sana tarvitsee eri käännöksen eri paikassa.
None = jätetään ennalleen kaikilla kielillä.
"""
ORDER = ('fi', 'ja', 'zh', 'ko', 'ar')

KEEP = {'Lapland Whispers', 'Lapland', 'Whispers', 'Kilpisjärvi', 'Inari', 'Live', 'Instagram', 'EN',
        'service@laplandwhispers.com', '2', '3', '4', '5', '6', '7', '8'}

T = {
    # ------------------------------------------------------------ titles and descriptions
    'Lapland Whispers – Private log villa in Kilpisjärvi, Finnish Lapland': (
        'Lapland Whispers – Yksityinen hirsihuvila Kilpisjärvellä',
        'Lapland Whispers – キルピスヤルヴィの一棟貸しログヴィラ｜フィンランド・ラップランド',
        'Lapland Whispers – 芬兰拉普兰基尔皮斯耶尔维（Kilpisjärvi）私人原木别墅',
        'Lapland Whispers – 핀란드 라플란드 킬피스얘르비의 프라이빗 통나무 빌라',
        'Lapland Whispers – فيلا خشبية خاصة في كيلبيسيارفي، لابلاند الفنلندية'),
    'A private log villa for six under Saana fell in Kilpisjärvi, two to two and a half hours from Tromsø, and an off-grid A-frame by a lake in Inari.': (
        'Yksityinen hirsihuvila kuudelle Saanan juurella Kilpisjärvellä, kahden tai kahden ja puolen tunnin ajomatkan päässä Tromssasta, ja sähköverkon ulkopuolinen A-frame järven rannalla Inarissa.',
        'キルピスヤルヴィ、サーナ山の麓に建つ6名様までの一棟貸しログヴィラ。トロムソから車で2時間から2時間半。イナリの湖畔には、オフグリッドのAフレームも。',
        '基尔皮斯耶尔维萨纳山脚下的私人原木别墅，可住六人，距特罗姆瑟两到两个半小时车程；另有一座位于伊纳里湖畔的离网A字形木屋。',
        '킬피스얘르비 사나산 아래 자리한 6인용 프라이빗 통나무 빌라. 트롬쇠에서 차로 2시간에서 2시간 반. 이나리 호숫가에는 오프그리드 A프레임이 있습니다.',
        'فيلا خشبية خاصة لستة أشخاص عند سفح جبل سانا في كيلبيسيارفي، على بُعد ساعتين إلى ساعتين ونصف من ترومسو، وكوخ على شكل حرف A خارج شبكة الكهرباء على ضفة بحيرة في إيناري.'),
    'Inari – an off-grid A-frame for projects | Lapland Whispers': (
        'Inari – A-frame erämaassa projekteille | Lapland Whispers',
        'イナリ – プロジェクトのためのオフグリッドAフレーム | Lapland Whispers',
        '伊纳里 – 为创作项目开放的离网A字形木屋 | Lapland Whispers',
        '이나리 – 프로젝트를 위한 오프그리드 A프레임 | Lapland Whispers',
        'إيناري – كوخ خارج الشبكة للمشاريع | Lapland Whispers'),
    'An off-grid A-frame cabin alone in old forest by a lake in Inari, Finnish Lapland. Wood stove, solar power, sauna cabin on the shore. Hosted for two or three projects a year.': (
        'Sähköverkon ulkopuolinen A-frame yksin vanhassa metsässä järven rannalla Inarissa. Puuhella, aurinkosähkö ja saunamökki rannassa. Avaamme sen kahdelle tai kolmelle projektille vuodessa.',
        'フィンランド・ラップランド、イナリの古い森の湖畔に一棟だけ建つオフグリッドのAフレーム。薪ストーブ、太陽光発電、岸辺のサウナ小屋。年に2、3件のプロジェクトだけを迎えます。',
        '芬兰拉普兰伊纳里，古老森林中湖畔独立的离网A字形木屋。柴火炉、太阳能、岸边的桑拿小屋。每年只接待两三个项目。',
        '핀란드 라플란드 이나리, 오래된 숲속 호숫가에 홀로 선 오프그리드 A프레임. 장작 스토브, 태양광 전기, 물가의 사우나 오두막. 한 해에 두세 개의 프로젝트만 맞이합니다.',
        'كوخ على شكل حرف A خارج شبكة الكهرباء، وحيد في غابة عتيقة على ضفة بحيرة في إيناري، لابلاند الفنلندية. موقد حطب وطاقة شمسية وكوخ ساونا على الضفة. نستضيف فيه مشروعين أو ثلاثة في السنة.'),
    'Privacy notice | Lapland Whispers': (
        'Tietosuojaseloste | Lapland Whispers', 'プライバシーについて | Lapland Whispers', '隐私声明 | Lapland Whispers',
        '개인정보 안내 | Lapland Whispers', 'إشعار الخصوصية | Lapland Whispers'),
    'How Lapland Whispers handles the details you send through this website.': (
        'Miten Lapland Whispers käsittelee tämän sivuston kautta lähettämiäsi tietoja.',
        'このウェブサイトからお送りいただいた情報の取り扱いについて。',
        'Lapland Whispers 如何处理您通过本网站提交的信息。',
        '이 웹사이트로 보내주신 정보를 Lapland Whispers가 어떻게 다루는지 안내합니다.',
        'كيف تتعامل Lapland Whispers مع البيانات التي ترسلها عبر هذا الموقع.'),

    # ------------------------------------------------------------ header, footer, shared
    'Film': ('Filmi', 'フィルム', '影片', '필름', 'الفيلم'),
    'Sections': ('Osiot', 'セクション', '页面导航', '섹션', 'الأقسام'),
    'Language': ('Kieli', '言語', '语言', '언어', 'اللغة'),
    'Request dates': ('Kysy ajankohtaa', '日程を問い合わせる', '咨询日期', '일정 문의하기', 'اطلب تواريخك'),
    'Kilpisjärvi and Inari, Finnish Lapland': (
        'Kilpisjärvi ja Inari, Suomen Lappi', 'フィンランド・ラップランド、キルピスヤルヴィとイナリ', '芬兰拉普兰，基尔皮斯耶尔维与伊纳里',
        '핀란드 라플란드, 킬피스얘르비와 이나리', 'كيلبيسيارفي وإيناري، لابلاند الفنلندية'),
    'Live stream': ('Livekuva', 'ライブ配信', '实时直播', '라이브 영상', 'بث مباشر'),
    'Privacy': ('Tietosuoja', 'プライバシー', '隐私', '개인정보', 'الخصوصية'),
    'Privacy notice': ('Tietosuojaseloste', 'プライバシーについて', '隐私声明', '개인정보 안내', 'إشعار الخصوصية'),

    # ------------------------------------------------------------ home: film
    'Lapland Whispers film. Saana fell and the far north of Lapland through one year.': (
        'Lapland Whispers -filmi. Saana ja pohjoisin Lappi yhden vuoden aikana.',
        'Lapland Whispersのフィルム。サーナ山と最北のラップランド、その一年。',
        'Lapland Whispers 影片：萨纳山与拉普兰极北之地的一年。',
        'Lapland Whispers 필름. 사나산과 라플란드 최북단의 한 해.',
        'فيلم Lapland Whispers: جبل سانا وأقصى شمال لابلاند على مدار عام.'),
    'The quiet side of Lapland.': ('Lapin hiljainen puoli.', 'ラップランドの、静かな側へ。', '拉普兰安静的一面。', '라플란드의 고요한 쪽.', 'الجانب الهادئ من لابلاند.'),
    'Watch the film with sound': ('Katso filmi äänen kanssa', '音声つきでフィルムを見る', '有声观看影片', '소리와 함께 필름 보기', 'شاهد الفيلم بالصوت'),

    # ------------------------------------------------------------ home: the question
    'Do you want to just visit Lapland,': ('Haluatko vain käydä Lapissa', 'ラップランドを、ただ訪れますか。', '您只想到此一游，', '라플란드를 그저 다녀가시겠습니까,', 'هل تريد أن تزور لابلاند فحسب،'),
    'or immerse yourself in it?': ('vai uppoutua siihen?', 'それとも、深く浸りますか。', '还是想真正沉浸在拉普兰？', '아니면 그 안에 깊이 머무시겠습니까?', 'أم أن تنغمس فيها؟'),

    # ------------------------------------------------------------ home: one day in December
    'Snow-covered Saana in blue winter light, its summit pink, village lights below and the house in front with its window lit': ('Luminen Saana sinisessä talvivalossa, huippu vaaleanpunaisena, alhaalla kylän valot ja edessä talo, jonka ikkunassa on valo', '青い冬の光に包まれた雪のサーナ山。山頂は淡い桃色に染まり、ふもとに村の灯り、手前に窓の灯った家', '蓝色冬日微光中的雪山萨纳，山顶泛着粉色，山下是村庄灯火，近处是亮着窗的房子', '푸른 겨울빛 속 눈 덮인 사나산, 분홍빛 정상 아래 마을 불빛과 창에 불이 켜진 집', 'جبل سانا المغطى بالثلج في ضوء شتوي أزرق وقمته وردية، وأضواء القرية أسفله والمنزل في المقدمة بنافذة مضاءة'),

    # ------------------------------------------------------------ home: the year
    'Polar night': ('Kaamos', '極夜', '极夜', '극야', 'الليل القطبي'),
    'December to early January': ('Joulukuusta tammikuun alkuun', '12月から1月上旬', '12月至1月上旬', '12월부터 1월 초', 'ديسمبر حتى أوائل يناير'),
    'Snow and long light': ('Hanget ja pitkä valo', '雪と長い光', '积雪与漫长日光', '눈과 긴 햇빛', 'الثلج والضوء الطويل'),
    'March to May': ('Maaliskuusta toukokuuhun', '3月から5月', '3月至5月', '3월부터 5월', 'مارس حتى مايو'),
    'Midnight sun': ('Yötön yö', '白夜', '午夜太阳', '백야', 'شمس منتصف الليل'),
    'Late May to late July': ('Toukokuun lopulta heinäkuun loppupuolelle', '5月下旬から7月下旬', '5月下旬至7月下旬', '5월 하순부터 7월 하순', 'أواخر مايو حتى أواخر يوليو'),
    'Autumn colour': ('Ruska', '紅葉', '秋色', '단풍', 'ألوان الخريف'),
    'September': ('Syyskuu', '9月', '9月', '9월', 'سبتمبر'),

    # ------------------------------------------------------------ Inari: the year outside
    'A small river in thick fog, pines on the bank and yellow autumn sedge': (
        'Pieni joki sakeassa sumussa, mäntyjä rannalla ja kellertävää syyssaraa', '濃い霧の中の小さな川。岸辺の松と黄色く色づいた秋のスゲ', '浓雾中的小河，岸边的松树与秋日泛黄的莎草', '짙은 안개 속의 작은 강, 강가의 소나무와 노랗게 물든 가을 사초', 'نهر صغير في ضباب كثيف، وأشجار صنوبر على الضفة وعشب سعادى أصفر خريفي'),

    'Saana fell in autumn colours reflected in a still lake, seen through yellow birch leaves': (
        'Ruskan värinen Saana heijastuu tyyneen järveen, etualalla keltaisia koivunlehtiä', '黄色い白樺の葉越しに見る、静かな湖に映る紅葉のサーナ山', '透过金黄的桦树叶，看秋色中的萨纳山倒映在平静的湖面', '노란 자작나무 잎 사이로 보이는, 잔잔한 호수에 비친 단풍 든 사나산', 'سانا بألوان الخريف منعكسًا في بحيرة ساكنة، من خلال أوراق بتولا صفراء'),
    'A white reindeer with velvet antlers on a green slope below Saana, cloud resting on the summit': (
        'Valkoinen poro, sarvet nahassa, vihreällä rinteellä Saanan alla, pilvi lepää huipulla', '雲のかかるサーナ山の麓、緑の斜面に立つ袋角の白いトナカイ', '萨纳山下的绿坡上，一头长着茸角的白色驯鹿，山顶云雾缭绕', '구름이 걸린 사나산 아래 초록 비탈에 선, 벨벳 뿔의 흰 순록', 'رنّة بيضاء بقرون مخملية على منحدر أخضر أسفل سانا، وغيمة تستقر على القمة'),
    'A yellow full moon in a violet and blue sky over snow-covered forest': (
        'Keltainen täysikuu violetinsinisellä taivaalla lumisen metsän yllä', '雪に覆われた森の上、紫と青の空に浮かぶ黄色い満月', '积雪森林之上，紫蓝色天空中的一轮黄色满月', '눈 덮인 숲 위, 보랏빛과 푸른빛 하늘에 뜬 노란 보름달', 'بدر أصفر في سماء بنفسجية وزرقاء فوق غابة مكسوة بالثلج'),

    # ------------------------------------------------------------ lighter pages, December 2026
    'Two unique places in the far north of Lapland.': ('Kaksi uniikkia kohdetta pohjoisimmassa Lapissa.', 'ラップランド最北部にある、二つの特別な滞在先。', '拉普兰最北端的两处独特居所。', '라플란드 최북단의 특별한 두 곳.', 'مكانان فريدان في أقصى شمال لابلاند.'),
    'Kilpisjärvi and Inari are further north than most people go. Your journey to the most authentic Lapland starts here.': ('Kilpisjärvi ja Inari ovat pohjoisempana kuin minne useimmat matkaavat. Matkasi aitoimpaan Lappiin alkaa tästä.', 'キルピスヤルヴィとイナリは、多くの旅行者が訪れる場所よりもさらに北にあります。本物のラップランドへの旅は、ここから始まります。', '基尔皮斯耶尔维和伊纳里比大多数人到过的地方更靠北。通往最本真拉普兰的旅程，从这里开始。', '킬피스얘르비와 이나리는 대부분의 여행자가 가는 곳보다 더 북쪽에 있습니다. 가장 진정한 라플란드로 가는 여정이 여기서 시작됩니다.', 'تقع كيلبيسيارفي وإيناري أبعد شمالًا مما يصل إليه معظم الناس. من هنا تبدأ رحلتكم إلى لابلاند الأكثر أصالة.'),
    'Saana fell in autumn colours.': ('Saanatunturi syksyn ruskassa.', '紅葉に染まるサーナ山。', '秋色中的萨纳山。', '가을빛으로 물든 사나산.', 'جبل سانا بألوان الخريف.'),
    'A crescent moon in a violet and rose sky over the frozen lake, lit cabin windows in the snow below': (
        'Kuunsirppi violetin ja roosan sävyisellä taivaalla jäätyneen järven yllä, alhaalla lumessa mökkien valaistuja ikkunoita', '凍った湖の上、菫色と薔薇色の空に浮かぶ三日月。眼下の雪の中に灯る家々の窓', '冰封湖面上空，紫色与玫瑰色天幕中的一弯新月，下方雪地里亮着小屋的窗', '얼어붙은 호수 위 보랏빛과 장밋빛 하늘의 초승달, 아래 눈 속에 불 켜진 오두막 창문들', 'هلال في سماء بنفسجية ووردية فوق البحيرة المتجمدة، وفي الأسفل نوافذ أكواخ مضاءة وسط الثلج'),
    'Polar night can be the most atmospheric time in Lapland.': ('Kaamos voi olla tunnelmallisinta aikaa Lapissa.', '極夜は、ラップランドで最も趣のある季節かもしれません。', '极夜，或许是拉普兰最有氛围的时节。', '극야는 라플란드에서 가장 운치 있는 시기일지도 모릅니다.', 'قد يكون الليل القطبي أكثر الأوقات سحرًا في لابلاند.'),
    'The living room: a fire in the hanging stove against a grey stone wall, sheepskins on low chairs, a long stone table': (
        'Olohuone: tuli riipputakassa harmaan kiviseinän edessä, lampaantaljoja matalilla tuoleilla, pitkä kivipöytä', 'リビング。灰色の石壁の前の吊り下げ式暖炉に火が燃え、低い椅子には羊の毛皮、長い石のテーブル', '客厅：灰色石墙前的悬挂式壁炉燃着火，矮椅上铺着羊皮，一张长石桌', '거실: 회색 돌벽 앞 매달린 난로의 불, 낮은 의자 위의 양털, 긴 돌 테이블', 'غرفة المعيشة: نار في الموقد المعلّق أمام جدار حجري رمادي، وجلود خراف على كراسٍ منخفضة، وطاولة حجرية طويلة'),
    'Steam rising in turquoise light from the outdoor hot tub under a starry sky': (
        'Höyry nousee turkoosissa valossa ulkopaljusta tähtitaivaan alla', '星空の下、ターコイズ色の光に照らされて屋外のホットタブから立ちのぼる湯気', '星空下，户外热水浴桶在青绿色灯光中升起蒸汽', '별이 뜬 하늘 아래, 야외 온수 욕조에서 청록빛 속에 피어오르는 김', 'بخار يتصاعد في ضوء فيروزي من حوض الاستحمام الساخن الخارجي تحت سماء مرصّعة بالنجوم'),
    'A new log villa, minutes from the village.': ('Uusi hirsihuvila, kylälle on muutama minuutti.', '新築のログヴィラ。村まではほんの数分です。', '全新的原木别墅，距村庄只有几分钟。', '새로 지은 통나무 빌라. 마을까지 몇 분 거리입니다.', 'فيلا خشبية جديدة، على بُعد دقائق من القرية.'),
    'Highlights of the Lapland year': ('Lapin vuoden kohokohdat', 'ラップランドの一年の見どころ', '拉普兰一年中的精彩时刻', '라플란드 한 해의 하이라이트', 'أبرز محطات السنة في لابلاند'),
    'June is the season of the midnight sun – it stays in the sky all night for weeks.': ('Kesäkuu on yöttömän yön aikaa – aurinko viipyy taivaalla läpi yön useita viikkoja.', '六月は白夜の季節。何週間も、太陽は一晩中空にとどまります。', '六月是极昼的季节，一连数周，太阳整夜停留在天空。', '6월은 백야의 계절입니다. 몇 주 동안 해가 밤새 하늘에 머뭅니다.', 'يونيو موسم شمس منتصف الليل، إذ تبقى الشمس في السماء طوال الليل لأسابيع.'),
    'An off-grid A-frame by a lake, available only a few times a year. The place for a once-in-a-lifetime experience in true wilderness.': ('A-frame järven rannalla, sähköverkon ulkopuolella. Käytettävissä yksittäisiä kertoja vuodessa. Järjestät täällä kerran elämässä ‑kokemuksen aidossa erämaaympäristössä.', '湖畔に建つ、オフグリッドのAフレーム。ご利用いただけるのは年に数回だけ。本物の原野で、一生に一度の体験を。', '湖畔的离网 A 字形木屋，每年仅开放寥寥几次。在真正的荒野中，成就一生一次的体验。', '호숫가의 오프그리드 A프레임. 1년에 단 몇 번만 이용할 수 있습니다. 진정한 야생에서 평생 한 번뿐인 경험을 만들어 보세요.', 'منزل على شكل حرف A على ضفة بحيرة وخارج شبكة الكهرباء، متاح مرات قليلة في السنة فقط. هنا تعيشون تجربة العمر في برية حقيقية.'),
    'The house is ours, and it is yours alone while you stay. Ideal for individually tailored holidays.': ('Talo on meidän, ja vierailusi ajan se on vain teidän. Soveltuu yksilöllisesti räätälöidyille lomamatkoille.', 'この家は私たちのもの。ご滞在中は、お客様だけの家です。お一人おひとりに合わせた旅に最適です。', '这座房子属于我们，而您入住期间，它只属于您。非常适合为您量身定制的假期。', '이 집은 저희의 집이며, 머무시는 동안은 오롯이 여러분만의 집입니다. 맞춤형 휴가에 잘 어울립니다.', 'المنزل لنا، وهو لكم وحدكم طوال إقامتكم. مناسب للعطلات المصمّمة خصيصًا لكم.'),
    'Tell us when you would like to come and how many you are. We will reply with a price.': (
        'Kerro, milloin haluaisit tulla ja montako teitä on. Vastaamme ja kerromme hinnan.', 'ご希望の時期と人数をお知らせください。料金をお返事します。', '请告诉我们您想何时来、一行几人。我们会回复价格。', '언제, 몇 분이 오고 싶으신지 알려주세요. 요금을 답해 드립니다.', 'أخبرونا متى تودّون القدوم وكم عددكم. وسنردّ عليكم بالسعر.'),
    'An off-grid A-frame by a lake, in old forest.': ('A-frame vanhassa metsässä järven rannalla, sähköverkon ulkopuolella.', '古い森の湖畔に建つ、オフグリッドのAフレーム。', '古老森林中、湖畔的离网A字形木屋。', '오래된 숲속, 호숫가의 오프그리드 A프레임.', 'كوخ على شكل حرف A في غابة عتيقة على ضفة بحيرة، خارج شبكة الكهرباء.'),
    'Wood for the stove, water from the well.': ('Puut uuniin, vesi kaivosta.', '薪をくべ、井戸から水を汲む。', '炉中添柴，井里打水。', '난로에는 장작을, 물은 우물에서.', 'حطب للموقد، وماء من البئر.'),
    'We host two or three projects here each year: shoots, workshops, small retreats.': (
        'Otamme tänne vuosittain kaksi tai kolme projektia: kuvauksia, työpajoja ja pieniä retriittejä.', '毎年2、3件のプロジェクトをお迎えしています。撮影、ワークショップ、少人数のリトリートなど。', '我们每年在此接待两三个项目：拍摄、工作坊、小型静修。', '해마다 두세 건의 프로젝트를 맞이합니다. 촬영, 워크숍, 소규모 리트릿입니다.', 'نستضيف هنا كل سنة مشروعين أو ثلاثة: جلسات تصوير وورش عمل وخلوات صغيرة.'),
    'The sauna is on.': ('Sauna on lämpiämässä.', 'サウナに火が入りました。', '桑拿正热。', '사우나에 불을 지폈습니다.', 'الساونا دافئة.'),
    'Autumn.': ('Syksy.', '秋。', '秋天。', '가을.', 'الخريف.'),
    'Early January.': ('Tammikuun alku.', '一月のはじめ。', '一月初。', '1월 초.', 'أوائل يناير.'),
    'Good to know': ('Hyvä tietää', '知っておいていただきたいこと', '入住须知', '알아두실 점', 'معلومات مفيدة'),
    'Tell us what you would do here, when, and with how many people.': (
        'Kerro, mitä tekisit täällä, milloin ja kuinka monen kanssa.', 'ここで何を、いつ、何名でなさりたいかをお聞かせください。', '请告诉我们您想在这里做什么、何时来、多少人。', '이곳에서 무엇을, 언제, 몇 명이 함께하고 싶으신지 알려주세요.', 'أخبرونا بما تودّون القيام به هنا، ومتى، ومع كم شخص.'),

    # ------------------------------------------------------------ home: the house
    'A Scandinavian log villa in Kilpisjärvi': ('Skandinaavinen hirsihuvila Kilpisjärvellä', 'キルピスヤルヴィの北欧風ログヴィラ', '基尔皮斯耶尔维的北欧原木别墅', '킬피스얘르비의 스칸디나비아식 통나무 빌라', 'فيلا خشبية إسكندنافية في كيلبيسيارفي'),
    'Guests': ('Vieraita', '定員', '入住人数', '인원', 'الضيوف'),
    'Six + 2': ('Kuusi + 2', '6名＋2名', '6 + 2 位', '6명 + 2명', 'ستة + 2'),
    'Bedrooms': ('Makuuhuoneita', '寝室', '卧室', '침실', 'غرف النوم'),
    'Two, and a sleeping loft': ('Kaksi ja makuuparvi', '2室とロフト', '两间，另有睡眠阁楼', '2개와 침실 다락', 'غرفتان وعلّية للنوم'),
    'Size': ('Koko', '広さ', '面积', '면적', 'المساحة'),
    '91 m² on two floors': ('91 m² kahdessa kerroksessa', '91㎡、2フロア', '91平方米，两层', '91㎡, 2개 층', '91 م² على طابقين'),
    'Outside': ('Ulkona', '屋外', '室外', '실외', 'في الخارج'),
    'Hot tub, glazed terraces': ('Palju, lasitetut terassit', '屋外ホットタブ、ガラス張りのテラス', '户外热水浴池、玻璃露台', '온수 욕조, 유리 테라스', 'حوض ماء ساخن وشرفات زجاجية'),
    'dt|Inside': ('Sisällä', '屋内', '室内', '실내', 'في الداخل'),
    'Fireplace, fully equipped kitchen': ('Takka, täysin varusteltu keittiö', '暖炉、設備の整ったキッチン', '壁炉、设备齐全的厨房', '벽난로, 모든 설비를 갖춘 주방', 'مدفأة ومطبخ مجهّز بالكامل'),
    'Bed under the timber gable of the sleeping loft': ('Sänky makuuparven puisen päädyn alla', 'ロフトの木の切妻屋根の下に置かれたベッド', '睡眠阁楼木质山墙下的床', '침실 다락의 목재 박공 아래 놓인 침대', 'سرير تحت السقف الخشبي المائل لعلّية النوم'),

    # ------------------------------------------------------------ home: second house, credits
    'From the air at dusk: a lit A-frame cabin and its sauna cabin alone in snow-covered forest, smoke rising from the chimney': (
        'Ilmakuva hämärässä: valaistu A-frame ja saunamökki yksin lumisessa metsässä, savu nousee piipusta', '夕暮れの空撮。雪の森に、灯りのともるAフレームとサウナ小屋だけが建ち、煙突から煙が昇る', '黄昏航拍：积雪森林中独立的A字形木屋与桑拿小屋亮着灯，烟囱升起炊烟', '해질녘 항공 사진: 눈 덮인 숲에 홀로 불을 밝힌 A프레임과 사우나 오두막, 굴뚝에서 피어오르는 연기', 'من الجو عند الغسق: كوخ مضاء على شكل حرف A وكوخ الساونا وحيدان في غابة مكسوة بالثلج، والدخان يتصاعد من المدخنة'),
    'A-frame': ('A-frame', 'Aフレーム', 'A 字形木屋', 'A프레임', 'منزل على شكل حرف A'),
    'h1|Inari': ('Inari', 'イナリ', '伊纳里', '이나리', 'إيناري'),
    'h2|Inari': ('Inari', 'イナリ', '伊纳里', '이나리', 'إيناري'),
    'Discover the Inari A-frame': ('Tutustu Inarin A-frameen', 'イナリのAフレームを見る', '了解伊纳里的 A 字形木屋', '이나리 A프레임 둘러보기', 'اكتشف منزل إيناري على شكل حرف A'),
    'A private house': ('Yksityinen talo', '一軒の私邸', '一座私宅', '개인의 집', 'منزل خاص'),
    'Getting here': ('Saapuminen', 'アクセス', '如何抵达', '오시는 길', 'كيفية الوصول'),
    'Fly to': ('Lennä', '空港', '飞往', '도착 공항', 'المطار'),
    'Tromsø, Norway': ('Tromssaan, Norjaan', 'ノルウェー、トロムソ', '挪威特罗姆瑟', '노르웨이 트롬쇠', 'ترومسو، النرويج'),
    'By road': ('Ajomatka', '車で', '车程', '차로', 'بالسيارة'),
    'Two to two and a half hours': ('2–2,5 tuntia', '2時間から2時間半', '两到两个半小时', '2시간에서 2시간 반', 'ساعتان إلى ساعتين ونصف'),
    'Border': ('Raja', '国境', '边境', '국경', 'الحدود'),
    'Inside Schengen. Carry ID.': ('Schengen-alueen sisällä. Ota henkilötodistus mukaan.', 'シェンゲン圏内。パスポートをご携帯ください。', '申根区内。请随身携带护照。', '솅겐 지역 내. 여권을 지참하세요.', 'داخل منطقة شنغن. احملوا جواز السفر.'),
    'Transfer': ('Kuljetus', '移動手段', '交通', '이동', 'التنقّل'),
    'Rental car or pre-booked taxi': ('Vuokra-auto tai ennakkoon varattu taksi', 'レンタカーまたは事前予約のタクシー', '租车或提前预订的出租车', '렌터카 또는 예약 택시', 'سيارة مستأجرة أو تاكسي محجوز مسبقًا'),

    # ------------------------------------------------------------ forms
    'Request your dates': ('Kysy ajankohtaa', 'ご希望の日程をお知らせください', '咨询您的日期', '원하시는 일정을 알려주세요', 'اطلب تواريخك'),
    'Or write to': ('Tai kirjoita osoitteeseen', 'メールでも承ります：', '或写信至', '이메일로도 보내실 수 있습니다:', 'أو راسلونا على'),
    'Name': ('Nimi', 'お名前', '姓名', '이름', 'الاسم'),
    'Email': ('Sähköposti', 'メールアドレス', '电子邮箱', '이메일', 'البريد الإلكتروني'),
    'House': ('Talo', '家', '房子', '집', 'المنزل'),
    'Inari, by arrangement': ('Inari, sopimuksen mukaan', 'Inari（要相談）', 'Inari（需另行商定）', 'Inari (별도 협의)', 'Inari، بالاتفاق'),
    'label|Guests': ('Vieraita', '人数', '人数', '인원', 'عدد الضيوف'),
    'Preferred dates': ('Toivottu ajankohta', 'ご希望の日程', '希望的日期', '희망 일정', 'التواريخ المفضلة'),
    'Country': ('Maa', '国', '国家/地区', '국가', 'البلد'),
    'Leave this empty': ('Jätä tämä tyhjäksi', 'この欄は空のままにしてください', '请将此处留空', '이 칸은 비워 두세요', 'اترك هذا الحقل فارغًا'),
    'We use these details only to answer you.': ('Käytämme tietoja vain vastataksemme sinulle.', 'ご入力いただいた情報は、お返事のためにのみ使用します。', '这些信息仅用于回复您。', '입력하신 정보는 답변을 드리는 데에만 사용합니다.', 'نستخدم هذه البيانات للردّ عليكم فقط.'),
    'Send request': ('Lähetä kysely', '送信する', '发送咨询', '문의 보내기', 'أرسل الطلب'),

    # ------------------------------------------------------------ inari
    'Propose a project': ('Ehdota projektia', '企画を提案する', '提出您的计划', '프로젝트 제안하기', 'اقترح مشروعًا'),
    'The living room in daylight: pale timber walls, a white sofa, a sheepskin chair and tall windows onto the snow': (
        'Olohuone päivänvalossa: vaaleat puuseinät, valkoinen sohva, lampaantaljatuoli ja korkeat ikkunat lumiseen maisemaan', '昼の光のリビング。淡い木の壁、白いソファ、羊毛皮の椅子、雪景色に面した高い窓', '日光下的客厅：浅色木墙、白色沙发、羊皮椅，高窗外是雪', '낮 빛이 드는 거실: 밝은 목재 벽, 흰 소파, 양털 의자, 눈이 보이는 높은 창', 'غرفة المعيشة في ضوء النهار: جدران خشبية فاتحة وأريكة بيضاء وكرسي من فرو الغنم ونوافذ عالية تطل على الثلج'),
    'A white wood-burning range against dark red tiles, firewood stacked beside it': (
        'Valkoinen puuhella tummanpunaisten laattojen edessä, vieressä polttopuita', '深い赤のタイルを背にした白い薪の調理ストーブと、積まれた薪', '深红色瓷砖前的白色柴火灶，旁边堆着木柴', '짙은 붉은색 타일 앞의 흰 장작 레인지와 옆에 쌓인 장작', 'موقد حطب أبيض أمام بلاط أحمر داكن وبجانبه حطب مكدّس'),
    'Heat': ('Lämpö', '暖', '供暖', '난방', 'التدفئة'),
    'A bed under the roof, facing a picture window full of snow-covered pines': (
        'Sänky katon alla, edessä maisemaikkuna täynnä lumisia mäntyjä', '屋根の下のベッド。正面の大きな窓いっぱいに雪をかぶった松', '屋顶下的床，正对满是雪松的观景窗', '지붕 아래 침대, 눈 덮인 소나무로 가득한 전망창을 마주한 모습', 'سرير تحت السقف أمام نافذة واسعة تملؤها أشجار صنوبر مكسوة بالثلج'),
    'The sauna cabin at night among frost-covered trees, fire glowing in its window and sparks rising from the chimney': (
        'Saunamökki yöllä huurteisten puiden keskellä, tuli hehkuu ikkunassa ja kipinöitä nousee piipusta', '夜、霜をまとった木々に囲まれたサウナ小屋。窓に火が揺れ、煙突から火の粉が舞う', '夜里挂霜林木间的桑拿小屋，窗中火光，烟囱飞出火星', '밤, 서리 덮인 나무 사이의 사우나 오두막. 창에는 불빛이, 굴뚝에는 불티가 오르는 모습', 'كوخ الساونا ليلًا بين أشجار يكسوها الصقيع، والنار تتوهّج في نافذته والشرر يتصاعد من المدخنة'),
    'A wood stove. You keep it going.': ('Puuhella. Sinä pidät tulen yllä.', '薪ストーブ。火の番はご自身で。', '柴火炉。由您照看炉火。', '장작 스토브. 불은 직접 지키셔야 합니다.', 'موقد حطب. أنتم من يُبقيه مشتعلًا.'),
    'Power': ('Sähkö', '電気', '电力', '전기', 'الكهرباء'),
    'Solar panels and a battery bank': ('Aurinkopaneelit ja akusto', '太陽光パネルと蓄電池', '太阳能板与蓄电池组', '태양광 패널과 배터리', 'ألواح شمسية وبطاريات'),
    'Water': ('Vesi', '水', '用水', '물', 'الماء'),
    'From the well. By hand in winter.': ('Kaivosta. Talvella käsin.', '井戸から。冬は手で汲みます。', '取自水井。冬季需手工打水。', '우물에서. 겨울에는 손으로 긷습니다.', 'من البئر. يدويًا في الشتاء.'),
    'Beds': ('Vuoteet', 'ベッド', '床', '침대', 'الأسرّة'),
    'Three double beds': ('Kolme parivuodetta', 'ダブルベッド3台', '三张双人床', '더블 침대 3개', 'ثلاثة أسرّة مزدوجة'),
    'Road': ('Tie', '道', '道路', '길', 'الطريق'),
    'Unmaintained. Snowmobile in winter.': ('Ei kunnossapitoa. Talvella moottorikelkalla.', '整備なし。冬はスノーモービルで。', '无人养护。冬季乘雪地摩托。', '관리되지 않는 길. 겨울에는 스노모빌로.', 'بلا صيانة. بعربة الثلج في الشتاء.'),
    'When': ('Milloin', '時期', '时间', '시기', 'متى'),
    'How many people': ('Kuinka monta henkeä', '人数', '人数', '인원', 'عدد الأشخاص'),
    'What do you have in mind?': ('Mitä sinulla on mielessä?', 'どのようなことをお考えですか？', '您有什么想法？', '어떤 계획이신가요?', 'ما الذي تفكرون فيه؟'),
    'Send proposal': ('Lähetä ehdotus', '提案を送る', '发送提案', '제안 보내기', 'أرسل الاقتراح'),

    # ------------------------------------------------------------ privacy
    'This notice explains what happens to the details you send us through this website. Updated 24 December 2026.': (
        'Tässä kerrotaan, mitä tapahtuu tiedoille, jotka lähetät meille tämän sivuston kautta. Päivitetty 24.12.2026.',
        'このページでは、本ウェブサイトからお送りいただいた情報の取り扱いについてご説明します。2026年12月24日更新。',
        '本声明说明您通过本网站发送给我们的信息将如何处理。更新于2026年12月24日。',
        '이 안내는 이 웹사이트를 통해 보내주신 정보가 어떻게 처리되는지 설명합니다. 2026년 12월 24일 업데이트.',
        'يوضح هذا الإشعار ما يحدث للبيانات التي ترسلونها إلينا عبر هذا الموقع. آخر تحديث: 24 ديسمبر 2026.'),
    'Who is responsible': ('Rekisterinpitäjä', '管理者', '责任方', '책임자', 'الجهة المسؤولة'),
    'Acar Concepts Oy (business ID 3610072-4), Kouvola, Finland, operates Lapland Whispers and is the controller of your personal data. Contact:': (
        'Lapland Whispersin toiminnasta vastaa Acar Concepts Oy (Y-tunnus 3610072-4), Kouvola, joka on henkilötietojesi rekisterinpitäjä. Yhteydenotot:',
        'Lapland Whispersは、Acar Concepts Oy（企業ID 3610072-4、フィンランド・コウヴォラ）が運営し、同社がお客様の個人データの管理者です。連絡先：',
        'Lapland Whispers 由 Acar Concepts Oy（企业编号 3610072-4，芬兰科沃拉）运营，该公司是您个人数据的控制者。联系方式：',
        'Lapland Whispers는 Acar Concepts Oy(사업자 번호 3610072-4, 핀란드 코우볼라)가 운영하며, 이 회사가 귀하의 개인정보 처리 책임자입니다. 연락처:',
        'تدير شركة Acar Concepts Oy (رقم السجل ⁦3610072-4⁩)، كوفولا، فنلندا، علامة Lapland Whispers، وهي المتحكّم في بياناتكم الشخصية. للتواصل:'),
    '.': ('.', '。', '。', '.', '.'),
    'What we collect and why': ('Mitä keräämme ja miksi', '収集する情報と目的', '我们收集什么以及原因', '수집하는 정보와 이유', 'ما الذي نجمعه ولماذا'),
    'When you send a request or a project proposal we receive what you type into the form: your name, email address, country, dates, group size and message. We also note the country the form was sent from. We use it to answer you and, if you book, to arrange your stay. The legal basis is taking steps at your request before entering into a contract.': (
        'Kun lähetät kyselyn tai projektiehdotuksen, saamme lomakkeeseen kirjoittamasi tiedot: nimen, sähköpostiosoitteen, maan, ajankohdan, ryhmän koon ja viestin. Käytämme niitä vastataksemme sinulle ja, jos varaat, majoituksesi järjestämiseen. Lisäksi tallennamme maan, josta lomake lähetettiin. Käsittelyn peruste on sopimusta edeltävien toimien toteuttaminen pyynnöstäsi.',
        'お問い合わせや企画のご提案をお送りいただくと、フォームにご入力いただいた内容（お名前、メールアドレス、国、日程、人数、メッセージ）を受け取ります。また、送信元の国も記録します。これらはお返事のため、またご予約の場合はご滞在の手配のために使用します。法的根拠は、契約締結前にご本人の求めに応じて行う措置です。',
        '当您发送咨询或项目提案时，我们会收到您在表单中填写的内容：姓名、电子邮箱、国家、日期、人数和留言，并记录表单发送时所在的国家。我们用它来回复您，并在您预订后安排住宿。法律依据是应您的要求在签订合同前采取的措施。',
        '문의나 프로젝트 제안을 보내시면 양식에 입력하신 이름, 이메일 주소, 국가, 일정, 인원, 메시지를 받으며, 양식이 전송된 국가도 함께 기록합니다. 이 정보는 답변을 드리고, 예약하시는 경우 숙박을 준비하는 데 사용합니다. 법적 근거는 계약 체결 전 귀하의 요청에 따른 조치입니다.',
        'عندما ترسلون طلبًا أو اقتراح مشروع نتلقى ما تكتبونه في النموذج: الاسم والبريد الإلكتروني والبلد والتواريخ وعدد الأشخاص والرسالة، ونسجّل أيضًا البلد الذي أُرسل منه النموذج. نستخدم ذلك للردّ عليكم، ولترتيب إقامتكم إذا حجزتم. والأساس القانوني هو اتخاذ خطوات بناءً على طلبكم قبل إبرام العقد.'),
    'How long we keep it': ('Kuinka kauan säilytämme tietoja', '保存期間', '保存多久', '보관 기간', 'مدة الاحتفاظ بها'),
    'Requests that do not lead to a booking are deleted within 24 months. Booking records are kept for as long as Finnish accounting law requires.': (
        'Kyselyt, jotka eivät johda varaukseen, poistetaan 24 kuukauden kuluessa. Varaustiedot säilytetään niin kauan kuin Suomen kirjanpitolaki edellyttää.',
        'ご予約に至らなかったお問い合わせは24か月以内に削除します。予約の記録は、フィンランドの会計法が定める期間保存します。',
        '未转化为预订的咨询将在24个月内删除。预订记录按芬兰会计法要求的期限保存。',
        '예약으로 이어지지 않은 문의는 24개월 이내에 삭제합니다. 예약 기록은 핀란드 회계법이 요구하는 기간 동안 보관합니다.',
        'تُحذف الطلبات التي لا تؤدي إلى حجز خلال 24 شهرًا. وتُحفظ سجلات الحجوزات للمدة التي يقتضيها قانون المحاسبة الفنلندي.'),
    'Who processes it': ('Kuka tietoja käsittelee', '処理を行う者', '由谁处理', '처리 업체', 'من يعالجها'),
    'The website and its form run on Cloudflare, and our email is hosted by Google. They process data on our behalf and may do so outside the EU under safeguards approved by the EU, such as the standard contractual clauses. We do not sell your details or use them for advertising.': ('Sivusto ja sen lomake toimivat Cloudflaren palvelussa, ja sähköpostimme on Googlella. Ne käsittelevät tietoja puolestamme ja voivat käsitellä niitä myös EU:n ulkopuolella EU:n hyväksymien suojatoimien, kuten vakiosopimuslausekkeiden, mukaisesti. Emme myy tietojasi emmekä käytä niitä mainontaan.', 'ウェブサイトとフォームはCloudflare上で動作し、メールはGoogleが運用しています。両社は当社に代わってデータを処理し、標準契約条項などEUが認めた保護措置に基づいてEU域外で処理する場合があります。お客様の情報を販売したり、広告に利用したりすることはありません。', '网站及表单运行于 Cloudflare，我们的电子邮件由 Google 托管。它们代表我们处理数据，并可能依据标准合同条款等欧盟认可的保障措施在欧盟境外处理。我们不会出售您的信息，也不会将其用于广告。', '웹사이트와 양식은 Cloudflare에서 운영되고, 이메일은 Google이 호스팅합니다. 두 업체는 저희를 대신해 데이터를 처리하며, 표준계약조항 등 EU가 승인한 보호조치에 따라 EU 밖에서 처리할 수 있습니다. 귀하의 정보를 판매하거나 광고에 사용하지 않습니다.', 'يعمل الموقع ونموذجه على Cloudflare، وتستضيف Google بريدنا الإلكتروني. وهما تعالجان البيانات نيابة عنا، وقد تعالجانها خارج الاتحاد الأوروبي وفق ضمانات معتمدة من الاتحاد، مثل البنود التعاقدية القياسية. نحن لا نبيع بياناتكم ولا نستخدمها للإعلانات.'),
    "The live view comes from YouTube, which is run by Google. Nothing is loaded from YouTube until you press play. When you do, YouTube receives your IP address and may store data on your device under Google's own privacy policy.": ('Livekuva tulee YouTubesta, joka on Googlen palvelu. YouTubesta ei ladata mitään ennen kuin käynnistät kuvan. Silloin YouTube saa IP-osoitteesi ja voi tallentaa tietoja laitteellesi Googlen oman tietosuojakäytännön mukaisesti.', 'ライブ映像はGoogleが運営するYouTubeから配信されます。再生を押すまで、YouTubeからは何も読み込まれません。再生すると、YouTubeがお客様のIPアドレスを受け取り、Googleのプライバシーポリシーに基づいて端末にデータを保存する場合があります。', '直播画面来自 Google 旗下的 YouTube。在您点击播放之前，不会从 YouTube 加载任何内容。播放后，YouTube 会获得您的 IP 地址，并可能依据 Google 的隐私政策在您的设备上存储数据。', '라이브 영상은 Google이 운영하는 YouTube에서 제공됩니다. 재생을 누르기 전까지는 YouTube에서 아무것도 불러오지 않습니다. 재생하면 YouTube가 귀하의 IP 주소를 받고, Google의 개인정보처리방침에 따라 기기에 데이터를 저장할 수 있습니다.', 'يأتي البث المباشر من YouTube التابعة لشركة Google. لا يُحمَّل أي شيء من YouTube قبل الضغط على زر التشغيل. وعند التشغيل يتلقى YouTube عنوان IP الخاص بكم وقد يخزّن بيانات على جهازكم وفق سياسة خصوصية Google.'),
    'Live camera': ('Livekamera', 'ライブカメラ', '实时摄像头', '라이브 카메라', 'الكاميرا المباشرة'),
    'Live camera in Kilpisjärvi': ('Livekamera Kilpisjärvellä', 'キルピスヤルヴィのライブカメラ', '基尔皮斯耶尔维实时摄像头', '킬피스얘르비 라이브 카메라', 'الكاميرا المباشرة في كيلبيسيارفي'),
    'Live from the house': ('Suorana talolta', '家からライブで', '房子的实时画面', '집에서 전하는 라이브', 'مباشرة من المنزل'),
    'Live stream straight from the front yard of our holiday home in Kilpisjärvi – see Kilpisjärvi and its scenery right now!': ('Live stream suoraan Kilpisjärven lomamökin etupihalta – näe Kilpisjärvi ja maisemat juuri nyt!', 'キルピスヤルヴィの宿の前庭からライブ配信。今この瞬間のキルピスヤルヴィの風景をご覧ください。', '从基尔皮斯耶尔维度假屋前院直播，此刻就能看到基尔皮斯耶尔维的风景！', '킬피스얘르비 숙소 앞마당에서 바로 전하는 라이브 영상. 지금 이 순간의 킬피스얘르비 풍경을 만나보세요!', 'بث مباشر من الفناء الأمامي لبيت العطلات في كيلبيسيارفي. شاهد كيلبيسيارفي ومناظرها الآن!'),
    'Live now': ('Suorana nyt', 'ただいまライブ中', '正在直播', '지금 라이브', 'مباشر الآن'),
    'Watch live from Kilpisjärvi': ('Katso livekuvaa Kilpisjärveltä', 'キルピスヤルヴィのライブ映像を見る', '观看基尔皮斯耶尔维实时画面', '킬피스얘르비 라이브 보기', 'شاهد البث المباشر من كيلبيسيارفي'),
    'Live stream from Kilpisjärvi': ('Live stream Kilpisjärveltä', 'キルピスヤルヴィからライブ配信', '基尔皮斯耶尔维实时直播', '킬피스얘르비 라이브 스트림', 'بث مباشر من كيلبيسيارفي'),
    'Watch on YouTube': ('Katso YouTubessa', 'YouTubeで見る', '在 YouTube 上观看', 'YouTube에서 보기', 'شاهد على YouTube'),
    'Saana fell under northern lights and stars, the lights of Kilpisjärvi village at its foot': ('Saana revontulien ja tähtien alla, juurella Kilpisjärven kylän valot', 'オーロラと星空の下のサーナ山、ふもとにキルピスヤルヴィ村の灯り', '极光与星空下的萨纳山，山脚是基尔皮斯耶尔维村的灯火', '오로라와 별 아래의 사나산, 기슭에는 킬피스얘르비 마을의 불빛', 'جبل سانا تحت الشفق القطبي والنجوم، وعند سفحه أضواء قرية كيلبيسيارفي'),
    'Cookies and analytics': ('Evästeet ja analytiikka', 'Cookieとアクセス解析', 'Cookie 与分析', '쿠키와 분석', 'ملفات تعريف الارتباط والتحليلات'),
    'We count visits with Cloudflare Web Analytics: which pages are opened, from which country, on what kind of device and from which link. It sets no cookies, stores nothing on your device and does not identify you.': ('Laskemme käynnit Cloudflare Web Analyticsilla: mitä sivuja avataan, mistä maasta, millaisella laitteella ja minkä linkin kautta. Se ei aseta evästeitä, ei tallenna laitteellesi mitään eikä tunnista sinua.', '訪問数の計測にはCloudflare Web Analyticsを使用し、開かれたページ、アクセス元の国、端末の種類、参照元リンクを集計しています。Cookieは設定せず、端末には何も保存せず、個人を特定することもありません。', '我们使用 Cloudflare Web Analytics 统计访问情况：打开了哪些页面、来自哪个国家、使用何种设备以及通过哪个链接进入。它不设置 Cookie，不在您的设备上存储任何内容，也不会识别您的身份。', '방문 집계에는 Cloudflare Web Analytics를 사용하며, 열린 페이지, 접속 국가, 기기 종류, 유입 링크를 집계합니다. 쿠키를 설정하지 않고, 기기에 아무것도 저장하지 않으며, 개인을 식별하지 않습니다.', 'نحصي الزيارات باستخدام Cloudflare Web Analytics: الصفحات التي تُفتح، والبلد، ونوع الجهاز، والرابط الذي جاءت منه الزيارة. ولا يستخدم ملفات تعريف الارتباط، ولا يخزّن شيئًا على جهازكم، ولا يحدد هويتكم.'),
    'This website sets no cookies and uses no advertising trackers.': (
        'Tämä sivusto ei aseta evästeitä eikä käytä mainosseurantaa.', '本ウェブサイトはCookieを設定せず、広告用の追跡も行いません。', '本网站不设置 Cookie，也不使用广告跟踪。', '이 웹사이트는 쿠키를 설정하지 않으며 광고 추적기도 사용하지 않습니다.', 'لا يضع هذا الموقع أي ملفات تعريف ارتباط ولا يستخدم أدوات تتبّع إعلانية.'),
    'Your rights': ('Oikeutesi', 'お客様の権利', '您的权利', '귀하의 권리', 'حقوقكم'),
    'You can ask us for a copy of your data, ask us to correct or delete it, or object to its use, by writing to the address above. You may also complain to the Office of the Data Protection Ombudsman in Finland (tietosuoja.fi).': (
        'Voit pyytää kopion tiedoistasi, pyytää niiden korjaamista tai poistamista tai vastustaa niiden käyttöä kirjoittamalla yllä olevaan osoitteeseen. Voit myös tehdä valituksen tietosuojavaltuutetun toimistolle (tietosuoja.fi).',
        '上記の宛先にご連絡いただければ、データの写しの請求、訂正や削除の依頼、利用への異議申し立てができます。また、フィンランドのデータ保護オンブズマン事務所（tietosuoja.fi）に苦情を申し立てることもできます。',
        '您可以写信至上述地址，索取您的数据副本，要求更正或删除，或反对其使用。您也可以向芬兰数据保护监察专员办公室（tietosuoja.fi）投诉。',
        '위 주소로 연락하시면 데이터 사본을 요청하거나, 정정 또는 삭제를 요청하거나, 이용에 반대하실 수 있습니다. 핀란드 개인정보보호 옴부즈만 사무소(tietosuoja.fi)에 민원을 제기하실 수도 있습니다.',
        'يمكنكم طلب نسخة من بياناتكم أو تصحيحها أو حذفها أو الاعتراض على استخدامها بمراسلتنا على العنوان أعلاه. ويمكنكم أيضًا تقديم شكوى إلى مكتب أمين المظالم لحماية البيانات في فنلندا (tietosuoja.fi).'),
}
