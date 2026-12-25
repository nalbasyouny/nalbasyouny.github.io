#!/usr/bin/env python3
"""Builds the static, search-friendly pages from the project data inside index.html.
Run from the repo root after any change to a project:  python3 tools/build_pages.py
Writes work/, ar/, img/og/, sitemap.xml, 404.html and the project list inside index.html."""
import json, re, subprocess, os, html, datetime
from PIL import Image
SITE = "https://nalbasyouny.github.io"
src = open("index.html", encoding="utf8").read()
a = src.index('  var IMG = "img/";'); b = src.index("\n  ];", a) + 5
P = json.loads(subprocess.run(["node", "-e", "let s='';process.stdin.on('data',d=>s+=d).on('end',()=>console.log(JSON.stringify(new Function(s+';return projects')())))"], input=src[a:b], capture_output=True, text=True, check=True).stdout)
today = datetime.date.today().isoformat()
e = lambda x: html.escape(x, quote=True)
plain = lambda x: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).strip()
UI = {
 "en": dict(dir="ltr", home="/", work="/#work", contact="/#contact", name="Nada Albasyouny", nav_work="Work", nav_contact="Contact", other="عربي", otherlang="ar", overview="Overview", deliver="What I delivered", field="Discipline", my="My role", tools="Tools", pdf="Open PDF", live="Visit the live website", inter="Open the interactive version", prev="Previous", next="Next", more="More projects", cta="Have a project in mind?", ctab="Contact me", crumb="Work", K={"UXUI": "UX/UI", "Identity": "Visual identity", "Marketing": "Marketing"}, skip="Skip to content"),
 "ar": dict(dir="rtl", home="/ar/", work="/ar/#work", contact="/?lang=ar#contact", name="ندى البسيوني", nav_work="أعمالي", nav_contact="تواصل", other="English", otherlang="en", overview="نظرة عامة", deliver="ما سلّمته", field="المجال", my="دوري", tools="الأدوات", pdf="فتح PDF", live="زيارة الموقع المباشر", inter="افتح النسخة التفاعلية", prev="السابق", next="التالي", more="مشاريع أخرى", cta="عندك مشروع في بالك؟", ctab="تواصل معي", crumb="أعمالي", K={"UXUI": "تصميم UX/UI", "Identity": "هوية بصرية", "Marketing": "تسويق"}, skip="انتقل إلى المحتوى"),
}


def desc(*parts, n=158):
    t = plain(" ".join(parts))
    if len(t) <= n:
        return t
    cut = t[:n]
    k = max(cut.rfind(". "), cut.rfind("؟ "))
    return cut[:k + 1] if k > 70 else cut[:cut.rfind(" ")].rstrip(" ،,:;") + "…"


_dim = {}


def img(path, alt, cls="", lazy=True):
    if path not in _dim:
        with Image.open(path) as im:
            _dim[path] = im.size
    w, h = _dim[path]
    return f'<img src="/{path}" alt="{e(plain(alt))}" width="{w}" height="{h}"' + (f' class="{cls}"' if cls else "") + (' loading="lazy" decoding="async">' if lazy else ' fetchpriority="high">')


def og(slug, path):
    out = f"img/og/{slug}.jpg"
    os.makedirs("img/og", exist_ok=True)
    if not os.path.exists(out):
        im = Image.open(path).convert("RGB")
        w, h = im.size
        r = 1200 / 630
        if w / h > r:
            nw = int(h * r)
            im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else:
            nh = int(w / r)
            im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
        im.resize((1200, 630), Image.LANCZOS).save(out, quality=82)
    return f"{SITE}/{out}"


def url(lang, slug=None):
    return ("/ar" if lang == "ar" else "") + (f"/work/{slug}/" if slug else "/")


