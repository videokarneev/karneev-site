#!/usr/bin/env python3
"""Generates the static HTML pages of karneev.org.

All content lives in the data blocks below. Edit them and run:
    python3 tools/build.py
The output (index.html, interactive_3d/, visual_production/, personal_work/, 404.html,
sitemap.xml) is written to the repository root and is what gets published.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://karneev.org"
META = json.load(open(os.path.join(ROOT, "tools", "meta.json")))  # image sizes

PERSON = {
    "name": "Viktor Karneev",
    "role": "Interactive 3D & Visual Production Specialist",
    "city": "Batumi, Georgia",
    "phone": "+995 551 591 992",
    "email": "karneev.contact@gmail.com",
    "telegram": "https://t.me/Karneev88",
    "instagram": "https://www.instagram.com/karneev_photo",
    "linkedin": "https://www.linkedin.com/in/viktor-karneev-610a873a8/",
    "cv": "https://drive.google.com/file/d/1Pn9Y27B2IPXQyWuWgoSfhkU2fvBqAB2V/view?usp=sharing",
}

TOOLS = [
    ("WebGL", "Interactive 3D scenes that run directly in the browser. Optimization of models and scenes for real-time visualization."),
    ("3ds Max / Corona Renderer", "3D modeling and scene preparation. Photorealistic renders for architecture and presentation materials."),
    ("Photoshop", "Compositing, image processing and final refinement of visualizations. Integration of 3D graphics into photography."),
    ("CorelDRAW", "Vector graphics, diagrams, illustrations and design elements for presentations and visual materials."),
    ("AutoCAD / Kompas-3D", "Work with technical drawings and engineering documentation."),
    ("AI tools", "Generative AI for developing visual concepts, accelerating the workflow and refining images."),
]

# Featured live embed on the Interactive 3D page
FEATURED = ("Apartment explorer", "A live WebGL apartment presentation — rotate, zoom and walk through the space.",
            "https://xrplace.io/apartment/index.html")

VIDEOS = [  # (youtube id, title)
    ("ua0N4ZhShAU", "Cottage settlement in Batumi"),
    ("XvK-BvnKjiM", "Apartment presentation with a floor selector for a project in Bali"),
    ("eJZimO2_xic", "The OKTO developer’s website with an interactive 3D widget"),
    ("UzruWbagsUo", "A virtual walk through a city courtyard"),
    ("ZhbcZwYEXa8", "A virtual walk through a city district"),
    ("jXBJfqteqWw", "A virtual exhibition of visual art"),
    ("KpIFWx_GQXo", "A presentation of a villa with a finished interior"),
    ("vbfhEeqHtXk", "A building model presentation with a block selector"),
]

PROJECTS = [  # (title, short description, image numbers from assets/img/vp)
    ("3D photo compositing", "A 3D object integrated into a real photograph with matched light and perspective.", [1, 2]),
    ("Plan to reality", "Turning floor plans and drawings into a readable photorealistic layout.", [3, 4]),
    ("Book set visualizations", "Promotional 3D visuals for an author’s ebooks and workbooks.", [5, 6, 7]),
    ("Expand the scene", "Extending a building render with landscape and surroundings.", [8, 9]),
    ("Portrait relighting for YouTube", "Rebuilding the light of a portrait for a YouTube cover.", [10, 11]),
    ("3D modelling: bottle assets", "Production-ready bottle models with UV and label placement.", [12, 13]),
    ("3D house visualizations", "A series of private house visualizations from different angles.", [14, 15, 16]),
    ("Photorealistic detail addition", "Adding a 3D event setup into an aerial photograph.", [17, 18]),
    ("AI image generation", "Concept imagery produced with generative AI and refined in Photoshop.", [19, 20]),
]

NAV = [("/", "Home"), ("/interactive_3d/", "Interactive 3D"), ("/visual_production/", "Visual Production"),
       ("/personal_work/", "Personal Work"), ("#contacts", "Contacts")]

e = html.escape


def img(sec, n):
    b = f"{n:02d}"
    w, h = next((m[1], m[2]) for m in META[sec] if m[0] == b)
    return f"/assets/img/{sec}/{b}.webp", f"/assets/img/{sec}/{b}-sm.webp", w, h


def page(path, title, desc, body, og_image="/assets/img/common/portrait.webp"):
    url = SITE + path
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h == path else ""}>{t}</a>' for h, t in NAV)
    ld = json.dumps({"@context": "https://schema.org", "@type": "Person", "name": PERSON["name"],
                     "jobTitle": PERSON["role"], "email": "mailto:" + PERSON["email"], "url": SITE + "/",
                     "address": {"@type": "PostalAddress", "addressLocality": "Batumi", "addressCountry": "GE"},
                     "sameAs": [PERSON["linkedin"], PERSON["instagram"], PERSON["telegram"]]})
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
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
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="/"><img src="/assets/img/common/logo.webp" alt="" width="26" height="26">Viktor Karneev</a>
  <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav class="nav">{nav}</nav>
</div></header>
<main>
{body}
</main>
{footer()}
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def footer():
    p = PERSON
    tel = p["phone"].replace(" ", "")
    return f"""<footer class="foot" id="contacts"><div class="wrap">
  <div>
    <p class="eyebrow">Contacts</p>
    <h2>Based in Batumi,<br>working with companies worldwide.</h2>
    <div class="btns"><a class="btn primary" href="mailto:{p['email']}">Write an email</a><a class="btn" href="{p['cv']}" target="_blank" rel="noopener">Download CV (PDF)</a></div>
  </div>
  <ul class="contacts">
    <li><small>Phone</small><a href="tel:{tel}">{p['phone']}</a></li>
    <li><small>E-mail</small><a href="mailto:{p['email']}">{p['email']}</a></li>
    <li><small>Telegram</small><a href="{p['telegram']}" target="_blank" rel="noopener">@Karneev88</a></li>
    <li><small>Instagram</small><a href="{p['instagram']}" target="_blank" rel="noopener">@karneev_photo</a></li>
    <li><small>LinkedIn</small><a href="{p['linkedin']}" target="_blank" rel="noopener">Viktor Karneev</a></li>
  </ul>
  <p class="copy">© {p['name']}</p>
