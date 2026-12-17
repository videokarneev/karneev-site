#!/usr/bin/env python3
"""Generates the static HTML pages of karneev.org in English (/) and Russian (/ru/).

All content lives in the data blocks below. Every text is a pair: {"en": ..., "ru": ...}.
Edit them and run:
    python3 tools/build.py
The output (index.html, interactive_3d/, visual_production/, personal_work/, ru/..., 404.html,
sitemap.xml) is written to the repository root and is what gets published.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://karneev.org"
META = json.load(open(os.path.join(ROOT, "tools", "meta.json")))  # image sizes
LANGS = ["en", "ru"]
PREFIX = {"en": "", "ru": "/ru"}

# Visitor counters. Paste the counter number between the quotes and rebuild; empty = no counter.
YANDEX_METRIKA_ID = ""   # e.g. "12345678"
GOOGLE_ANALYTICS_ID = ""  # e.g. "G-XXXXXXXXXX"

PERSON = {
    "name": {"en": "Viktor Karneev", "ru": "Виктор Карнеев"},
    "role": {"en": "Interactive 3D & Visual Production Specialist",
             "ru": "Специалист по интерактивному 3D и визуальному продакшену"},
    "phone": "+374 44 151 988",
    "email": "karneev.contact@gmail.com",
    "telegram": "https://t.me/Karneev88",
    "instagram": "https://www.instagram.com/karneev_photo",
    "linkedin": "https://www.linkedin.com/in/viktor-karneev-610a873a8/",
    "cv": {"en": "/assets/cv/Viktor-Karneev-CV-EN.pdf", "ru": "/assets/cv/Viktor-Karneev-CV-RU.pdf"},
}

# Interface texts
T = {
    "nav_home": {"en": "Home", "ru": "Главная"},
    "nav_i3d": {"en": "Interactive 3D", "ru": "Интерактивное 3D"},
    "nav_vp": {"en": "Visual Production", "ru": "Визуальный продакшен"},
    "nav_pw": {"en": "Personal Work", "ru": "Личные работы"},
    "nav_contacts": {"en": "Contacts", "ru": "Контакты"},
    "menu": {"en": "Menu", "ru": "Меню"},
    "portfolio": {"en": "Portfolio", "ru": "Портфолио"},
    "play": {"en": "Play video", "ru": "Смотреть видео"},
    "cv": {"en": "Download CV (PDF)", "ru": "Скачать резюме (PDF)"},
    "lead": {
        "en": "I design interactive WebGL scenes and create high-quality visual content for products, architecture and marketing — from real-estate presentations people can explore in the browser to photorealistic renders and composites.",
        "ru": "Создаю интерактивные WebGL-сцены и визуальный контент для недвижимости, архитектуры и маркетинга: от презентаций объектов, которые можно изучать прямо в браузере, до фотореалистичных рендеров и композитинга."},
    "see_work": {"en": "See the work", "ru": "Смотреть работы"},
    "portrait_alt": {"en": "Portrait of Viktor Karneev", "ru": "Портрет Виктора Карнеева"},
    "selected": {"en": "Selected work", "ru": "Избранные работы"},
    "all_i3d": {"en": "All Interactive 3D projects", "ru": "Все интерактивные 3D-проекты"},
    "tools_eyebrow": {"en": "Pipeline & tools", "ru": "Инструменты"},
    "tools_h": {"en": "How I work", "ru": "Как я работаю"},
    "tools_sub": {"en": "My main set of tools for modeling, visualization, compositing and WebGL.",
                  "ru": "Основной набор инструментов для моделирования, визуализации, композитинга и WebGL."},
    "home_title": {"en": "Viktor Karneev — Interactive 3D & Visual Production",
                   "ru": "Виктор Карнеев — интерактивное 3D и визуальный продакшен"},
    "home_desc": {
        "en": "Viktor Karneev creates interactive WebGL scenes for real estate and architecture, photorealistic 3D visualizations and compositing. Based in Armenia, working worldwide.",
        "ru": "Виктор Карнеев создаёт интерактивные WebGL-сцены для недвижимости и архитектуры, фотореалистичные 3D-визуализации и композитинг. Армения, работа с компаниями по всему миру."},
    "i3d_intro": {
        "en": "Interactive 3D scenes let people explore architecture and objects directly in the browser. I build WebGL solutions for presenting real estate, architectural projects and visual concepts, where users can freely navigate the space and interact with the environment.",
        "ru": "Интерактивные 3D-сцены позволяют изучать архитектуру и объекты прямо в браузере. Я создаю WebGL-решения для презентации недвижимости, архитектурных проектов и визуальных концепций, где пользователь свободно перемещается по пространству и взаимодействует с окружением."},
    "projects": {"en": "Projects", "ru": "Проекты"},
    "i3d_title": {"en": "Interactive 3D & WebGL — Viktor Karneev", "ru": "Интерактивное 3D и WebGL — Виктор Карнеев"},
    "i3d_desc": {
        "en": "Interactive WebGL presentations for real estate and architecture: floor and block selectors, virtual walks, villa and apartment presentations.",
        "ru": "Интерактивные WebGL-презентации для недвижимости и архитектуры: выбор этажей и блоков, виртуальные прогулки, презентации вилл и апартаментов."},
    "vp_intro": {
        "en": "3D visualizations and product modeling, compositing, promotional imagery and presentation graphics. I combine 3ds Max, Photoshop and other tools, adapting the workflow to each task.",
        "ru": "3D-визуализации и предметное моделирование, композитинг, рекламные изображения и графика для презентаций. Сочетаю 3ds Max, Photoshop и другие инструменты, подбирая процесс под каждую задачу."},
    "vp_title": {"en": "Visual Production — 3D visualization & compositing — Viktor Karneev",
                 "ru": "Визуальный продакшен — 3D-визуализация и композитинг — Виктор Карнеев"},
    "vp_desc": {"en": "3D visualization, photo compositing, product modeling and presentation graphics by Viktor Karneev.",
                "ru": "3D-визуализация, фотокомпозитинг, предметное моделирование и графика для презентаций. Работы Виктора Карнеева."},
    "pw_intro": {
        "en": "Photography has always been not only a profession for me, but a true passion. Here are my authorial photographs and visual explorations — most of them made before 2022, before AI tools.",
        "ru": "Фотография всегда была для меня не только профессией, но и настоящей страстью. Здесь мои авторские фотографии и визуальные эксперименты — большинство сделано до 2022 года, до появления нейросетей."},
    "pw_alt": {"en": "Photograph by Viktor Karneev", "ru": "Фотография Виктора Карнеева"},
    "pw_title": {"en": "Personal Work — Photography — Viktor Karneev", "ru": "Личные работы — фотография — Виктор Карнеев"},
    "pw_desc": {"en": "Authorial photography by Viktor Karneev: portraits, staged scenes and landscapes.",
                "ru": "Авторская фотография Виктора Карнеева: портреты, постановочные сцены и пейзажи."},
    "foot_h": {"en": "Based in Armenia,<br>working with companies worldwide.",
               "ru": "Нахожусь в Армении,<br>работаю с компаниями по всему миру."},
    "write_email": {"en": "Write an email", "ru": "Написать на почту"},
    "phone": {"en": "Phone", "ru": "Телефон"},
}

TOOLS = [
    ({"en": "WebGL", "ru": "WebGL"},
     {"en": "Interactive 3D scenes that run directly in the browser. Optimization of models and scenes for real-time visualization.",
      "ru": "Интерактивные 3D-сцены, которые работают прямо в браузере. Оптимизация моделей и сцен для визуализации в реальном времени."}),
    ({"en": "3ds Max / Corona Renderer", "ru": "3ds Max / Corona Renderer"},
     {"en": "3D modeling and scene preparation. Photorealistic renders for architecture and presentation materials.",
      "ru": "3D-моделирование и подготовка сцен. Фотореалистичные рендеры для архитектуры и презентационных материалов."}),
    ({"en": "Photoshop", "ru": "Photoshop"},
     {"en": "Compositing, image processing and final refinement of visualizations. Integration of 3D graphics into photography.",
      "ru": "Композитинг, обработка изображений и финальная доводка визуализаций. Интеграция 3D-графики в фотографию."}),
    ({"en": "CorelDRAW", "ru": "CorelDRAW"},
     {"en": "Vector graphics, diagrams, illustrations and design elements for presentations and visual materials.",
      "ru": "Векторная графика, схемы, иллюстрации и элементы дизайна для презентаций и визуальных материалов."}),
    ({"en": "AutoCAD / Kompas-3D", "ru": "AutoCAD / Компас-3D"},
     {"en": "Work with technical drawings and engineering documentation.",
      "ru": "Работа с чертежами и инженерной документацией."}),
    ({"en": "AI tools", "ru": "Нейросети"},
     {"en": "Generative AI for developing visual concepts, accelerating the workflow and refining images.",
      "ru": "Генеративные нейросети для разработки визуальных концепций, ускорения работы и доработки изображений."}),
]

# Featured live embed on the Interactive 3D page (it has its own "view in 3D" button)
FEATURED = {
    "src": "https://xrplace.io/apartment/index.html",
    "title": {"en": "Apartment explorer", "ru": "Интерактивная квартира"},
    "desc": {"en": "A live WebGL apartment presentation — rotate, zoom and walk through the space.",
             "ru": "Живая WebGL-презентация квартиры: вращайте, приближайте и осматривайте планировку."},
}

VIDEOS = [  # (youtube id, title)
    ("ua0N4ZhShAU", {"en": "Cottage settlement in Batumi", "ru": "Коттеджный посёлок в Батуми"}),
    ("XvK-BvnKjiM", {"en": "Apartment presentation with a floor selector for a project in Bali",
                     "ru": "Презентация апартаментов с выбором этажа для проекта на Бали"}),
    ("eJZimO2_xic", {"en": "The OKTO developer’s website with an interactive 3D widget",
                     "ru": "Сайт застройщика OKTO с интерактивным 3D-виджетом"}),
    ("UzruWbagsUo", {"en": "A virtual walk through a city courtyard", "ru": "Виртуальная прогулка по городскому двору"}),
    ("ZhbcZwYEXa8", {"en": "A virtual walk through a city district", "ru": "Виртуальная прогулка по городскому району"}),
    ("jXBJfqteqWw", {"en": "A virtual exhibition of visual art", "ru": "Виртуальная выставка визуального искусства"}),
    ("KpIFWx_GQXo", {"en": "A presentation of a villa with a finished interior", "ru": "Презентация виллы с готовым интерьером"}),
    ("vbfhEeqHtXk", {"en": "A building model presentation with a block selector",
                     "ru": "Презентация модели здания с выбором блока"}),
]

PROJECTS = [  # (title, short description, image numbers from assets/img/vp)
    ({"en": "3D photo compositing", "ru": "3D-композитинг в фотографию"},
     {"en": "A 3D object integrated into a real photograph with matched light and perspective.",
      "ru": "3D-объект, встроенный в реальную фотографию с учётом света и перспективы."}, [1, 2]),
    ({"en": "Plan to reality", "ru": "От плана к реальности"},
     {"en": "Turning floor plans and drawings into a readable photorealistic layout.",
      "ru": "Превращение планировок и чертежей в наглядную фотореалистичную схему."}, [3, 4]),
    ({"en": "Book set visualizations", "ru": "Визуализация набора книг"},
     {"en": "Promotional 3D visuals for an author’s ebooks and workbooks.",
      "ru": "Рекламные 3D-изображения электронных книг и рабочих тетрадей автора."}, [5, 6, 7]),
    ({"en": "Expand the scene", "ru": "Расширение сцены"},
     {"en": "Extending a building render with landscape and surroundings.",
      "ru": "Дополнение рендера здания ландшафтом и окружением."}, [8, 9]),
    ({"en": "Portrait relighting for YouTube", "ru": "Пересвет портрета для YouTube"},
     {"en": "Rebuilding the light of a portrait for a YouTube cover.",
      "ru": "Перестройка света в портрете для обложки YouTube-видео."}, [10, 11]),
    ({"en": "3D modelling: bottle assets", "ru": "3D-моделирование: бутылки"},
     {"en": "Production-ready bottle models with UV and label placement.",
      "ru": "Готовые к работе модели бутылок с UV-развёрткой и размещением этикеток."}, [12, 13]),
    ({"en": "3D house visualizations", "ru": "3D-визуализации домов"},
     {"en": "A series of private house visualizations from different angles.",
      "ru": "Серия визуализаций частных домов с разных ракурсов."}, [14, 15, 16]),
    ({"en": "Photorealistic detail addition", "ru": "Фотореалистичное добавление деталей"},
     {"en": "Adding a 3D event setup into an aerial photograph.",
      "ru": "Добавление 3D-оформления мероприятия в аэрофотоснимок."}, [17, 18]),
    ({"en": "AI image generation", "ru": "Генерация изображений нейросетями"},
     {"en": "Concept imagery produced with generative AI and refined in Photoshop.",
      "ru": "Концепт-изображения, созданные генеративным ИИ и доработанные в Photoshop."}, [19, 20]),
]

# --- New Interactive 3D page (test): projects grouped by product type -------------------------
# Each case: poster image, title, description, tag; "video" is a YouTube id, "live" is a scene URL.
# "variants" adds numbered layout buttons under the live scene (values for ?unit= in the scene URL).
XR = "https://xrplace.io"
V2 = {
    "intro": {
        "en": "Interactive 3D helps sell real estate even before construction starts: buyers pick an apartment, look around the territory and check the location right in the browser, on a computer or a phone, with no app to install. Below are four kinds of these tools. Every scene is live and working — open any of them and try.",
        "ru": "Интерактивное 3D помогает продавать недвижимость ещё до начала стройки: покупатель сам выбирает квартиру, осматривает территорию и оценивает локацию прямо в браузере, на компьютере и на телефоне, без установки приложений. Ниже четыре типа таких инструментов. Все сцены рабочие — откройте любую и попробуйте."},
    "watch": {"en": "Watch video", "ru": "Смотреть видео"},
    "open": {"en": "Open live", "ru": "Открыть вживую"},
    "demo": {"en": "Demo", "ru": "Демо"},
    "case": {"en": "Client project", "ru": "Проект для клиента"},
    "fs_on": {"en": "Full screen", "ru": "На весь экран"},
    "fs_off": {"en": "Exit full screen", "ru": "Свернуть"},
    "title": {"en": "Interactive 3D for real estate — Viktor Karneev", "ru": "Интерактивное 3D для недвижимости — Виктор Карнеев"},
}
# Live scene embedded right on the page (light, has its own "view in 3D" button)
V2_APARTMENT = {
    "src": XR + "/apartment/index.html",
    "title": {"en": "Interactive apartment", "ru": "Интерактивная квартира"},
    "desc": {"en": "A WebGL apartment presentation: rotate, zoom and walk through the space.",
             "ru": "WebGL-презентация квартиры: вращайте, приближайте и осматривайте планировку."},
}
V2_SECTIONS = [
    {"title": {"en": "Sales catalogs", "ru": "Каталоги продаж"},
     "sub": {"en": "The whole building on one screen: facade, floors, apartments, table and map, with filters by rooms, area, price and floor.",
             "ru": "Весь дом на одном экране: фасад, этажи, квартиры, таблица и карта, с фильтрами по комнатам, площади, цене и этажу."},
     "featured": {
         "src": XR + "/catalog/union-tower/",
         "crop": True,  # the app draws a light frame around the scene; cut it off (see .media.crop in site.css)
         "heavy": "scenes/union-tower",  # ~40 MB: loads at once on computers, on phones only after a tap on this poster
         "title": {"en": "Union Tower — catalog with 360° spins and a map", "ru": "Union Tower — каталог со спинами и картой"},
         "desc": {"en": "A residential complex with a 360° spin of the building, floors, an apartment table and a map.",
                  "ru": "Жилой комплекс с вращением здания на 360°, этажами, таблицей квартир и картой."}},
     "cases": []},
    {"title": {"en": "3D maps", "ru": "3D-карты"},
     "sub": {"en": "The project on a real map. Every object is placed by exact geographic coordinates, and routes to points of interest are built in, with distance and travel time. Day and night modes.",
             "ru": "Проект на настоящей карте. Каждый объект ставится по точным географическим координатам, а до точек интереса прокладываются маршруты с расстоянием и временем в пути. Дневной и ночной режим."},
     "cases": [
         {"poster": "scenes/kura-kura-bali", "tag": "case", "live": "https://www.xrplace.io/scenes/island-bali/",
          "title": {"en": "Kura Kura Bali — 3D map for selling land plots", "ru": "Kura Kura Bali — 3D-карта для продажи участков"},
          "desc": {"en": "An island map with districts, points of interest and routes with distance and travel time.",
                   "ru": "Карта острова с районами, точками интереса и маршрутами с расстоянием и временем в пути."}},
         {"poster": "scenes/prime-industrial-city", "tag": "case",
          "live": "https://www.xrplace.io/scenes/prime-industrial-city/demo-1/#/3dmap",
          "title": {"en": "Prime Industrial City — 3D map, Riyadh", "ru": "Prime Industrial City — 3D-карта, Эр-Рияд"},
          "desc": {"en": "Routes from the site to the airport, the city centre and the dry port, with a night mode.",
                   "ru": "Маршруты от площадки до аэропорта, центра города и сухого порта, с ночным режимом."}},
     ]},
    {"title": {"en": "Apartment plans", "ru": "Планировки квартир"},
     "sub": {"en": "Every unit as a furnished top-down plan that opens in 3D with one button. Embedded into the developer’s website.",
             "ru": "Каждая квартира — меблированный план сверху, который одной кнопкой открывается в 3D. Встраивается в сайт застройщика."},
     "featured": V2_APARTMENT,
     "cases": [
         {"poster": "video/eJZimO2_xic", "tag": "case", "video": "eJZimO2_xic",
          "live": "https://www.xrplace.io/scenes/okto/arthouse/final/index.html?unit=001a",
          # one apartment per layout type (the 48 apartments of blocks A and B use 11 different layouts)
          "variants": ["001a", "003b", "004b", "005b", "009b", "002a", "008a", "009a", "006a", "020a", "023a"],
          "title": {"en": "OKTO Art House — 11 apartment layouts", "ru": "OKTO Art House — 11 планировок"},
          "desc": {"en": "An interactive 3D widget on the developer’s website: 48 apartments in two blocks, 11 layout types.",
                   "ru": "Интерактивный 3D-виджет на сайте застройщика: 48 квартир в двух блоках, 11 типов планировок."}},
         {"poster": "video/XvK-BvnKjiM", "tag": "case", "video": "XvK-BvnKjiM",
          "live": XR + "/scenes/artboutique/interactive_catalog/index.html",
          "title": {"en": "Art Boutique, Bali — apartment selector", "ru": "Art Boutique, Бали — выборщик апартаментов"},
          "desc": {"en": "Apartment presentation with a floor selector for a project in Bali.",
                   "ru": "Презентация апартаментов с выбором этажа для проекта на Бали."}},
     ]},
    {"title": {"en": "Virtual walks", "ru": "Виртуальные прогулки"},
     "sub": {"en": "Real-time scenes where the buyer walks through the territory, the building or the interior on their own.",
             "ru": "Сцены в реальном времени, где покупатель сам проходит по территории, зданию или интерьеру."},
     "cases": [
         {"poster": "video/vbfhEeqHtXk", "tag": "case", "video": "vbfhEeqHtXk", "live": XR + "/apart/alphecca/03/index.html",
          "title": {"en": "Alphecca Batumi — building model with a block selector", "ru": "Alphecca Batumi — модель здания с выбором блока"},
          "desc": {"en": "A 3D model of the tower with a selector of blocks.",
                   "ru": "3D-модель башни с выбором блоков."}},
         {"poster": "video/jXBJfqteqWw", "tag": "case", "video": "jXBJfqteqWw", "live": XR + "/museumcode/patagonia01/index.html",
          "title": {"en": "Museum Code — virtual exhibition", "ru": "«Код музея» — виртуальная выставка"},
          "desc": {"en": "A virtual hall for an exhibition of visual art.", "ru": "Виртуальный зал для выставки визуального искусства."}},
         {"poster": "video/UzruWbagsUo", "tag": "demo", "video": "UzruWbagsUo", "live": XR + "/yard/demo/index.html",
          "title": {"en": "A walk through a city courtyard", "ru": "Прогулка по городскому двору"},
          "desc": {"en": "A courtyard of a residential complex that can be explored on foot.",
                   "ru": "Двор жилого комплекса, по которому можно пройтись."}},
         {"poster": "video/ZhbcZwYEXa8", "tag": "demo", "video": "ZhbcZwYEXa8", "live": XR + "/town/demo/index.html",
          "title": {"en": "A walk through a city district", "ru": "Прогулка по городскому кварталу"},
          "desc": {"en": "A whole city district in real time.",
                   "ru": "Целый квартал в реальном времени."}},
         {"poster": "video/KpIFWx_GQXo", "tag": "case", "video": "KpIFWx_GQXo", "live": XR + "/villa/skhai/index.html",
          "title": {"en": "A villa with a finished interior", "ru": "Вилла с готовым интерьером"},
          "desc": {"en": "A presentation of a villa from the outside and inside.", "ru": "Презентация виллы снаружи и внутри."}},
         {"poster": "video/ua0N4ZhShAU", "tag": "case", "video": "ua0N4ZhShAU",
          "live": XR + "/scenes/hide/house_full/03/index.html#start",
          "title": {"en": "Cottage settlement in Batumi", "ru": "Коттеджный посёлок в Батуми"},
          "desc": {"en": "An interactive presentation of a cottage settlement.", "ru": "Интерактивная презентация коттеджного посёлка."}},
     ]},
]

PAGES = ["/", "/interactive_3d/", "/visual_production/", "/personal_work/"]
NAV = [("/", "nav_home"), ("/interactive_3d/", "nav_i3d"), ("/visual_production/", "nav_vp"), ("/personal_work/", "nav_pw")]

e = html.escape


def images_word(n, lang):
    if lang == "ru":
        return f"{n} " + ("изображение" if n == 1 else "изображения" if n < 5 else "изображений")
    return f"{n} image" + ("" if n == 1 else "s")


def img(sec, n):
    b = f"{n:02d}"
    w, h = next((m[1], m[2]) for m in META[sec] if m[0] == b)
    return f"/assets/img/{sec}/{b}.webp", f"/assets/img/{sec}/{b}-sm.webp", w, h


def counters():
    out = ""
    if YANDEX_METRIKA_ID:
        out += ("<script>(function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};m[i].l=1*new Date();"
                "k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)})"
                "(window,document,'script','https://mc.yandex.ru/metrika/tag.js','ym');"
                f"ym({YANDEX_METRIKA_ID},'init',{{clickmap:true,trackLinks:true,accurateTrackBounce:true,webvisor:true}});</script>\n")
    if GOOGLE_ANALYTICS_ID:
        out += (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GOOGLE_ANALYTICS_ID}"></script>\n'
                "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
                f"gtag('js',new Date());gtag('config','{GOOGLE_ANALYTICS_ID}');</script>\n")
    return out


def page(lang, path, title, desc, body, og_image="/assets/img/common/portrait.webp", translated=True, noindex=False, nav_path=None):
    """path is the language-neutral path ("/", "/interactive_3d/"); the language prefix is added here.
    noindex hides a page from search engines (test pages); nav_path picks the highlighted menu item."""
    pre = PREFIX[lang]
    url = SITE + pre + path
    other = "ru" if lang == "en" else "en"
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{pre}{h}"{cur if h == (nav_path or path) else ""}>{T[k][lang]}</a>' for h, k in NAV)
    nav += f'<a href="#contacts">{T["nav_contacts"][lang]}</a>'
    nav += f'<a class="lang" href="{PREFIX[other]}{path if translated else "/"}" hreflang="{other}" lang="{other}">{other.upper()}</a>'
    alternates = ""
    if noindex:
        alternates = '<meta name="robots" content="noindex">\n'
    elif translated:
        alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PREFIX[l]}{path}">\n' for l in LANGS)
        alternates += f'<link rel="alternate" hreflang="x-default" href="{SITE}{path}">\n'
    ld = json.dumps({"@context": "https://schema.org", "@type": "Person", "name": PERSON["name"][lang],
                     "jobTitle": PERSON["role"][lang], "email": "mailto:" + PERSON["email"], "url": SITE + pre + "/",
                     "address": {"@type": "PostalAddress", "addressCountry": "AM"},
                     "sameAs": [PERSON["linkedin"], PERSON["instagram"], PERSON["telegram"]]}, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{alternates}<meta property="og:type" content="website">
<meta property="og:locale" content="{"ru_RU" if lang == "ru" else "en_US"}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d0f10">
<link rel="icon" href="/assets/img/common/logo.webp" type="image/webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{ld}</script>
{counters()}</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{pre}/"><img src="/assets/img/common/logo.webp" alt="" width="26" height="26">{PERSON["name"][lang]}</a>
  <button class="burger" aria-label="{T["menu"][lang]}" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav class="nav">{nav}</nav>
</div></header>
<main>
{body}
</main>
{footer(lang)}
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def cv_button(lang):
    return f'<a class="btn" href="{PERSON["cv"][lang]}" target="_blank" rel="noopener">{T["cv"][lang]}</a>'


def footer(lang):
    p = PERSON
    tel = p["phone"].replace(" ", "")
    return f"""<footer class="foot" id="contacts"><div class="wrap">
  <div>
    <p class="eyebrow">{T["nav_contacts"][lang]}</p>
    <h2>{T["foot_h"][lang]}</h2>
    <div class="btns"><a class="btn primary" href="mailto:{p['email']}">{T["write_email"][lang]}</a>{cv_button(lang)}</div>
  </div>
  <ul class="contacts">
    <li><small>{T["phone"][lang]}</small><a href="tel:{tel}">{p['phone']}</a></li>
    <li><small>E-mail</small><a href="mailto:{p['email']}">{p['email']}</a></li>
    <li><small>Telegram</small><a href="{p['telegram']}" target="_blank" rel="noopener">@Karneev88</a></li>
    <li><small>Instagram</small><a href="{p['instagram']}" target="_blank" rel="noopener">@karneev_photo</a></li>
    <li><small>LinkedIn</small><a href="{p['linkedin']}" target="_blank" rel="noopener">Viktor Karneev</a></li>
  </ul>
  <p class="copy">© {p['name'][lang]}</p>
