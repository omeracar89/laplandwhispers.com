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
    'A private log villa in Kilpisjärvi with a whirlpool bath, a sauna and room for 6 + 2, two to two and a half hours from Tromsø. Also an off-grid A-frame in the wilderness of Inari.': ('Yksityinen hirsihuvila Kilpisjärvellä: poreamme, sauna ja tilaa 6 + 2 vieraalle, 2–2,5 tuntia Tromssasta. Lisäksi off-grid A-frame Inarin erämaassa.', 'キルピスヤルヴィの一棟貸しログヴィラ。ジェットバスとサウナ付き、定員6名＋2名、トロムソから車で2〜2.5時間。イナリの原野にはオフグリッドのAフレームも。', '基尔皮斯耶尔维（Kilpisjärvi）私人原木别墅，配按摩浴池和桑拿，可住 6 + 2 人，距特罗姆瑟 2–2.5 小时车程。另有伊纳里荒野中的离网 A 字屋。', '킬피스얘르비의 독채 통나무 빌라. 월풀 욕조와 사우나, 6 + 2명 숙박, 트롬쇠에서 2~2.5시간. 이나리 야생 속 오프그리드 A-프레임도 있습니다.', 'فيلا خشبية خاصة في كيلبيسيارفي مع جاكوزي وساونا ومتّسع لـ 6 + 2 ضيوف، على بُعد ساعتين إلى ساعتين ونصف من ترومسو. وأيضًا كوخ خارج شبكة الكهرباء في برية إيناري.'),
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
        'Höyry nousee turkoosissa valossa ulkoporeammeesta tähtitaivaan alla', '星空の下、ターコイズ色の光に照らされて屋外のホットタブから立ちのぼる湯気', '星空下，户外热水浴桶在青绿色灯光中升起蒸汽', '별이 뜬 하늘 아래, 야외 온수 욕조에서 청록빛 속에 피어오르는 김', 'بخار يتصاعد في ضوء فيروزي من حوض الاستحمام الساخن الخارجي تحت سماء مرصّعة بالنجوم'),
    'A new, atmospheric chalet-style log villa right by lake Kilpisjärvi. The swimming beach is a minute’s walk away, and the yard looks straight at Saana fell.': ('Uusi tunnelmallinen chalet-tyylinen hirsihuvila aivan Kilpisjärven rannalla. Uimaranta on minuutin kävelyn päässä, ja pihalta on suora näkymä Saanatunturille.', 'キルピス湖のすぐそばに建つ、趣のあるシャレースタイルの新築ログヴィラ。湖水浴のできる浜まで徒歩1分、庭からはサーナ山を正面に望みます。', '全新的木屋风格原木别墅，氛围十足，紧邻基尔皮斯湖。步行一分钟即到湖滨浴场，院中正对萨纳山。', '킬피스얘르비 호수 바로 옆, 분위기 있는 샬레풍의 새 통나무 빌라. 물놀이 호숫가까지 걸어서 1분, 마당에서 사나 산이 정면으로 보입니다.', 'فيلا خشبية جديدة دافئة الأجواء على طراز الشاليه، على ضفة بحيرة كيلبيسيارفي مباشرة. شاطئ السباحة على بُعد دقيقة سيرًا، ومن الفناء إطلالة مباشرة على جبل سانا.'),
    'Highlights of the Lapland year': ('Lapin vuoden kohokohdat', 'ラップランドの一年の見どころ', '拉普兰一年中的精彩时刻', '라플란드 한 해의 하이라이트', 'أبرز محطات السنة في لابلاند'),
    'June is the season of the midnight sun – it stays in the sky all night for weeks.': ('Kesäkuu on yöttömän yön aikaa – aurinko viipyy taivaalla läpi yön useita viikkoja.', '六月は白夜の季節。何週間も、太陽は一晩中空にとどまります。', '六月是极昼的季节，一连数周，太阳整夜停留在天空。', '6월은 백야의 계절입니다. 몇 주 동안 해가 밤새 하늘에 머뭅니다.', 'يونيو موسم شمس منتصف الليل، إذ تبقى الشمس في السماء طوال الليل لأسابيع.'),
    'An off-grid A-frame by a fell lake, available only a few times a year. The place for a once-in-a-lifetime experience in true wilderness.': ('Off-grid A-frame tunturijärven rannalla, sähköverkon ulkopuolella. Käytettävissä yksittäisiä kertoja vuodessa. Järjestät täällä kerran elämässä ‑kokemuksen aidossa erämaaympäristössä.', '湖畔に建つ、オフグリッドのAフレーム。ご利用いただけるのは年に数回だけ。本物の原野で、一生に一度の体験を。', '湖畔的离网 A 字形木屋，每年仅开放寥寥几次。在真正的荒野中，成就一生一次的体验。', '호숫가의 오프그리드 A프레임. 1년에 단 몇 번만 이용할 수 있습니다. 진정한 야생에서 평생 한 번뿐인 경험을 만들어 보세요.', 'منزل على شكل حرف A على ضفة بحيرة وخارج شبكة الكهرباء، متاح مرات قليلة في السنة فقط. هنا تعيشون تجربة العمر في برية حقيقية.'),
    'The house is ours, and it is yours alone while you stay. Ideal for individually tailored holidays.': ('Talo on meidän, ja vierailusi ajan se on vain teidän. Soveltuu yksilöllisesti räätälöidyille lomamatkoille.', 'この家は私たちのもの。ご滞在中は、お客様だけの家です。お一人おひとりに合わせた旅に最適です。', '这座房子属于我们，而您入住期间，它只属于您。非常适合为您量身定制的假期。', '이 집은 저희의 집이며, 머무시는 동안은 오롯이 여러분만의 집입니다. 맞춤형 휴가에 잘 어울립니다.', 'المنزل لنا، وهو لكم وحدكم طوال إقامتكم. مناسب للعطلات المصمّمة خصيصًا لكم.'),
    'Tell us when you would like to come and how many you are. We will reply with a price.': (
        'Kerro, milloin haluaisit tulla ja montako teitä on. Vastaamme ja kerromme hinnan.', 'ご希望の時期と人数をお知らせください。料金をお返事します。', '请告诉我们您想何时来、一行几人。我们会回复价格。', '언제, 몇 분이 오고 싶으신지 알려주세요. 요금을 답해 드립니다.', 'أخبرونا متى تودّون القدوم وكم عددكم. وسنردّ عليكم بالسعر.'),
    'An off-grid A-frame and lakeside sauna, for your group alone. No neighbours.': ('Sähköverkon ulkopuolinen A-frame ja rantasauna vain teidän ryhmällenne. Ei naapureita.', 'オフグリッドのAフレームと湖畔のサウナを、皆さまのグループだけで。隣家はありません。', '离网 A 字形木屋与湖畔桑拿，只属于您的团队。没有邻居。', '오프그리드 A프레임과 호숫가 사우나를 여러분의 그룹만 이용합니다. 이웃이 없습니다.', 'منزل على شكل حرف A خارج شبكة الكهرباء وساونا على ضفة البحيرة، لمجموعتكم وحدها. بلا جيران.'),
    'A wilderness base for shoots, workshops and retreats.': ('Erämaatukikohta kuvauksiin, työpajoihin ja retriitteihin.', '撮影、ワークショップ、リトリートのための、原野の拠点。', '荒野中的基地，适合拍摄、工作坊与静修。', '촬영과 워크숍, 리트릿을 위한 야생 속 베이스캠프.', 'قاعدة في قلب البرية للتصوير وورش العمل والخلوات.'),
    'We take only two or three groups a year. You get the whole place: the A-frame, the lakeside sauna and room for four in winter, six in summer.': ('Otamme vuodessa vain kaksi tai kolme ryhmää. Saatte käyttöönne koko paikan: A-framen, rantasaunan ja tilat talvella neljälle, kesällä kuudelle.', 'お迎えするのは年に2、3組だけ。Aフレーム、湖畔のサウナ、冬は4名、夏は6名分のスペースを、まるごとお使いいただけます。', '我们每年只接待两三组客人。整处居所归你们使用：A 字屋、湖畔桑拿，冬季可住 4 人，夏季 6 人。', '1년에 두세 팀만 모십니다. A-프레임, 호숫가 사우나, 겨울 4명·여름 6명이 머물 공간까지 전체를 쓰실 수 있습니다.', 'نستقبل مجموعتين أو ثلاثًا فقط في السنة. المكان كله لكم: الكوخ والساونا على ضفة البحيرة، ومتّسع لأربعة ضيوف شتاءً وستة صيفًا.'),
    'Your own lakeside sauna.': ('Oma rantasauna.', '湖畔の専用サウナ。', '专属湖畔桑拿。', '전용 호숫가 사우나.', 'ساونا خاصة على ضفة البحيرة.'),
    'Autumn brings fog and autumn colour to your pictures.': ('Syksyllä saat kuviin sumun ja ruskan.', '秋は、霧と紅葉を写真に収められます。', '秋天，您能拍到雾气与秋色。', '가을에는 안개와 단풍을 사진에 담을 수 있습니다.', 'في الخريف تلتقط صوركم الضباب وألوان الخريف.'),
    'In early January the sun does not rise. The moon lights the forest.': ('Tammikuun alussa aurinko ei nouse, mutta kuu valaisee metsän.', '一月のはじめ、太陽は昇りません。月が森を照らします。', '一月初太阳不升起，月光照亮森林。', '1월 초에는 해가 뜨지 않습니다. 달이 숲을 비춥니다.', 'في أوائل يناير لا تشرق الشمس، والقمر يضيء الغابة.'),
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
    'Whirlpool bath, glazed terraces': ('Poreamme, lasitetut terassit', 'ジェットバス、ガラス張りのテラス', '按摩浴池、玻璃露台', '월풀 욕조, 유리 테라스', 'جاكوزي وشرفات زجاجية'),
    'dt|Inside': ('Sisällä', '屋内', '室内', '실내', 'في الداخل'),
    'Fireplace, sauna, fully equipped kitchen': ('Takka, sauna, täysin varusteltu keittiö', '暖炉、サウナ、設備の整ったキッチン', '壁炉、桑拿、设备齐全的厨房', '벽난로, 사우나, 완비된 주방', 'موقد وساونا ومطبخ مجهّز بالكامل'),
    'Bed under the timber gable of the sleeping loft': ('Sänky makuuparven puisen päädyn alla', 'ロフトの木の切妻屋根の下に置かれたベッド', '睡眠阁楼木质山墙下的床', '침실 다락의 목재 박공 아래 놓인 침대', 'سرير تحت السقف الخشبي المائل لعلّية النوم'),

    # ------------------------------------------------------------ home: second house, credits
    'From the air at dusk: a lit A-frame cabin and its sauna cabin alone in snow-covered forest, smoke rising from the chimney': (
        'Ilmakuva hämärässä: valaistu A-frame ja saunamökki yksin lumisessa metsässä, savu nousee piipusta', '夕暮れの空撮。雪の森に、灯りのともるAフレームとサウナ小屋だけが建ち、煙突から煙が昇る', '黄昏航拍：积雪森林中独立的A字形木屋与桑拿小屋亮着灯，烟囱升起炊烟', '해질녘 항공 사진: 눈 덮인 숲에 홀로 불을 밝힌 A프레임과 사우나 오두막, 굴뚝에서 피어오르는 연기', 'من الجو عند الغسق: كوخ مضاء على شكل حرف A وكوخ الساونا وحيدان في غابة مكسوة بالثلج، والدخان يتصاعد من المدخنة'),
    'A-frame': ('A-frame', 'Aフレーム', 'A 字形木屋', 'A프레임', 'منزل على شكل حرف A'),
    'h1|Inari': ('Inari', 'イナリ', '伊纳里', '이나리', 'إيناري'),
    'h2|Inari': ('Inari', 'イナリ', '伊纳里', '이나리', 'إيناري'),
    'Discover the Inari A-frame': ('Tutustu Inarin A-frameen', 'イナリのAフレームを見る', '了解伊纳里的 A 字形木屋', '이나리 A프레임 둘러보기', 'اكتشف منزل إيناري على شكل حرف A'),
    'A private log villa': ('Yksityinen hirsihuvila', 'プライベートなログヴィラ', '私人原木别墅', '프라이빗 통나무 빌라', 'فيلا خشبية خاصة'),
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
    'Place': ('Kohde', 'ご希望の滞在先', '房源', '숙소', 'المكان'),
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
    'Gravel track, off-road vehicle. Snowmobile in winter.': ('Hiekkatie maastoautolla. Talvella moottorikelkalla.', '砂利道、四輪駆動車で。冬はスノーモービル。', '砂石路，需越野车。冬季乘雪地摩托。', '자갈길, 오프로드 차량. 겨울에는 스노모빌.', 'طريق حصوي بسيارة دفع رباعي. وشتاءً بعربة الثلج.'),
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
    'Live from Kilpisjärvi': ('Suorana Kilpisjärveltä', 'キルピスヤルヴィからライブで', '基尔皮斯耶尔维现场直播', '킬피스얘르비에서 라이브로', 'مباشرة من كيلبيسيارفي'),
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

    # ------------------------------------------------------------ home: why us
    'Why Lapland Whispers?': ('Miksi Lapland Whispers?', 'Lapland Whispersが選ばれる理由', '为什么选择 Lapland Whispers？', '왜 Lapland Whispers인가요?', 'لماذا Lapland Whispers؟'),
    'We do not sell mass tourism – we offer an unforgettable stay in carefully built surroundings.': ('Me emme myy massaturismia – tarjoamme unohtumattoman viipymän huolella rakennetuissa ympäristöissä.', '私たちが売るのはマスツーリズムではありません。丁寧につくり上げた環境での、忘れられない滞在です。', '我们不做大众旅游，而是在精心打造的环境中，为您提供难忘的停留。', '저희는 대중 관광을 팔지 않습니다. 정성껏 지은 공간에서 잊지 못할 머무름을 드립니다.', 'نحن لا نبيع السياحة الجماعية، بل نقدّم إقامة لا تُنسى في أماكن بُنيت بعناية.'),
    'Our places take even Finns’ breath away. The Inari A-frame has been featured in': ('Kohteemme saavat suomalaisetkin haukkomaan henkeä. Inarin A-frame on esitelty sisustuslehdessä:', 'フィンランド人さえ息をのむ場所です。イナリのAフレームが紹介された雑誌：', '我们的居所连芬兰人都为之屏息。介绍过伊纳里 A 字屋的杂志：', '핀란드 사람들조차 숨을 멈추는 곳입니다. 이나리 A-프레임이 소개된 잡지:', 'أماكننا تحبس أنفاس الفنلنديين أنفسهم. وقد عُرض كوخ إيناري في مجلة'),
    'Northern lights on three clear nights in four': ('Revontulia kolmena kirkkaana yönä neljästä', '晴れた夜なら、4晩のうち3晩はオーロラ', '晴朗的夜晚，四晚有三晚见极光', '맑은 밤이면 나흘 중 사흘은 오로라', 'الشفق القطبي في ثلاث من كل أربع ليالٍ صافية'),
    'That is how often they show at Kilpisjärvi on dark, cloudless nights. It is one of the best places to see and photograph the northern lights, and our buildings are designed for watching them.': ('Näin usein ne näkyvät Kilpisjärvellä, kun yö on pimeä ja pilvetön. Se on yksi parhaista paikoista nähdä ja kuvata revontulia, ja rakennuksemme on suunniteltu niiden katselua varten.', 'キルピスヤルヴィでは、暗く雲のない夜にこれほどの頻度で現れます。オーロラを見るにも撮るにも最高の場所のひとつで、私たちの建物はその観賞のために設計されています。', '在基尔皮斯耶尔维，黑暗无云的夜晚出现极光就是如此频繁。这里是观赏和拍摄极光的最佳地点之一，我们的建筑也专为观赏极光而设计。', '어둡고 구름 없는 밤, 킬피스얘르비에서는 이만큼 자주 나타납니다. 오로라를 보고 촬영하기에 가장 좋은 곳 중 하나이며, 저희 건물은 오로라 감상을 위해 설계되었습니다.', 'بهذا التكرار يظهر في كيلبيسيارفي في الليالي المظلمة الصافية. إنه من أفضل الأماكن لرؤية الشفق القطبي وتصويره، ومبانينا مصمّمة لمشاهدته.'),
    'The whole place is yours': ('Koko paikka on vain teidän', 'まるごと貸し切り', '整处居所只属于你们', '온전히 여러분만의 공간', 'المكان كله لكم'),
    'Both places take one group at a time. You share neither the sauna nor the kitchen with anyone.': ('Kummassakin kohteessa on kerrallaan vain teidän seurueenne. Ette jaa saunaa tai keittiötä muiden kanssa.', 'どちらの滞在先も、一度に一組だけ。サウナもキッチンもほかの方と共用しません。', '两处居所每次只接待一组客人。桑拿和厨房都无需与他人共用。', '두 곳 모두 한 번에 한 팀만 모십니다. 사우나도 주방도 다른 손님과 함께 쓰지 않습니다.', 'يستقبل كل من المكانين مجموعة واحدة في كل مرة. لا تشاركون الساونا ولا المطبخ مع أحد.'),
    'You are looked after throughout your stay, activities included': ('Saat jatkuvaa huolenpitoa koko viipymäsi ajan, myös aktiviteettien suunnittelussa', 'ご滞在中もアクティビティ選びも、ずっとお世話します', '从入住到活动安排，始终有人照顾您', '머무시는 내내, 액티비티 계획까지 챙겨 드립니다', 'نعتني بكم طوال إقامتكم، وفي ترتيب الأنشطة أيضًا'),
    'We make sure your time and your money are not wasted. The caretaker can be reached 24/7.': ('Me pidämme huolta, että aikasi ja rahasi eivät mene hukkaan. Talonmies on tavoitettavissa 24/7.', 'お客様の時間とお金を無駄にしません。管理人には24時間いつでも連絡がつきます。', '我们确保您的时间和金钱不被浪费。管家全天候 24 小时可联系。', '여러분의 시간과 돈이 헛되지 않도록 하겠습니다. 관리인과 24시간 연락하실 수 있습니다.', 'نحرص على ألا يضيع وقتكم ومالكم. والمشرف متاح على مدار الساعة.'),

    # ------------------------------------------------------------ home: tailored holiday
    'Everything is ready when you arrive.': ('Kaikki on valmiina, kun saavut.', 'ご到着時には、すべて準備が整っています。', '抵达时，一切已准备就绪。', '도착하시면 모든 준비가 끝나 있습니다.', 'كل شيء جاهز عند وصولكم.'),
    'You can drive all the way to the villa. It is warm, and the caretaker can be reached 24/7.': ('Pääset autolla huvilalle asti. Huvila on lämmin ja talonmies on tavoitettavissa 24/7.', 'ヴィラまで車でお越しいただけます。室内は暖めてお待ちしており、管理人には24時間いつでも連絡がつきます。', '您可以开车直达别墅。屋内已经暖好，管家全天候 24 小时可联系。', '빌라 앞까지 차로 오실 수 있습니다. 실내는 따뜻하게 준비되어 있고 관리인과 24시간 연락하실 수 있습니다.', 'يمكنكم الوصول بالسيارة حتى الفيلا. ستجدونها دافئة، والمشرف متاح على مدار الساعة.'),
    'Your holiday, tailored': ('Räätälöity loma', 'あなただけに合わせた休日', '量身定制的假期', '맞춤형 휴가', 'عطلة مصمّمة لكم'),
    'Services': ('Palvelut', 'サービス', '服务', '서비스', 'الخدمات'),
    'Airport transfers to the Inari A-frame': ('Lentokenttäkuljetukset Inarin A-framelle', 'イナリのAフレームへの空港送迎', '前往伊纳里 A 字屋的机场接送', '이나리 A-프레임 공항 교통편', 'النقل من المطار وإليه لكوخ إيناري'),
    'Heating and upkeep throughout your stay': ('Mökin lämmitys ja ylläpito koko loman ajan', '滞在中の暖房と建物の管理', '入住期间的供暖与维护', '머무시는 동안 난방과 관리', 'التدفئة والعناية بالمكان طوال إقامتكم'),
    'A line to the caretaker, 24/7': ('Yhteys talonmieheen 24/7', '管理人への24時間連絡', '全天候 24 小时联系管家', '24시간 관리인 연락', 'تواصل مع المشرف على مدار الساعة'),
    'Activities': ('Aktiviteetit', 'アクティビティ', '活动', '액티비티', 'الأنشطة'),
    'Ice fishing': ('Pilkkiminen', '氷上釣り', '冰钓', '얼음낚시', 'صيد السمك على الجليد'),
    'Forest skiing': ('Metsähiihto', '森の中のスキー', '林间滑雪', '숲속 스키', 'التزلج في الغابة'),
    'A private chef': ('Privaattikokki', 'プライベートシェフ', '私人厨师', '개인 셰프', 'طاهٍ خاص'),
    'A visit to a reindeer farm': ('Vierailu porotilalla', 'トナカイ牧場の訪問', '参观驯鹿农场', '순록 농장 방문', 'زيارة مزرعة رنّة'),
    'A husky ride': ('Huskyajelu', 'ハスキーそり', '哈士奇雪橇', '허스키 썰매', 'رحلة بزلاجة كلاب الهاسكي'),
    'Something else in mind? Tell us and we will find out.': ('Onko sinulla muu toive? Kerro, niin selvitämme sen.', 'ほかにもご希望があれば、お知らせください。お調べします。', '还有其他想法？告诉我们，我们来打听。', '다른 바람이 있으신가요? 말씀해 주시면 알아보겠습니다.', 'هل لديكم رغبة أخرى؟ أخبرونا وسنبحث الأمر.'),
    'Tell us your wishes': ('Kerro toiveesi', 'ご希望を伝える', '告诉我们您的愿望', '원하시는 점 알려주기', 'أخبرونا برغباتكم'),
    'Your wishes for the holiday': ('Toiveesi lomalle', 'ご滞在へのご希望', '您对假期的愿望', '휴가에 바라는 점', 'رغباتكم للعطلة'),

    # ------------------------------------------------------------ two places, comparison, routes
    'Discover the villa': ('Tutustu huvilaan', 'ヴィラを見る', '了解别墅', '빌라 둘러보기', 'اكتشفوا الفيلا'),
    'From €450 a night': ('Alkaen 450 €/yö', '1泊450ユーロから', '每晚 450 欧元起', '1박 450유로부터', 'ابتداءً من 450 يورو لليلة'),
    'From €1,200 a night': ('Alkaen 1 200 €/yö', '1泊1,200ユーロから', '每晚 1,200 欧元起', '1박 1,200유로부터', 'ابتداءً من 1200 يورو لليلة'),
    'At least three nights': ('Vähintään 3 yötä', '3泊から', '至少入住 3 晚', '최소 3박', '3 ليالٍ على الأقل'),
    'At least five nights': ('Vähintään 5 yötä', '5泊から', '至少入住 5 晚', '최소 5박', '5 ليالٍ على الأقل'),
    'Three nights': ('3 yötä', '3泊', '3 晚', '3박', '3 ليالٍ'),
    'Five nights': ('5 yötä', '5泊', '5 晚', '5박', '5 ليالٍ'),
    '6 + 2 guests': ('6 + 2 vierasta', '6名＋2名', '6 + 2 位客人', '6 + 2명', '6 + 2 ضيوف'),
    'Four guests in winter, six in summer': ('Talvella 4, kesällä 6 vierasta', '冬は4名、夏は6名', '冬季 4 位，夏季 6 位客人', '겨울 4명, 여름 6명', '4 ضيوف شتاءً و6 صيفًا'),
    'Kilpisjärvi or Inari?': ('Kilpisjärvi vai Inari?', 'キルピスヤルヴィか、イナリか', '基尔皮斯耶尔维还是伊纳里？', '킬피스얘르비일까, 이나리일까?', 'كيلبيسيارفي أم إيناري؟'),
    'Scenery': ('Maisema', '景色', '风景', '풍경', 'المناظر'),
    'Fells, the mountains of Norway, a great lake and open sky': ('Tunturit, Norjan vuoret, iso järvi ja avoin taivas', '北極圏の山々、ノルウェーの山並み、大きな湖、開けた空', '高山、挪威群山、大湖与开阔的天空', '산과 노르웨이의 산맥, 큰 호수, 탁 트인 하늘', 'جبال لابلاند وجبال النرويج وبحيرة كبيرة وسماء مفتوحة'),
    'Forest and a lakeshore of your own': ('Metsä ja oma järvenranta', '森と、専用の湖岸', '森林与专属湖岸', '숲과 전용 호숫가', 'غابة وضفة بحيرة لكم وحدكم'),
    'A chalet-style log villa with every comfort. A road to the door, and all the travel services you need close by.': ('Chalet-tyylinen hirsihuvila kaikilla mukavuuksilla. Autotie pihaan ja kaikki tarpeelliset matkailupalvelut lähellä.', 'あらゆる設備を備えたシャレースタイルのログヴィラ。庭先まで車道が通じ、必要な観光サービスも近くに揃っています。', '设施齐全的木屋风格原木别墅。车可直达院内，所需旅游服务都在附近。', '모든 편의를 갖춘 샬레풍 통나무 빌라. 마당까지 찻길이 이어지고 필요한 여행 서비스가 모두 가까이 있습니다.', 'فيلا خشبية على طراز الشاليه بكل وسائل الراحة. طريق للسيارات حتى الفناء وكل الخدمات السياحية اللازمة قريبة.'),
    'A majestic A-frame and a separate A-frame sauna on the shore. The full wilderness experience in unforgettable surroundings, without giving up any privacy.': ('Majesteettinen A-frame päärakennuksena ja erillinen A‑frame-rantasauna. Täydellinen erämaakokemus unohtumattomassa ympäristössä yksityisyydestä tinkimättä.', '堂々としたAフレームの母屋と、湖岸に建つ独立したAフレームのサウナ。忘れがたい環境で、プライバシーを保ったまま原野を存分に味わえます。', '气势不凡的 A 字主屋，另有独立的 A 字湖畔桑拿屋。在难忘的环境中尽享荒野，私密性丝毫不减。', '웅장한 A-프레임 본채와 호숫가의 별채 A-프레임 사우나. 잊지 못할 환경에서 사생활을 온전히 지키며 누리는 완전한 야생 체험.', 'كوخ رئيسي مهيب على شكل حرف A وساونا منفصلة بالشكل نفسه على الضفة. تجربة برية كاملة في محيط لا يُنسى دون التنازل عن الخصوصية.'),
    'Comfort': ('Mukavuudet', '設備', '设施', '편의', 'وسائل الراحة'),
    'Whirlpool bath, atmospheric fireplace, sauna and a fully equipped kitchen.': ('Poreamme, tunnelmatakka, sauna ja täysin varusteltu keittiö.', 'ジェットバス、趣のある暖炉、サウナ、設備の整ったキッチン。', '按摩浴池、氛围壁炉、桑拿和设备齐全的厨房。', '월풀 욕조, 분위기 있는 벽난로, 사우나, 완비된 주방.', 'جاكوزي وموقد دافئ الأجواء وساونا ومطبخ مجهّز بالكامل.'),
    'A traditional wood stove. Solar power and batteries for lights, phones and computers. Clean spring water from our own well.': ('Perinteinen puuhella. Aurinkosähkö ja akusto valaistuksen, puhelinten ja tietokoneiden käyttöön. Puhdas lähdevesi omasta kaivosta.', '昔ながらの薪ストーブ。照明、携帯電話、パソコン用の太陽光発電と蓄電池。専用の井戸から汲む清らかな湧き水。', '传统柴火炉灶。太阳能与蓄电池可供照明、手机和电脑使用。自有水井的纯净泉水。', '전통 장작 스토브. 조명, 휴대전화, 컴퓨터용 태양광 전기와 배터리. 전용 우물의 깨끗한 샘물.', 'موقد حطب تقليدي. طاقة شمسية وبطاريات للإنارة والهواتف والحواسيب. ماء نبع نقي من بئرنا الخاصة.'),
    'Neighbours': ('Naapurit', '周囲', '邻里', '이웃', 'الجيران'),
    'The villa is close to Kilpisjärvi village.': ('Huvila on Kilpisjärven kylän lähettyvillä.', 'キルピスヤルヴィ村の近くです。', '别墅邻近基尔皮斯耶尔维村。', '빌라는 킬피스얘르비 마을 가까이에 있습니다.', 'الفيلا قريبة من قرية كيلبيسيارفي.'),
    'You will most likely see no one while you are here.': ('Todennäköisesti et näe ketään mökkeillessäsi täällä.', '滞在中、おそらく誰にも会いません。', '入住期间，您很可能一个人也见不到。', '머무시는 동안 아마 아무도 보지 못하실 겁니다.', 'على الأرجح لن تروا أحدًا طوال إقامتكم هنا.'),
    'Daily life': ('Arki', '過ごし方', '日常', '일상', 'الحياة اليومية'),
    'You and your needs are looked after.': ('Sinusta ja tarpeistasi pidetään huolta.', 'お客様のご要望に、しっかりお応えします。', '您与您的需求都会得到照顾。', '필요하신 것을 세심하게 챙겨 드립니다.', 'نعتني بكم وباحتياجاتكم.'),
    'Arrival': ('Saapuminen', '到着', '抵达', '도착', 'الوصول'),
    'By car all the way to the villa': ('Autolla huvilalle asti', '車でヴィラの前まで', '可开车直达别墅', '빌라 앞까지 차로', 'بالسيارة حتى الفيلا'),
    'A gravel track all the way, for off-road vehicles. In winter we take you there and back by snowmobile.': ('Maastoautolla ajettava hiekkatie perille asti. Talvella sinut viedään ja haetaan moottorikelkalla.', '四輪駆動車で走れる砂利道が続いています。冬はスノーモービルで送り迎えします。', '有越野车可通行的砂石路直达。冬季由雪地摩托接送。', '오프로드 차량으로 끝까지 갈 수 있는 자갈길. 겨울에는 스노모빌로 모셔다 드리고 모시러 갑니다.', 'طريق حصوي حتى المكان لسيارات الدفع الرباعي. وفي الشتاء ننقلكم ذهابًا وإيابًا بعربة الثلج.'),
    'Minimum stay': ('Vähintään', '最短滞在', '最短入住', '최소 숙박', 'أقل مدة إقامة'),
    'Price': ('Hinta', '料金', '价格', '요금', 'السعر'),
    'Choose Kilpisjärvi if': ('Valitse Kilpisjärvi, jos', 'キルピスヤルヴィが合うのは', '适合选择基尔皮斯耶尔维，如果', '이런 분께는 킬피스얘르비', 'اختاروا كيلبيسيارفي إذا'),
    'it is your first time in Lapland and you want to see the northern lights and the fells with ease': ('tulet Lappiin ensimmäistä kertaa ja haluat nähdä revontulet ja tunturit helposti', '初めてのラップランドで、オーロラと山々を気軽に見たい方', '您第一次来拉普兰，想轻松看到极光与高山', '라플란드가 처음이고 오로라와 산을 편하게 보고 싶은 분', 'كانت زيارتكم الأولى للابلاند وتريدون رؤية الشفق القطبي والجبال بسهولة'),
    'you want wild scenery, but also a whirlpool bath, a warm villa and a well-equipped kitchen': ('haluat erämaan maisemat, mutta myös poreammeen, lämpimän huvilan ja varustellun keittiön', '雄大な自然とともに、ジェットバス、暖かいヴィラ、設備の整ったキッチンも欲しい方', '您想要荒野风光，也想要按摩浴池、温暖的别墅和设备齐全的厨房', '야생의 풍경은 물론 월풀 욕조, 따뜻한 빌라, 잘 갖춘 주방도 원하는 분', 'أردتم مناظر برية، ومعها جاكوزي وفيلا دافئة ومطبخ مجهّز'),
    'you are travelling with family, small children or friends': ('matkustat perheen, pienten lasten tai ystävien kanssa', 'ご家族、小さなお子さま、ご友人と旅をする方', '您与家人、幼儿或朋友同行', '가족, 어린 자녀, 친구와 함께 여행하는 분', 'كنتم تسافرون مع العائلة أو أطفال صغار أو الأصدقاء'),
    'you want to rent a car and move at your own pace': ('haluat vuokrata auton ja liikkua omaan tahtiin', 'レンタカーで自分のペースで動きたい方', '您想租车，按自己的节奏出行', '차를 빌려 자신의 속도로 다니고 싶은 분', 'أردتم استئجار سيارة والتنقل على مهلكم'),
    'Choose Inari if': ('Valitse Inari, jos', 'イナリが合うのは', '适合选择伊纳里，如果', '이런 분께는 이나리', 'اختاروا إيناري إذا'),
    'you want complete privacy, the kind no resort can give you': ('haluat täydellistä yksityisyyttä, jota et saa resorteista', 'リゾートでは得られない、完全なプライバシーを求める方', '您想要度假村给不了的完全私密', '리조트에서는 얻을 수 없는 완전한 사생활을 원하는 분', 'أردتم خصوصية تامة لا تجدونها في المنتجعات'),
    'you want to try simple cabin life in a magical place': ('haluat kokeilla yksinkertaista mökkeilyä taianomaisessa paikassa', '魔法のような場所で、素朴な小屋暮らしを試したい方', '您想在梦幻之地体验简单的木屋生活', '마법 같은 곳에서 소박한 오두막 생활을 해 보고 싶은 분', 'أردتم تجربة حياة الأكواخ البسيطة في مكان ساحر'),
    'you are coming to film, or to hold a workshop or a retreat': ('tulet kuvaamaan, pitämään työpajaa tai retriittiä', '撮影、ワークショップ、リトリートのために来る方', '您来此拍摄，或举办工作坊、静修活动', '촬영, 워크숍, 리트리트를 위해 오는 분', 'كنتم قادمين للتصوير أو لإقامة ورشة عمل أو خلوة'),
    'you have already seen Lapland and want to go deeper': ('olet jo nähnyt Lapin ja haluat syvemmälle', 'ラップランドを訪れたことがあり、さらに奥へ進みたい方', '您已到过拉普兰，想走得更深', '라플란드를 이미 보았고 더 깊이 들어가고 싶은 분', 'سبق أن رأيتم لابلاند وتريدون التعمّق أكثر'),
    'How to get here': ('Näin pääset perille', 'アクセス', '如何抵达', '오시는 길', 'كيف تصلون إلينا'),
    'To Kilpisjärvi through Tromsø': ('Kilpisjärvelle Tromssan kautta', 'トロムソ経由でキルピスヤルヴィへ', '经特罗姆瑟前往基尔皮斯耶尔维', '트롬쇠를 거쳐 킬피스얘르비로', 'إلى كيلبيسيارفي عبر ترومسو'),
    'To Inari through Ivalo': ('Inariin Ivalon kautta', 'イヴァロ経由でイナリへ', '经伊瓦洛前往伊纳里', '이발로를 거쳐 이나리로', 'إلى إيناري عبر إيفالو'),
    'Your home city': ('Kotikaupunkisi', 'お住まいの街', '您所在的城市', '출발 도시', 'مدينتكم'),
    'Flight': ('Lento', '空路', '飞行', '비행', 'رحلة جوية'),
    'By road, 2–2.5 hours': ('Autolla 2–2,5 tuntia', '車で2〜2.5時間', '车程 2–2.5 小时', '차로 2~2.5시간', 'بالسيارة، من ساعتين إلى ساعتين ونصف'),
    'By road, about 50 minutes': ('Autolla noin 50 min', '車で約50分', '车程约 50 分钟', '차로 약 50분', 'بالسيارة، نحو 50 دقيقة'),
    'About 20 minutes': ('Noin 20 min', '約20分', '约 20 分钟', '약 20분', 'نحو 20 دقيقة'),
    'Tromsø airport, Norway': ('Tromssan lentokenttä, Norja', 'トロムソ空港（ノルウェー）', '特罗姆瑟机场（挪威）', '트롬쇠 공항(노르웨이)', 'مطار ترومسو، النرويج'),
    'Ivalo airport, Finland': ('Ivalon lentokenttä', 'イヴァロ空港（フィンランド）', '伊瓦洛机场（芬兰）', '이발로 공항(핀란드)', 'مطار إيفالو، فنلندا'),
    'The villa in Kilpisjärvi': ('Huvila Kilpisjärvellä', 'キルピスヤルヴィのヴィラ', '基尔皮斯耶尔维的别墅', '킬피스얘르비 빌라', 'الفيلا في كيلبيسيارفي'),
    'Inari village': ('Inarin kylä', 'イナリ村', '伊纳里村', '이나리 마을', 'قرية إيناري'),
    'The A-frame': ('A-frame', 'Aフレーム', 'A 字屋', 'A-프레임', 'كوخ إيناري'),
    'In winter there are direct flights from London, Paris, Frankfurt, Amsterdam and Helsinki, among others.': ('Talvella suoria lentoja on muun muassa Lontoosta, Pariisista, Frankfurtista, Amsterdamista ja Helsingistä.', '冬はロンドン、パリ、フランクフルト、アムステルダム、ヘルシンキなどから直行便があります。', '冬季有伦敦、巴黎、法兰克福、阿姆斯特丹、赫尔辛基等地的直飞航班。', '겨울에는 런던, 파리, 프랑크푸르트, 암스테르담, 헬싱키 등에서 직항편이 있습니다.', 'في الشتاء رحلات مباشرة من لندن وباريس وفرانكفورت وأمستردام وهلسنكي وغيرها.'),
    'From Helsinki all year. In winter there are direct flights from London, Paris, Frankfurt, Amsterdam and Zurich, among others.': ('Helsingistä ympäri vuoden. Talvella suoria lentoja on muun muassa Lontoosta, Pariisista, Frankfurtista, Amsterdamista ja Zürichistä.', 'ヘルシンキからは通年。冬はロンドン、パリ、フランクフルト、アムステルダム、チューリッヒなどから直行便があります。', '赫尔辛基全年有航班。冬季有伦敦、巴黎、法兰克福、阿姆斯特丹、苏黎世等地的直飞航班。', '헬싱키에서는 연중 운항합니다. 겨울에는 런던, 파리, 프랑크푸르트, 암스테르담, 취리히 등에서 직항편이 있습니다.', 'من هلسنكي على مدار العام. وفي الشتاء رحلات مباشرة من لندن وباريس وفرانكفورت وأمستردام وزيورخ وغيرها.'),
    'We can meet you here by arrangement': ('Haemme sinut täältä, jos niin sovitaan', 'ご相談のうえ、こちらまでお迎えにあがります', '可按约定在此接您', '협의하시면 이곳으로 마중 나갑니다', 'يمكننا استقبالكم هنا بالاتفاق'),
    'By off-road vehicle in summer, by snowmobile in winter.': ('Kesällä maastoautolla, talvella moottorikelkalla.', '夏は四輪駆動車、冬はスノーモービルで。', '夏季乘越野车，冬季乘雪地摩托。', '여름에는 오프로드 차량, 겨울에는 스노모빌로.', 'صيفًا بسيارة دفع رباعي وشتاءً بعربة الثلج.'),
    'Accommodation': ('Majoitus', '宿泊棟', '住宿', '숙소', 'الإقامة'),
    'Source: Finnish Meteorological Institute': ('Lähde: Ilmatieteen laitos', '出典：フィンランド気象研究所', '来源：芬兰气象研究所', '출처: 핀란드 기상연구소', 'المصدر: المعهد الفنلندي للأرصاد الجوية'),
    'Avotakka magazine, 2024': ('Avotakka 2024', '『Avotakka』誌（2024年）', '《Avotakka》杂志，2024 年', '《Avotakka》, 2024년', 'Avotakka، \u200f2024'),
    'London': ('Lontoo', 'ロンドン', '伦敦', '런던', 'لندن'),
    'Paris': ('Pariisi', 'パリ', '巴黎', '파리', 'باريس'),
    'Amsterdam': ('Amsterdam', 'アムステルダム', '阿姆斯特丹', '암스테르담', 'أمستردام'),
    'Frankfurt': ('Frankfurt', 'フランクフルト', '法兰克福', '프랑크푸르트', 'فرانكفورت'),
    'Zurich': ('Zürich', 'チューリッヒ', '苏黎世', '취리히', 'زيورخ'),
    'Helsinki': ('Helsinki', 'ヘルシンキ', '赫尔辛基', '헬싱키', 'هلسنكي'),
    'Tromsø': ('Tromssa', 'トロムソ', '特罗姆瑟', '트롬쇠', 'ترومسو'),
    'Ivalo': ('Ivalo', 'イヴァロ', '伊瓦洛', '이발로', 'إيفالو'),
    'To Kilpisjärvi through Kittilä': ('Kilpisjärvelle Kittilän kautta', 'キッティラ経由でキルピスヤルヴィへ', '经基蒂莱前往基尔皮斯耶尔维', '키틸래를 거쳐 킬피스얘르비로', 'إلى كيلبيسيارفي عبر كيتيلا'),
    'From Helsinki daily, all year. In winter there are direct flights from London, Paris, Frankfurt, Amsterdam and Zurich, among others.': ('Helsingistä päivittäin ympäri vuoden. Talvella suoria lentoja on muun muassa Lontoosta, Pariisista, Frankfurtista, Amsterdamista ja Zürichistä.', 'ヘルシンキからは通年毎日。冬はロンドン、パリ、フランクフルト、アムステルダム、チューリッヒなどから直行便があります。', '赫尔辛基全年每日有航班。冬季有伦敦、巴黎、法兰克福、阿姆斯特丹、苏黎世等地的直飞航班。', '헬싱키에서는 연중 매일 운항합니다. 겨울에는 런던, 파리, 프랑크푸르트, 암스테르담, 취리히 등에서 직항편이 있습니다.', 'من هلسنكي يوميًا على مدار العام. وفي الشتاء رحلات مباشرة من لندن وباريس وفرانكفورت وأمستردام وزيورخ وغيرها.'),
    'Kittilä airport, Finland': ('Kittilän lentokenttä', 'キッティラ空港（フィンランド）', '基蒂莱机场（芬兰）', '키틸래 공항(핀란드)', 'مطار كيتيلا، فنلندا'),
    'About 280 km, no border to cross': ('Noin 280 km, ei rajanylitystä', '約280 km、国境越えなし', '约 280 公里，无需过境', '약 280 km, 국경을 넘지 않습니다', 'نحو 280 كم دون عبور حدود'),
    'By road, 3.5–4 hours': ('Autolla 3,5–4 tuntia', '車で3.5〜4時間', '车程 3.5–4 小时', '차로 3.5~4시간', 'بالسيارة، من ثلاث ساعات ونصف إلى أربع'),
    'Kittilä': ('Kittilä', 'キッティラ', '基蒂莱', '키틸래', 'كيتيلا'),
    'text|Kilpisjärvi': ('Kilpisjärvi', 'キルピスヤルヴィ', '基尔皮斯耶尔维', '킬피스얘르비', 'كيلبيسيارفي'),
    'text|Inari': ('Inari', 'イナリ', '伊纳里', '이나리', 'إيناري'),
    'text|Lapland': ('Lappi', 'ラップランド', '拉普兰', '라플란드', 'لابلاند'),
    'Norway': ('Norja', 'ノルウェー', '挪威', '노르웨이', 'النرويج'),
    'Sweden': ('Ruotsi', 'スウェーデン', '瑞典', '스웨덴', 'السويد'),
    'Finland': ('Suomi', 'フィンランド', '芬兰', '핀란드', 'فنلندا'),
    '2–2.5 h': ('2–2,5 h', '2〜2.5時間', '2–2.5 小时', '2~2.5시간', '2–2.5 س'),
    '3.5–4 h': ('3,5–4 h', '3.5〜4時間', '3.5–4 小时', '3.5~4시간', '3.5–4 س'),
    '50 min': ('50 min', '50分', '50 分钟', '50분', '50 د'),
    'Map: direct winter flights from Europe to Lapland': ('Kartta: talven suorat lennot Euroopasta Lappiin', '地図：冬のヨーロッパからラップランドへの直行便', '地图：冬季欧洲直飞拉普兰的航线', '지도: 유럽에서 라플란드로 가는 겨울 직항편', 'خريطة: رحلات الشتاء المباشرة من أوروبا إلى لابلاند'),
    'Map of Lapland: by road from Tromsø or Kittilä to Kilpisjärvi, and from Ivalo to Inari': ('Lapin kartta: maanteitse Tromssasta tai Kittilästä Kilpisjärvelle ja Ivalosta Inariin', 'ラップランドの地図：トロムソまたはキッティラからキルピスヤルヴィ、イヴァロからイナリへの陸路', '拉普兰地图：从特罗姆瑟或基蒂莱经公路到基尔皮斯耶尔维，从伊瓦洛到伊纳里', '라플란드 지도: 트롬쇠 또는 키틸래에서 킬피스얘르비까지, 이발로에서 이나리까지의 도로', 'خريطة لابلاند: برًا من ترومسو أو كيتيلا إلى كيلبيسيارفي، ومن إيفالو إلى إيناري'),
}