</div></footer>"""


def video(vid, title):
    """Click-to-play YouTube tile: the player loads only after the click."""
    src = f"https://www.youtube-nocookie.com/embed/{vid}?autoplay=1&rel=0"
    return (f'<div class="item"><div class="media"><button class="play" data-src="{e(src)}" aria-label="{e(title)}" '
            f'style="background-image:url(/assets/img/video/{vid}.webp)"><span class="pbtn">Play video</span></button></div>'
            f'<h3>{e(title)}</h3></div>')


# Shows a random set of tiles on every page load (CSS hides all but the first three)
SHUFFLE = ('<script>(function(g){var a=[].slice.call(g.children),i,j,t;for(i=a.length-1;i>0;i--){j=Math.floor(Math.random()*(i+1));'
           't=a[i];a[i]=a[j];a[j]=t}a.forEach(function(x){g.appendChild(x)})})(document.currentScript.previousElementSibling)</script>')


def home():
    p = PERSON
    tools = "".join(f'<div class="tool"><b>{i:02d}</b><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(TOOLS, 1))
    picks = "".join(video(vid, title) for vid, title in VIDEOS)
    body = f"""<div class="wrap">
<section class="hero">
  <div>
    <h1>{p['name']}</h1>
    <p class="role">{p['role']}</p>
    <p class="lead">I design interactive WebGL scenes and create high-quality visual content for products, architecture and marketing — from real-estate presentations people can explore in the browser to photorealistic renders and composites.</p>
    <div class="btns"><a class="btn primary" href="/interactive_3d/">See the work</a><a class="btn" href="{p['cv']}" target="_blank" rel="noopener">Download CV (PDF)</a></div>
  </div>
  <div class="hero-photo"><img src="/assets/img/common/portrait.webp" alt="Portrait of Viktor Karneev" width="1644" height="743" fetchpriority="high"></div>
</section>

<section>
  <p class="eyebrow">Portfolio</p>
  <h2>Selected work</h2>
  <div class="picks">{picks}</div>{SHUFFLE}
  <div class="btns more"><a class="btn" href="/interactive_3d/">All Interactive 3D projects</a><a class="btn" href="/visual_production/">Visual Production</a><a class="btn" href="/personal_work/">Personal Work</a></div>
</section>

<section>
  <p class="eyebrow">Pipeline &amp; tools</p>
  <h2>How I work</h2>
  <p class="sub">My main set of tools for modeling, visualization, compositing and WebGL.</p>
  <div class="tools">{tools}</div>