</div></footer>"""


def video(vid, title, lang):
    """Click-to-play YouTube tile: the player loads only after the click."""
    src = f"https://www.youtube-nocookie.com/embed/{vid}?autoplay=1&rel=0&hl={lang}"
    return (f'<div class="item"><div class="media"><button class="play" data-src="{e(src)}" aria-label="{e(title[lang])}" '
            f'style="background-image:url(/assets/img/video/{vid}.webp)"><span class="pbtn">{T["play"][lang]}</span></button></div>'
            f'<h3>{e(title[lang])}</h3></div>')


# Shows a random set of tiles on every page load (CSS hides all but the first three)
SHUFFLE = ('<script>(function(g){var a=[].slice.call(g.children),i,j,t;for(i=a.length-1;i>0;i--){j=Math.floor(Math.random()*(i+1));'
           't=a[i];a[i]=a[j];a[j]=t}a.forEach(function(x){g.appendChild(x)})})(document.currentScript.previousElementSibling)</script>')


def home(lang):
    p, pre = PERSON, PREFIX[lang]
    tools = "".join(f'<div class="tool"><b>{i:02d}</b><h3>{e(t[lang])}</h3><p>{e(d[lang])}</p></div>' for i, (t, d) in enumerate(TOOLS, 1))
    picks = "".join(video(vid, title, lang) for vid, title in VIDEOS)
    body = f"""<div class="wrap">