def page(lang, title, d, slug, ogimg, ld, body):
    u = UI[lang]
    o = u["otherlang"]
    return f'''<!doctype html>
<html lang="{lang}" dir="{u["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(d)}">
<meta name="author" content="{e(u["name"])}">
<meta name="theme-color" content="#faf7ff">
<link rel="canonical" href="{SITE}{url(lang, slug)}">
<link rel="alternate" hreflang="en" href="{SITE}{url("en", slug)}">
<link rel="alternate" hreflang="ar" href="{SITE}{url("ar", slug)}">
<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", slug)}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="{"article" if slug else "website"}">
<meta property="og:site_name" content="{e(u["name"])}">
<meta property="og:locale" content="{"ar_AR" if lang == "ar" else "en_US"}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(d)}">
<meta property="og:url" content="{SITE}{url(lang, slug)}">
<meta property="og:image" content="{ogimg}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,600&family=Manrope:wght@400;500;600&family=Cairo:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/work/pages.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<" + chr(92) + "/")}</script>
<script data-goatcounter="https://nalbasyouny.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>
</head>
<body>
<a class="skip" href="#main">{u["skip"]}</a>
<header class="top"><a class="me" href="{u["home"]}"><img src="/favicon-32.png" alt="" width="28" height="28">{u["name"]}</a><nav><a href="{u["work"]}">{u["nav_work"]}</a><a href="{u["contact"]}">{u["nav_contact"]}</a><a href="{url(o, slug)}" lang="{o}" hreflang="{o}">{u["other"]}</a></nav></header>
<main id="main">
{body}
</main>
<footer class="foot"><h2>{u["cta"]}</h2><p><a class="btn" href="{u["contact"]}">{u["ctab"]}</a></p><p class="links"><a href="https://www.linkedin.com/in/nada-albasyouny-58349425a/">LinkedIn</a><a href="https://www.behance.net/nadaalbasyouny">Behance</a><a href="https://dribbble.com/nalbasyouny">Dribbble</a><a href="https://www.instagram.com/nenamadethis/">Instagram</a><a href="https://mostaql.com/u/nalbasyouny">Mostaql</a></p></footer>
</body>
</html>
'''


def loc(p, lang):
    q = dict(p)
    if lang == "ar":
        q.update({k: v for k, v in p["ar"].items() if k != "sections"})
        tr = p["ar"].get("sections", [])
        q["sections"] = [dict(s, **(tr[i] if i < len(tr) else {})) for i, s in enumerate(p.get("sections", []))]
    return q


def kinds(p, u):
    return ", ".join(u["K"][k] for k in [p["k"]] + (p.get("k2") or "").split())


def write(path, s):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf8").write(s)


PERSON = {"@type": "Person", "@id": SITE + "/#nada", "name": "Nada Albasyouny", "alternateName": "ندى البسيوني", "url": SITE + "/"}


def card(p0, lang):
    p = loc(p0, lang)
    return f'<li><a href="{url(lang, p0["slug"])}">{img(p0["cover"], p["t"] + ", " + p["m"])}<strong>{p["t"]}</strong><span>{p["m"]}</span></a></li>'


def gallery(items, alt):
    if not items:
        return ""
    return '<div class="gal">' + "".join(f'<figure{" class=wide" if g["wide"] else ""}>{img(g["src"], f"{alt} ({i + 1})")}</figure>' for i, g in enumerate(items)) + "</div>"


for lang in ("en", "ar"):
    u = UI[lang]
    sep = "، " if lang == "ar" else ", "
    for i, p0 in enumerate(P):
        p = loc(p0, lang)
        slug = p0["slug"]
        before, after = P[i - 1], P[(i + 1) % len(P)]
        ogi = og(slug, p0.get("hero") or p0["cover"])
        d = desc(p["short"], p["hover"])
        title = plain(f'{p["t"]}: {p["m"]} | {u["name"]}')
        here = SITE + url(lang, slug)
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "CreativeWork", "name": plain(p["t"]), "headline": plain(f'{p["t"]}: {p["m"]}'), "description": d, "url": here, "image": ogi, "inLanguage": lang, "genre": kinds(p0, u), "keywords": plain(", ".join([p["m"]] + p["tools"])), "creator": PERSON},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": u["name"], "item": SITE + u["home"]}, {"@type": "ListItem", "position": 2, "name": plain(p["t"]), "item": here}]}]}
        secs = "".join(f'<section class="part"><h2>{s["t"]}</h2><p>{s["d"]}</p>' + (f'<p><a class="btn ghost" href="/{s["pdf"]}">{u["pdf"]}</a></p>' if s.get("pdf") else "") + gallery(s.get("gallery"), p["t"] + sep + s["t"]) + "</section>" for s in p.get("sections", []))
        pdfs = "".join(f'<a class="btn ghost" href="/{f["f"]}">{u["pdf"]}</a>' for f in p.get("pdfs") or [])
        live = f'<a class="btn ghost" href="{p0["live"]}">{u["live"]}</a>' if p0.get("live") else ""
        body = f'''<nav class="crumb"><a href="{u["work"]}">{u["crumb"]}</a> / <span>{p["t"]}</span></nav>
<article>
<h1>{p["t"]}</h1>
<p class="sub">{p["m"]}</p>
<p class="lead">{p["short"]}</p>
{img(p0.get("hero") or p0["cover"], p["t"] + sep + p["m"], "hero", False)}
<div class="cols"><div><h2>{u["overview"]}</h2><p>{p["overview"]}</p><h2>{u["deliver"]}</h2><ul>{"".join(f"<li>{x}</li>" for x in p["deliver"])}</ul></div>
<dl><dt>{u["field"]}</dt><dd>{kinds(p0, u)}</dd><dt>{u["my"]}</dt><dd>{p["role"]}</dd><dt>{p.get("toolsLabel") or u["tools"]}</dt><dd>{sep.join(p["tools"])}</dd></dl></div>
<p class="acts"><a class="btn" href="/?lang={lang}#p-{slug}">{u["inter"]}</a>{live}{pdfs}</p>
{secs}{gallery(p.get("gallery"), p["t"])}
</article>
<nav class="pn" aria-label="{u["more"]}"><a href="{url(lang, before["slug"])}"><small>{u["prev"]}</small>{loc(before, lang)["t"]}</a><a href="{url(lang, after["slug"])}"><small>{u["next"]}</small>{loc(after, lang)["t"]}</a></nav>'''
        write(url(lang, slug)[1:] + "index.html", page(lang, title, d, slug, ogi, ld, body))