</section>
</div>"""
    return page("/", f"{p['name']} — Interactive 3D & Visual Production",
                "Viktor Karneev creates interactive WebGL scenes for real estate and architecture, photorealistic 3D visualizations and compositing. Based in Batumi, working worldwide.",
                body)


def interactive():
    t, d, src = FEATURED
    vids = "".join(video(vid, title) for vid, title in VIDEOS)
    body = f"""<div class="wrap">
<header class="page-head">
  <p class="eyebrow">Portfolio</p>
  <h1>Interactive 3D</h1>
  <p>Interactive 3D scenes let people explore architecture and objects directly in the browser. I build WebGL solutions for presenting real estate, architectural projects and visual concepts, where users can freely navigate the space and interact with the environment.</p>
</header>
<section class="featured">
  <div class="media"><iframe src="{e(src)}" title="{e(t)}" loading="lazy" allow="fullscreen; xr-spatial-tracking; accelerometer; gyroscope" allowfullscreen></iframe></div>
  <h3>{e(t)}</h3><p class="sub" style="margin:0">{e(d)}</p>
</section>
<section>
  <h2>Projects</h2>
  <div class="grid2">{vids}</div>
</section>
</div>"""
    return page("/interactive_3d/", "Interactive 3D & WebGL — Viktor Karneev",
                "Interactive WebGL presentations for real estate and architecture: floor and block selectors, virtual walks, villa and apartment presentations.",
                body, "/assets/img/video/KpIFWx_GQXo.webp")


def visual():
    cards = ""
    for title, desc, nums in PROJECTS:
        imgs = [img("vp", n) for n in nums]
        cover = imgs[0]
        cards += (f'<button class="project" data-title="{e(title)}" data-images="{",".join(i[0] for i in imgs)}">'
                  f'<div class="thumb"><img src="{cover[1]}" alt="{e(title)}" loading="lazy" width="800" height="{round(800*cover[3]/cover[2])}"></div>'
                  f'<h3>{e(title)}</h3><span>{e(desc)} · {len(nums)} images</span></button>')
    body = f"""<div class="wrap">
<header class="page-head">
  <p class="eyebrow">Portfolio</p>
  <h1>Visual Production</h1>
  <p>3D visualizations and product modeling, compositing, promotional imagery and presentation graphics. I combine 3ds Max, Photoshop and other tools, adapting the workflow to each task.</p>
</header>
<section><div class="projects">{cards}</div></section>
</div>"""
    return page("/visual_production/", "Visual Production — 3D visualization & compositing — Viktor Karneev",
                "3D visualization, photo compositing, product modeling and presentation graphics by Viktor Karneev.",
                body, img("vp", 8)[0])


def personal():
    items = ""
    for b, w, h in META["pw"]:
        items += (f'<a href="/assets/img/pw/{b}.webp"><img src="/assets/img/pw/{b}-sm.webp" alt="Photograph by Viktor Karneev" '
                  f'loading="lazy" width="800" height="{round(800*h/w)}"></a>')
    body = f"""<div class="wrap">
<header class="page-head">
  <p class="eyebrow">Portfolio</p>
  <h1>Personal Work</h1>
  <p>Photography has always been not only a profession for me, but a true passion. Here are my authorial photographs and visual explorations — most of them made before 2022, before AI tools.</p>
</header>
<section><div class="masonry">{items}</div></section>
</div>"""
    return page("/personal_work/", "Personal Work — Photography — Viktor Karneev",
                "Authorial photography by Viktor Karneev: portraits, staged scenes and landscapes.",
                body, img("pw", 24)[0])


def notfound():
    body = """<div class="wrap"><header class="page-head"><h1>Page not found</h1>
<p>This page doesn’t exist or has moved.</p></header><div class="btns"><a class="btn primary" href="/">Go to the home page</a></div></div>"""
    return page("/404.html", "Page not found — Viktor Karneev", "Page not found.", body)


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)
    print("wrote", rel)


write("index.html", home())
write("interactive_3d/index.html", interactive())
write("visual_production/index.html", visual())
write("personal_work/index.html", personal())
write("404.html", notfound())
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join(f"  <url><loc>{SITE}{p}</loc></url>\n" for p in ["/", "/interactive_3d/", "/visual_production/", "/personal_work/"])
      + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