<section class="hero">
  <div>
    <h1>{p['name'][lang]}</h1>
    <p class="role">{e(p['role'][lang])}</p>
    <p class="lead">{T["lead"][lang]}</p>
    <div class="btns"><a class="btn primary" href="{pre}/interactive_3d/">{T["see_work"][lang]}</a>{cv_button(lang)}</div>
  </div>
  <div class="hero-photo"><img src="/assets/img/common/portrait.webp" alt="{T["portrait_alt"][lang]}" width="1644" height="743" fetchpriority="high"></div>
</section>

<section>
  <p class="eyebrow">{T["portfolio"][lang]}</p>
  <h2>{T["selected"][lang]}</h2>
  <div class="picks">{picks}</div>{SHUFFLE}
  <div class="btns more"><a class="btn" href="{pre}/interactive_3d/">{T["all_i3d"][lang]}</a><a class="btn" href="{pre}/visual_production/">{T["nav_vp"][lang]}</a><a class="btn" href="{pre}/personal_work/">{T["nav_pw"][lang]}</a></div>
</section>

<section>
  <p class="eyebrow">{e(T["tools_eyebrow"][lang])}</p>
  <h2>{T["tools_h"][lang]}</h2>
  <p class="sub">{T["tools_sub"][lang]}</p>
  <div class="tools">{tools}</div>