# Arabic home
u = UI["ar"]
body = f'''<section class="intro"><h1>ندى البسيوني</h1><p class="sub">مصممة UX/UI وأخصائية تسويق رقمي من فلسطين</p>
<p class="lead">أصمّم تطبيقات ومواقع وهويات بصرية، وأخطّط حملات إعلانات ميتا ومحتوى السوشال ميديا وأنفّذها. هنا أعمالي بين التصميم والتسويق، ولكل مشروع صفحته بالتفاصيل والصور.</p>
<p class="acts"><a class="btn" href="/?lang=ar">{u["inter"]}</a><a class="btn ghost" href="/img/Nada-Albasyouny-CV.pdf">السيرة الذاتية (PDF)</a></p></section>
<section class="cols3"><div><h2>تصميم UX/UI</h2><p>هياكل أولية ونماذج تفاعلية، وتصميم تطبيقات الموبايل والمواقع وصفحات الهبوط، وأنظمة التصميم.</p></div><div><h2>الهوية البصرية</h2><p>شعارات وهويات كاملة، ودليل استخدام، وتصاميم سوشال ميديا وتغليف.</p></div><div><h2>التسويق الرقمي</h2><p>استراتيجية وخطط محتوى، وحملات إعلانات ميتا، وSEO داخل الصفحة.</p></div></section>
<section id="work"><h2>أعمالي</h2><ul class="grid">{"".join(card(p, "ar") for p in P)}</ul></section>'''
d = "بورتفوليو ندى البسيوني، مصممة UX/UI ومسوّقة رقمية من فلسطين. تطبيقات ومواقع وهويات بصرية وخطط محتوى وحملات إعلانات ميتا."
write("ar/index.html", page("ar", "ندى البسيوني | مصممة UX/UI ومسوّقة رقمية", d, None, SITE + "/og-image.jpg", {"@context": "https://schema.org", "@type": "ProfilePage", "inLanguage": "ar", "url": SITE + "/ar/", "name": "ندى البسيوني", "mainEntity": dict(PERSON, jobTitle="مصممة UX/UI وأخصائية تسويق رقمي")}, body))

# plain project list inside the main page, for crawlers and visitors without JavaScript
ns = "<!-- seo:list --><noscript><ul>" + "".join(f'<li><a href="/work/{p["slug"]}/">{p["t"]}: {p["m"]}</a></li>' for p in P) + '<li><a href="/ar/" lang="ar">النسخة العربية</a></li></ul></noscript><!-- /seo:list -->'
src, n = re.subn(r"<!-- seo:list -->.*?<!-- /seo:list -->", lambda m: ns, src, flags=re.S)
assert n == 1, "seo:list markers missing in index.html"
write("index.html", src)


def entry(lang, slug):
    alt = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{url(l, slug)}"/>' for h, l in (("en", "en"), ("ar", "ar"), ("x-default", "en")))
    return f"  <url><loc>{SITE}{url(lang, slug)}</loc><lastmod>{today}</lastmod>{alt}</url>"


write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(entry(l, s) for s in [None] + [p["slug"] for p in P] for l in ("en", "ar")) + "\n</urlset>\n")
write("404.html", '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page not found | Nada Albasyouny</title><link rel="stylesheet" href="/work/pages.css"></head><body><main id="main" class="nf"><h1>This page isn’t here</h1><p class="lead">The link may be old. All the work is still on the site.</p><p class="acts"><a class="btn" href="/">Go to the site</a><a class="btn ghost" href="/ar/" lang="ar">النسخة العربية</a></p></main></body></html>\n')
print(len(P), "projects,", 2 * len(P) + 1, "pages")