T.update({
    'Two double beds, room for two more in summer': ('Kaksi parivuodetta, kesällä tilaa kahdelle lisää', 'ダブルベッド2台、夏はさらに2名分', '两张双人床，夏季可再住两人', '더블 침대 2개, 여름에는 2명 추가 가능', 'سريران مزدوجان، ومتّسع لشخصين إضافيين صيفًا'),
    'Included': ('Kuuluu hintaan', '料金に含まれるもの', '价格包含', '요금에 포함', 'مشمول في السعر'),
    'Bed linen, final cleaning and a caretaker on call 24/7': ('Liinavaatteet, loppusiivous ja talonmies 24/7', 'リネン、退去時の清掃、24時間対応の管理人', '床品、退房清洁和全天候管家', '침구, 퇴실 청소, 24시간 관리인', 'بياضات الأسرّة والتنظيف النهائي ومشرف على مدار الساعة'),
    'The cabin is warm when you arrive. After that you keep the wood stove going.': ('Mökki on lämmin, kun saavut. Sen jälkeen pidät itse tulen yllä puuhellassa.', 'ご到着時には室内が暖まっています。その後の薪ストーブの火の番はご自身で。', '您抵达时屋内已经暖好，之后由您照看柴火炉。', '도착하실 때 실내는 따뜻합니다. 그 후에는 장작 스토브의 불을 직접 지키셔야 합니다.', 'ستجدون الكوخ دافئًا عند وصولكم، وبعد ذلك تتولّون أنتم إبقاء موقد الحطب مشتعلًا.'),
    'Kilpisjärvi: heating throughout your stay': ('Kilpisjärvi: lämmitys koko loman ajan', 'キルピスヤルヴィ：滞在中の暖房', '基尔皮斯耶尔维：入住期间的供暖', '킬피스얘르비: 머무시는 동안의 난방', 'كيلبيسيارفي: التدفئة طوال إقامتكم'),
    'Inari: a warm cabin when you arrive': ('Inari: mökki on lämmin saapuessasi', 'イナリ：ご到着時に暖まった室内', '伊纳里：抵达时屋内已暖好', '이나리: 도착 시 따뜻하게 데워진 실내', 'إيناري: كوخ دافئ عند وصولكم'),
    'Bed linen and final cleaning': ('Liinavaatteet ja loppusiivous', 'リネンと退去時の清掃', '床品和退房清洁', '침구와 퇴실 청소', 'بياضات الأسرّة والتنظيف النهائي'),
    'Upkeep and a line to the caretaker, 24/7': ('Ylläpito ja yhteys talonmieheen 24/7', '建物の管理と、管理人への24時間連絡', '房屋维护和全天候管家联系', '건물 관리와 24시간 관리인 연락', 'العناية بالمكان والتواصل مع المشرف على مدار الساعة'),
    'Included in the price': ('Kuuluu hintaan', '料金に含まれるもの', '价格包含', '요금에 포함', 'مشمول في السعر'),
    'We can also arrange': ('Järjestämme pyynnöstä', 'ご希望に応じて手配します', '我们还可以安排', '요청 시 준비해 드립니다', 'يمكننا أيضًا ترتيب'),
})