</section>
</div>"""
    return page(lang, "/", T["home_title"][lang], T["home_desc"][lang], body)


def interactive(lang):
    f = FEATURED
    vids = "".join(video(vid, title, lang) for vid, title in VIDEOS)
    body = f"""<div class="wrap">
<header class="page-head">
  <p class="eyebrow">{T["portfolio"][lang]}</p>
  <h1>{T["nav_i3d"][lang]}</h1>
  <p>{T["i3d_intro"][lang]}</p>
</header>
<section class="featured">
  <div class="media"><iframe src="{e(f["src"])}" title="{e(f["title"][lang])}" loading="lazy" allow="fullscreen; xr-spatial-tracking; accelerometer; gyroscope" allowfullscreen></iframe></div>
  <h3>{e(f["title"][lang])}</h3><p class="sub" style="margin:0">{e(f["desc"][lang])}</p>
</section>
<section>
  <h2>{T["projects"][lang]}</h2>
  <div class="grid2">{vids}</div>
</section>
</div>"""
    return page(lang, "/interactive_3d/", T["i3d_title"][lang], T["i3d_desc"][lang], body, "/assets/img/video/KpIFWx_GQXo.webp")


FS_ICON = ('<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>')


def stage_bar(lang, hidden):
    """Row under a live scene: the layout switcher (filled by site.js) and the full-screen button."""
    return (f'<div class="stage-bar"{" hidden" if hidden else ""}><span class="units"></span>'
            f'<button class="fs-btn" type="button" data-enter="{V2["fs_on"][lang]}" data-exit="{V2["fs_off"][lang]}">'
            f'{FS_ICON}<span>{V2["fs_on"][lang]}</span></button></div>')


def case_card(c, lang):
    """Project card. The poster plays the video in place (or loads the live scene when there is no video);
    a project with both gets one button that swaps the video for the live scene in the same frame."""
    title = e(c["title"][lang])
    data = f' data-title="{title}"'
    if c.get("video"):
        data += f' data-video="https://www.youtube-nocookie.com/embed/{c["video"]}?autoplay=1&amp;rel=0&amp;hl={lang}"'
    if c.get("live"):
        data += f' data-live="{e(c["live"])}"'
    if c.get("variants"):
        data += ' data-variants="' + ",".join(c["variants"]) + '"'
    has_video = bool(c.get("video"))
    swap = ""
    if has_video and c.get("live"):
        swap = (f'<div class="case-actions"><button class="btn sm primary swap" type="button" data-live="{V2["open"][lang]}" '
                f'data-video="{V2["watch"][lang]}">{V2["open"][lang]}</button></div>')
    return (f'<article class="case"><div class="stage"{data}><div class="media"><button class="play" type="button" aria-label="{title}" '
            f'style="background-image:url(/assets/img/{c["poster"]}.webp)"><span class="pbtn{"" if has_video else " dot"}">'
            f'{V2["watch" if has_video else "open"][lang]}</span></button></div>{stage_bar(lang, True)}</div>'
            f'<div class="case-body"><p class="tag">{V2[c["tag"]][lang]}</p><h3>{title}</h3><p>{e(c["desc"][lang])}</p>{swap}</div></article>')


def interactive_v2(lang):
    """Test version of the Interactive 3D page: projects grouped by product type."""
    sections = ""
    for sec in V2_SECTIONS:
        f = sec.get("featured")
        featured = ""
        if f:  # a scene that works right on the page, without any extra click
            title = e(f["title"][lang])
            crop = " crop" if f.get("crop") else ""
            if f.get("heavy"):  # poster first; site.js loads the scene at once on wide screens
                stage = (f'<div class="stage" data-title="{title}" data-live="{e(f["src"])}" data-auto="desktop"><div class="media{crop}">'
                         f'<button class="play" type="button" aria-label="{title}" style="background-image:url(/assets/img/{f["heavy"]}.webp)">'
                         f'<span class="pbtn dot">{V2["open"][lang]}</span></button></div>{stage_bar(lang, True)}</div>')
            else:
                stage = (f'<div class="stage is-live" data-title="{title}"><div class="media{crop}"><iframe src="{e(f["src"])}" title="{title}" '
                         f'loading="lazy" allow="fullscreen; xr-spatial-tracking; accelerometer; gyroscope" allowfullscreen></iframe></div>'
                         f'{stage_bar(lang, False)}</div>')
            featured = f'<div class="embed">{stage}<h3>{title}</h3><p>{e(f["desc"][lang])}</p></div>'
        cards = "".join(case_card(c, lang) for c in sec["cases"])
        grid = f'<div class="cases">{cards}</div>' if cards else ""
        sections += (f'<section class="kind"><h2>{sec["title"][lang]}</h2>'
                     f'<p class="sub">{sec["sub"][lang]}</p>{featured}{grid}</section>')
    body = f"""<div class="wrap">
<header class="page-head">
  <p class="eyebrow">{T["portfolio"][lang]}</p>
  <h1>{T["nav_i3d"][lang]}</h1>
  <p>{V2["intro"][lang]}</p>
</header>
{sections}
</div>"""
    return page(lang, "/interactive_3d_v2/", V2["title"][lang], T["i3d_desc"][lang], body,
                "/assets/img/scenes/union-tower.webp", noindex=True, nav_path="/interactive_3d/")


def visual(lang):
    cards = ""
    for title, desc, nums in PROJECTS:
        imgs = [img("vp", n) for n in nums]
        cover = imgs[0]
        cards += (f'<button class="project" data-title="{e(title[lang])}" data-images="{",".join(i[0] for i in imgs)}">'
                  f'<div class="thumb"><img src="{cover[1]}" alt="{e(title[lang])}" loading="lazy" width="800" height="{round(800*cover[3]/cover[2])}"></div>'
                  f'<h3>{e(title[lang])}</h3><span>{e(desc[lang])} · {images_word(len(nums), lang)}</span></button>')
    body = f"""<div class="wrap">
<header class="page-head">
  <p class="eyebrow">{T["portfolio"][lang]}</p>
  <h1>{T["nav_vp"][lang]}</h1>
  <p>{T["vp_intro"][lang]}</p>