# Kilpisjärven huvilan sivu on toistaiseksi vain englanniksi ja suomeksi: monikossa on vain suomi.
T.update({k: (v,) for k, v in {
    'Log villa in Kilpisjärvi with whirlpool bath and sauna | Lapland Whispers': 'Hirsihuvila Kilpisjärvellä: poreamme ja sauna | Lapland Whispers',
    'A new log villa by lake Kilpisjärvi with a whirlpool bath, a sauna and a straight view of Saana fell. A quiet alternative to Rovaniemi and Levi, from €450 a night.':
        'Uusi hirsihuvila Kilpisjärven rannalla: poreamme, sauna ja suora näkymä Saanalle. Rauhallinen vaihtoehto Rovaniemelle ja Leville, alkaen 450 €/yö.',
    'Log villa in Kilpisjärvi': 'Hirsihuvila Kilpisjärvellä',
    'The whole villa for your group, with a whirlpool bath, a sauna and a straight view of Saana fell. From €450 a night.':
        'Koko huvila omalle seurueellesi: poreamme, sauna ja suora näkymä Saanatunturille. Alkaen 450 €/yö.',
    'Right by the lake, two floors, all yours': 'Aivan rannalla, kahdessa kerroksessa, vain teille',
    'What you get': 'Mitä saat',
    'A whirlpool bath under the open sky': 'Poreamme taivasalla',
    'The bath is outside, by the glazed terraces. On a clear winter night you can watch the northern lights from warm water.':
        'Poreamme on ulkona lasitettujen terassien luona. Kirkkaana talviyönä voit katsella revontulia lämpimästä vedestä.',
    'A sauna and a fireplace': 'Sauna ja takka',
    'After a day on the fells you warm up in your own sauna and sit down by the fire. You share neither with anyone.':
        'Tunturipäivän jälkeen lämmittelet omassa saunassa ja istahdat takkatulen ääreen. Et jaa kumpaakaan muiden kanssa.',
    'A kitchen for the whole group': 'Keittiö koko seurueelle',
    'The kitchen is fully equipped and opens to a long stone table. You can cook together, or we can arrange a private chef.':
        'Keittiö on täysin varusteltu, ja sen vieressä on pitkä kivipöytä. Voitte kokata yhdessä, tai järjestämme teille privaattikokin.',
    'Everything ready when you arrive': 'Kaikki on valmiina, kun saavut',
    'You and your needs are looked after. The caretaker can be reached 24/7.': 'Sinusta ja tarpeistasi pidetään huolta. Talonmies on tavoitettavissa 24/7.',
    'When to come to Kilpisjärvi': 'Milloin Kilpisjärvelle kannattaa tulla',
    'Northern lights: September to early April': 'Revontulet: syyskuusta huhtikuun alkuun',
    'On dark, cloudless nights the northern lights show at Kilpisjärvi on three nights in four. At Levi and Ylläs it is about every second night, according to the Finnish Meteorological Institute. March and early April are the best time.':
        'Ilmatieteen laitoksen mukaan revontulet näkyvät Kilpisjärvellä kolmena yönä neljästä, kun yö on pimeä ja pilvetön. Levillä ja Ylläksellä ne näkyvät noin joka toinen yö. Parasta aikaa ovat maaliskuu ja huhtikuun alku.',
    'Snow and long days: March to May': 'Hanget ja pitkät päivät: maaliskuusta toukokuuhun',
    'The days are long and there is still snow on the fells. This is the time for skiing and ice fishing.':
        'Päivät ovat pitkiä ja tuntureilla on vielä lunta. Silloin on hiihdon ja pilkkimisen aika.',
    'Midnight sun: late May to late July': 'Yötön yö: toukokuun lopulta heinäkuun loppupuolelle',
    'The sun stays up all night. You can start a walk at ten in the evening and come back in full daylight.':
        'Aurinko ei laske lainkaan. Voit lähteä retkelle iltakymmeneltä ja palata täydessä päivänvalossa.',
    'Autumn colours: September': 'Ruska: syyskuu',
    'The fells turn red and yellow, and the nights are dark enough for northern lights again.':
        'Tunturit värjäytyvät punaisiksi ja keltaisiksi, ja yöt ovat taas tarpeeksi pimeitä revontulille.',
    'How to get to the villa': 'Näin pääset huvilalle',
    'From Tromsø, 2 to 2.5 hours': 'Tromssasta 2–2,5 tuntia',
    'Tromsø airport in Norway is the closest. You drive a rental car or take a pre-booked taxi. The border is inside Schengen, but carry ID.':
        'Lähin lentokenttä on Norjan Tromssassa. Tulet vuokra-autolla tai ennakkoon varatulla taksilla. Raja on Schengen-alueen sisällä, mutta ota henkilötodistus mukaan.',
    'From Kittilä, 3.5 to 4 hours': 'Kittilästä 3,5–4 tuntia',
    'Kittilä airport is about 280 km away, and there is no border to cross. There are daily flights from Helsinki all year.':
        'Kittilän lentokentälle on noin 280 km, eikä matkalla ylitetä rajaa. Helsingistä lennetään päivittäin ympäri vuoden.',
    'A road to the door': 'Autotie pihaan asti',
    'You drive all the way to the villa. Kilpisjärvi village and all the travel services you need are close by.':
        'Ajat autolla huvilalle asti. Kilpisjärven kylä ja kaikki tarpeelliset matkailupalvelut ovat lähellä.',
    'Pets': 'Lemmikit',
    'Not allowed': 'Eivät ole sallittuja',
    'Heating, bed linen, final cleaning and a caretaker on call 24/7': 'Lämmitys, liinavaatteet, loppusiivous ja talonmies 24/7',
    'Rovaniemi, Levi or Kilpisjärvi?': 'Rovaniemi, Levi vai Kilpisjärvi?',
    'Rovaniemi, if you come for Santa Claus': 'Rovaniemi, jos tulet joulupukin takia',
    'Rovaniemi is Lapland’s busiest destination, with 1.6 million overnight stays in 2025. It suits you if Santa Claus Village is the reason for your trip.':
        'Rovaniemi on Lapin vilkkain matkakohde, jossa yövyttiin vuonna 2025 yhteensä 1,6 miljoonaa kertaa. Se sopii sinulle, jos Joulupukin Pajakylä on matkasi syy.',
    'Levi, if you come for the slopes': 'Levi, jos tulet rinteiden takia',
    'Levi has ski lifts, restaurants and a village full of people. It suits you if you want everything within walking distance.':
        'Levillä on hiihtohissit, ravintolat ja vilkas kylä. Se sopii sinulle, jos haluat kaiken kävelymatkan päähän.',
    'Kilpisjärvi, if you come for Lapland itself': 'Kilpisjärvi, jos tulet itse Lapin takia',
    'Finland’s highest fells are here, and Saana rises to 1,029 metres beside the lake. We chose Kilpisjärvi because the northern lights, the wilderness and the quiet come first here. You get a carefully built villa for your group alone.':
        'Suomen korkeimmat tunturit ovat täällä, ja Saana kohoaa järven rannalla 1 029 metriin. Valitsimme Kilpisjärven, koska täällä revontulet, erämaa ja luonnonrauha ovat etusijalla. Saat huolella rakennetun huvilan vain omalle seurueellesi.',
    'You can fly to the same airport as for Levi': 'Voit lentää samalle kentälle kuin Leville',
    'Kittilä airport serves both. Instead of the ski village you drive on to the fells of the north-western corner of Finland.':
        'Kittilän lentokenttä palvelee molempia. Hiihtokylän sijaan ajat Suomen luoteiskulman tuntureille.',
    # /lapland-month-by-month/
    'A frost-covered pine under a green band of northern lights and stars':
        'Huurteinen mänty vihreiden revontulten ja tähtien alla',
    'A still lake at dusk, a pink cloud reflected between two pines':
        'Tyyni järvi iltahämärässä, vaaleanpunainen pilvi heijastuu kahden männyn välissä',
    'A white reindeer with tall antlers walking through golden grass beside a foggy lake':
        'Suurisarvinen valkoinen poro kulkee kullankeltaisessa heinikossa sumuisen järven rannalla',
    'A white, open fell with one small figure in the distance under a pale sky':
        'Valkoinen avotunturi, kaukana yksi pieni hahmo vaalean taivaan alla',
    'An open stream between rounded banks of snow, low sun on the tops of the pines':
        'Sula puro pyöreiden lumipenkkojen välissä, matala aurinko mäntyjen latvoissa',
    'Saana fell in full summer green, mirrored in a still blue lake, snow on the mountains of Norway behind':
        'Kesänvihreä Saana peilautuu tyyneen siniseen järveen, taustalla lunta Norjan vuorilla',
    'Saana fell in red and orange autumn colours above a calm lake':
        'Saana punaisessa ja oranssissa ruskassa tyynen järven yllä',
    'Saana glowing pink in the last light above the lit windows of Kilpisjärvi village':
        'Saana hehkuu vaaleanpunaisena päivän viimeisessä valossa Kilpisjärven kylän valaistujen ikkunoiden yllä',
    'Saana in four months':
        'Saana neljänä kuukautena',
    '. Every year is different, so check the conditions before you go.':
        '. Vuodet ovat erilaisia, joten tarkista olosuhteet ennen lähtöä.',
    'Metsähallitus':
        'Metsähallitus',
    'See every month of the year':
        'Katso vuoden jokainen kuukausi',
    'Bare ground turning to snow':
        'Paljas maa, johon sataa lunta',
    'Deep, soft snow':
        'Paksu, pehmeä lumi',
    'Dry ground, first snow on the tops':
        'Kuiva maa, huipuilla ensilumi',
    'Dry trails':
        'Kuivat polut',
    'Eighteen hours, and dark nights again by the end of the month':
        '18 tuntia, ja kuun lopussa yöt ovat taas pimeitä',
    'Eleven and a half hours':
        '11,5 tuntia',
    'Firm snow':
        'Kantava hanki',
    'Four and a half hours. On the 28th less than two.':
        '4,5 tuntia. 28. päivä alle kaksi.',
    'More than 21 hours. From about 21 May the sun does not set.':
        'Yli 21 tuntia. Noin 21.5. alkaen aurinko ei laske.',
    'Nine hours':
        'Yhdeksän tuntia',
    'Polar night until 11 January. Two hours of sun by the 15th.':
        'Kaamos 11.1. asti. 15. päivä aurinko on ylhäällä kaksi tuntia.',
    'Seven and a half hours, and an hour more every week':
        '7,5 tuntia, ja joka viikko tunti lisää',
    'Sixteen hours':
        '16 tuntia',
    'Snow':
        'Lumi',
    'Snow high up, green by the lake':
        'Ylhäällä lunta, rannalla vihreää',
    'Snow, then meltwater':
        'Lunta, sitten sulamisvettä',
    'Snow-free trails':
        'Lumettomat polut',
    'The deepest snow of the year':
        'Vuoden paksuin lumi',
    'The first lasting snow':
        'Ensimmäinen pysyvä lumi',
    'The sun does not rise. About five hours of blue twilight.':
        'Aurinko ei nouse. Sinistä hämärää noin viisi tuntia.',
    'The sun does not set before about 22 July':
        'Aurinko ei laske ennen noin 22.7.',
    'The sun is up all day and all night':
        'Aurinko on ylhäällä yötä päivää',
    'Thirteen and a half hours':
        '13,5 tuntia',
    'Average low and high':
        'Keskimäärin alin ja ylin',
    'Daylight':
        'Päivän pituus',
    'On the ground':
        'Maasto',
    'Inari, 3 January':
        'Inari, 3. tammikuuta',
    'Inari. Month to be confirmed':
        'Inari. Kuukausi varmistettava',
    'Kilpisjärvi, 14 December':
        'Kilpisjärvi, 14. joulukuuta',
    'Kilpisjärvi, 15 June':
        'Kilpisjärvi, 15. kesäkuuta',
    'Kilpisjärvi. Month to be confirmed':
        'Kilpisjärvi. Kuukausi varmistettava',
    'Month to be confirmed':
        'Paikka ja kuukausi varmistettava',
    'Lapland, month by month':
        'Lappi kuukausi kerrallaan',
    'How long is the day?':
        'Kuinka pitkä päivä on?',
    'Not sure which month is yours?':
        'Mikä kuukausi sopisi sinulle?',
    'A lit ski track of 1.2 km is maintained from the beginning of December. Plan one thing for the light hours and nothing for the evening.':
        'Valaistua 1,2 kilometrin latua hoidetaan joulukuun alusta. Suunnittele valoisalle ajalle yksi asia ja jätä ilta vapaaksi.',
    'As cold as January, but now you have a full day of light and a long, dark evening in the same day.':
        'Yhtä kylmää kuin tammikuussa, mutta nyt samaan päivään mahtuvat valoisa päivä ja pitkä, pimeä ilta.',
    'Between two seasons. The colours are gone and the snow may stay or melt again. The trails can be icy, and it is too early to ski.':
        'Kahden vuodenajan väli. Ruska on ohi, ja lumi voi jäädä tai sulaa vielä pois. Polut voivat olla jäisiä, ja hiihtämään on liian aikaista.',
    'Come if you want the light and have no fixed plans.':
        'Tule, jos haluat valoa etkä tarvitse tarkkoja suunnitelmia.',
    'Go out in the middle of the day, on snowshoes or by snowmobile, and keep the evening for the northern lights and the sauna. Dress for −25 °C, because the coldest nights go well below the average.':
        'Lähde ulos keskellä päivää lumikengillä tai moottorikelkalla ja säästä ilta revontulille ja saunalle. Varaudu 25 asteen pakkaseen, sillä kylmimpinä öinä lämpötila laskee selvästi alle keskiarvon.',
    'Hours between sunrise and sunset in the middle of each month. In December the sun does not rise at all, and in June it does not set.':
        'Tunnit auringonnoususta auringonlaskuun kunkin kuukauden puolivälissä. Joulukuussa aurinko ei nouse lainkaan, ja kesäkuussa se ei laske.',
    'If you come once and want everything, come in March. There is sun and firm snow in the day and a dark sky at night. The Finnish Meteorological Institute names March and early April as the best time for the northern lights.':
        'Jos tulet kerran ja haluat kaiken, tule maaliskuussa. Päivällä on aurinkoa ja lunta, yöllä pimeä taivas. Ilmatieteen laitoksen mukaan maaliskuu ja huhtikuun alku ovat parasta revontuliaikaa.',
    'In the last days of August you can see the first northern lights of the season.':
        'Elokuun viimeisinä päivinä voit nähdä syksyn ensimmäiset revontulet.',
    'It suits you if you want to rest: a fire, a sauna, a book, and northern lights when the sky clears. If you want winter activities, wait until December or later.':
        'Marraskuu sopii sinulle, jos haluat levätä: takkatuli, sauna, kirja ja revontulet, kun taivas selkenee. Jos haluat talviaktiviteetteja, tule vasta joulukuussa tai myöhemmin.',
    'The other month that has a bit of everything. The fells turn red and orange, usually in the first half of the month, and the nights are dark enough for northern lights. You can hike in the day and watch the sky in the evening.':
        'Toinen kuukausi, jossa on vähän kaikkea. Tunturit värjäytyvät punaisiksi ja oransseiksi, yleensä kuun alkupuolella, ja yöt ovat jo tarpeeksi pimeitä revontulille. Päivällä voit vaeltaa ja illalla katsella taivasta.',
    'Photo to come':
        'Kuva puuttuu',
    'Spring by the calendar, winter on the fells. The sun is warm, the snow carries you and you can ski without a track.':
        'Kalenterissa kevät, tuntureilla talvi. Aurinko lämmittää, hanki kantaa ja voit hiihtää ilman latua.',
    'Still summer in the day, but the mosquitoes disappear and the evenings turn dark. This is the easiest month for long walks and for fishing.':
        'Päivällä on vielä kesä, mutta hyttyset katoavat ja illat pimenevät. Tämä on helpoin kuukausi pitkille vaelluksille ja kalastukseen.',
    'Take a husky ride or a snowmobile trip in the daylight. The snow is still soft, so you need skis or snowshoes to leave the tracks.':
        'Lähde valoisaan aikaan huskyajelulle tai moottorikelkkaretkelle. Lumi on vielä pehmeää, joten urien ulkopuolella tarvitset sukset tai lumikengät.',
    'Tell us what you want to see and do. We will tell you honestly when to come, and we can arrange ice fishing, ski trips, husky rides, a visit to a reindeer farm or a private chef.':
        'Kerro, mitä haluat nähdä ja tehdä. Sanomme suoraan, milloin kannattaa tulla. Voimme järjestää pilkkimistä, hiihtoretkiä, huskyajeluja, porotilavierailun tai yksityisen kokin.',
    'Temperatures are averages for 1991–2020 from the Finnish Meteorological Institute. Trail and ice conditions follow':
        'Lämpötilat ovat Ilmatieteen laitoksen keskiarvoja vuosilta 1991–2020. Polkujen ja jään tiedot perustuvat lähteeseen',
    'The colours last only a week or two and nobody can promise the exact dates. The boat to Malla stops towards the end of the month.':
        'Ruska kestää vain viikon tai kaksi, eikä kukaan voi luvata tarkkoja päiviä. Mallan vene lopettaa kuun loppupuolella.',
    'The dark, long evenings are good for northern lights before the lake freezes over. Come for the sky and the quiet.':
        'Pitkät, pimeät illat sopivat revontulille, ennen kuin järvi jäätyy. Tule taivaan ja hiljaisuuden takia.',
    'Short days, and perhaps not yet enough snow to light up the landscape or to ski on.':
        'Päivät ovat lyhyitä, eikä lunta ole välttämättä vielä niin paljon, että se valaisisi maiseman tai riittäisi hiihtoon.',
    'The first week or two still has dark nights for northern lights. After that the nights are too light.':
        'Ensimmäisen viikon tai kahden aikana yöt ovat vielä tarpeeksi pimeitä revontulille. Sen jälkeen ne ovat liian valoisia.',
    'The month for hiking. The trail to the top of Saana is 4.3 km each way and takes four to six hours there and back.':
        'Vaelluksen kuukausi. Polku Saanan huipulle on 4,3 kilometriä suuntaansa, ja edestakaiseen matkaan menee neljästä kuuteen tuntia.',
    'The most difficult month to recommend. Early May can still give you good skiing. From the middle of the month the snow is too soft to ski on and the ground too wet to walk on.':
        'Vaikein kuukausi suositella. Toukokuun alussa voi vielä hiihtää hyvin. Kuun puolivälistä lumi on liian pehmeää hiihtoon ja maa liian märkää kävelyyn.',
    'The polar night begins on 1 December. It is not black. For a few hours around noon the snow turns blue and the top of Saana pink, and by three in the afternoon it is night.':
        'Kaamos alkaa 1. joulukuuta. Se ei ole mustaa. Keskipäivän tienoilla lumi on muutaman tunnin sinistä ja Saanan laki vaaleanpunainen, ja kolmelta iltapäivällä on yö.',
    'The ski tracks are maintained from the beginning of March. Ski, fish through the ice or cross the frozen lake to the point where Finland, Sweden and Norway meet.':
        'Latuja hoidetaan maaliskuun alusta. Hiihdä, pilki tai ylitä jäätynyt järvi Kolmen valtakunnan rajapyykille, jossa Suomi, Ruotsi ja Norja kohtaavat.',
    'The sun comes back around 12 January. Until then you get a few hours of blue and pink light around noon.':
        'Aurinko palaa noin 12. tammikuuta. Siihen asti keskipäivän tienoilla on muutama tunti sinistä ja vaaleanpunaista valoa.',
    'This is the same fell, Saana, in four different months. Below you will find every month of the year: how light and how cold it is, what is on the ground and what you can do. The photos are our own, and the figures are from Kilpisjärvi.':
        'Sama tunturi, Saana, neljänä eri kuukautena. Alla on vuoden jokainen kuukausi: miten valoisaa ja kylmää on, millainen maasto on ja mitä voit tehdä. Kuvat ovat omiamme, ja luvut ovat Kilpisjärveltä.',
    'Winter and summer meet here. The ice on Lake Kilpisjärvi usually breaks up around the middle of June, and there can still be snow on the slopes of Saana at Midsummer.':
        'Talvi ja kesä kohtaavat. Kilpisjärven jäät lähtevät yleensä kesäkuun puolivälin tienoilla, ja Saanan rinteillä voi olla lunta vielä juhannuksena.',
    'You can take the boat to Malla and walk to the point where three countries meet. Bring something against mosquitoes. They are here from Midsummer until about the middle of August.':
        'Voit mennä veneellä Mallaan ja kävellä Kolmen valtakunnan rajapyykille. Ota mukaan hyttyskarkotetta. Hyttysiä on juhannuksesta noin elokuun puoliväliin.',
    'You can walk at midnight in full sun. Keep to the trails near the village, because higher up the snow and the streams can stop you. There are no northern lights until autumn.':
        'Voit kävellä keskiyöllä täydessä auringossa. Pysy kylän lähipoluilla, koska ylempänä lumi ja purot voivat pysäyttää sinut. Revontulia ei näy ennen syksyä.',
    'Lapland month by month: light, weather and what to do':
        'Lappi kuukausi kerrallaan: valo, sää ja tekeminen',
    'What Lapland looks like in every month of the year: hours of daylight, average temperatures, snow, northern lights and what you can do in Kilpisjärvi.':
        'Millaista Lapissa on vuoden jokaisena kuukautena: päivän pituus, keskilämpötilat, lumi, revontulet ja se, mitä Kilpisjärvellä voi tehdä.',
    '+3 to +9 °C':
        '+3…+9 °C',
    '+4 to +12 °C':
        '+4…+12 °C',
    '+7 to +14 °C':
        '+7…+14 °C',
    '+8 to +16 °C':
        '+8…+16 °C',
    '−1 to +6 °C':
        '−1…+6 °C',
    '−10 to −3 °C':
        '−10…−3 °C',
    '−14 to −4 °C':
        '−14…−4 °C',
    '−15 to −6 °C':
        '−15…−6 °C',
    '−17 to −8 °C':
        '−17…−8 °C',
    '−3 to +2 °C':
        '−3…+2 °C',
    '−8 to +1 °C':
        '−8…+1 °C',
    'January':
        'Tammikuu',
    'February':
        'Helmikuu',
    'March':
        'Maaliskuu',
    'April':
        'Huhtikuu',
    'May':
        'Toukokuu',
    'June':
        'Kesäkuu',
    'July':
        'Heinäkuu',
    'August':
        'Elokuu',
    'October':
        'Lokakuu',
    'November':
        'Marraskuu',
    'December':
        'Joulukuu',
}.items()})