</header>
<section><div class="projects">{cards}</div></section>
</div>"""
    return page(lang, "/visual_production/", T["vp_title"][lang], T["vp_desc"][lang], body, img("vp", 8)[0])


def personal(lang):
    items = ""
    for b, w, h in META["pw"]:
        items += (f'<a href="/assets/img/pw/{b}.webp"><img src="/assets/img/pw/{b}-sm.webp" alt="{T["pw_alt"][lang]}" '
                  f'loading="lazy" width="800" height="{round(800*h/w)}"></a>')
    body = f"""<div class="wrap">
<header class="page-head">
  <p class="eyebrow">{T["portfolio"][lang]}</p>
  <h1>{T["nav_pw"][lang]}</h1>
  <p>{T["pw_intro"][lang]}</p>
</header>
<section><div class="masonry">{items}</div></section>
</div>"""
    return page(lang, "/personal_work/", T["pw_title"][lang], T["pw_desc"][lang], body, img("pw", 24)[0])


def notfound():
    body = """<div class="wrap"><header class="page-head"><h1>Page not found</h1>
<p>This page doesn’t exist or has moved.<br><span lang="ru">Такой страницы нет или она переехала.</span></p></header>
<div class="btns"><a class="btn primary" href="/">Go to the home page</a><a class="btn" href="/ru/" lang="ru">На главную</a></div></div>"""
    return page("en", "/404.html", "Page not found — Viktor Karneev", "Page not found.", body, translated=False)


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)
    print("wrote", rel)


BUILDERS = {"/": home, "/interactive_3d/": interactive, "/visual_production/": visual, "/personal_work/": personal}
for lang in LANGS:
    for path, build in BUILDERS.items():
        write((PREFIX[lang] + path).lstrip("/") + "index.html", build(lang))
    write((PREFIX[lang] + "/interactive_3d_v2/").lstrip("/") + "index.html", interactive_v2(lang))  # test page, not in menu or sitemap
write("404.html", notfound())

sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for lang in LANGS:
    for path in PAGES:
        links = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{PREFIX[l]}{path}"/>' for l in LANGS)
        sitemap += f"  <url><loc>{SITE}{PREFIX[lang]}{path}</loc>{links}</url>\n"
write("sitemap.xml", sitemap + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
