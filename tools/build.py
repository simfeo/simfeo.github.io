#!/usr/bin/env python3
"""Generate the project pages, sitemap.xml, robots.txt and llms.txt.

Usage: python3 tools/build.py
Standard library only. index.html is written by hand and is not touched.
"""
import html
import json
import re
from pathlib import Path

from projects import PROJECTS

SITE = "https://simfeo.github.io/"
ROOT = Path(__file__).resolve().parent.parent
AUTHOR = {
    "@type": "Person",
    "name": "idimus",
    "url": SITE,
    "sameAs": ["https://github.com/simfeo", "https://play.google.com/store/apps/developer?id=idimus"],
}
GITHUB_ICON = (
    '<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27s1.36.09 2 .27c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>'
)
LICENSE_URLS = {
    "PolyForm": "https://polyformproject.org/licenses/noncommercial/1.0.0/",
    "GPL-3.0": "https://www.gnu.org/licenses/gpl-3.0.html",
    "GPL-2.0": "https://www.gnu.org/licenses/old-licenses/gpl-2.0.html",
    "MIT": "https://opensource.org/license/mit",
}


def plain(text):
    return html.unescape(re.sub(r"<[^>]+>", "", text))


def attr(text):
    return html.escape(plain(text), quote=True)


def page_url(p):
    return f"{SITE}{p['slug']}.html"


def ul(items, cls=""):
    open_tag = f'<ul class="{cls}">' if cls else "<ul>"
    return open_tag + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def img(shot, cls="", lazy=True):
    name, w, h, alt = shot
    return (f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="assets/img/{name}" '
            f'alt="{attr(alt)}" width="{w}" height="{h}"{" loading=" + chr(34) + "lazy" + chr(34) if lazy else ""}>')


def icon(p, cls):
    if "tile" in p:
        text, tile = p["tile"]
        return f'<b class="tile {tile} {cls}" aria-hidden="true">{text}</b>'
    extra = p.get("icon_class", "")
    return f'<img class="{cls} {extra}" src="assets/img/{p["icon"]}" alt="" width="180" height="180">'


def json_ld(p):
    url = page_url(p)
    license_name = dict(p["facts"]).get("License", "")
    license_url = next((u for k, u in LICENSE_URLS.items() if k in license_name), None)
    item = {"@id": url + "#project", "name": p["name"], "description": p["description"], "url": url, "author": AUTHOR}
    if p["kind"] == "code":
        item.update({"@type": "SoftwareSourceCode", "codeRepository": p["repo"], "programmingLanguage": p["language"]})
    else:
        item.update({
            "@type": "WebApplication" if p["kind"] == "web" else "SoftwareApplication",
            "applicationCategory": p["category"],
            "operatingSystem": p["os"],
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "sameAs": p["repo"],
        })
        if p["kind"] == "app":
            item["downloadUrl"] = p["button"][1]
    # The fork is maintained here, but the program itself is Vadim Lopatin's work.
    if p["slug"] == "coolreader":
        item["author"] = {"@type": "Person", "name": "Vadim Lopatin"}
        item["maintainer"] = AUTHOR
    if license_url:
        item["license"] = license_url
    shots = p.get("shots", []) + [p[k] for k in ("wide", "wide2") if k in p]
    if shots:
        key = "image" if p["kind"] == "code" else "screenshot"
        item[key] = [f"{SITE}assets/img/{s[0]}" for s in shots]
    graph = [
        item,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "All projects", "item": SITE},
            {"@type": "ListItem", "position": 2, "name": p["name"], "item": url},
        ]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}}
            for q, a in p["faq"]
        ]},
    ]
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return data.replace("</", "<\\/")


def render(p):
    name = p["name"]
    label, target = p["button"]
    primary = "" if target == p["repo"] else f'<a class="btn" href="{target}">{label}</a>'
    github = f'<a class="btn gh" href="{p["repo"]}">{GITHUB_ICON}GitHub</a>'
    shots = "".join(img(s) for s in p.get("shots", []))
    gallery = f'<div class="gallery g{len(p["shots"])}">{shots}</div>' if shots else ""
    wides = "".join(img(p[k], "wide-shot") for k in ("wide", "wide2") if k in p)
    features = "".join(f"<div><h3>{t}</h3>{ul(items)}</div>" for t, items in p["features"])
    code = ""
    if "code" in p:
        text, caption = p["code"]
        code = f'<figure class="code"><pre tabindex="0"><code>{text}</code></pre><figcaption>{caption}</figcaption></figure>'
    steps = "<ol>" + "".join(f"<li>{s}</li>" for s in p["start"]) + "</ol>"
    note = f"<p>{p['start_note']}</p>" if "start_note" in p else ""
    faq = "".join(f"<div><h3>{q}</h3><p>{a}</p></div>" for q, a in p["faq"])
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["facts"])
    others = "".join(
        f'<li><a href="{o["slug"]}.html">{icon(o, "mini")}<span>{o["name"]}</span></a></li>'
        for o in PROJECTS if o is not p
    )
    share_image = p["shots"][0][0] if "shots" in p else p["wide"][0] if "wide" in p else None
    og_image = f'<meta property="og:image" content="{SITE}assets/img/{share_image}">\n' if share_image else ""
    return f"""<!DOCTYPE html>
<!-- Generated by tools/build.py from tools/projects.py. Do not edit by hand. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{attr(p["title"])}</title>
<meta name="description" content="{attr(p["description"])}">
<link rel="canonical" href="{page_url(p)}">
<meta property="og:title" content="{attr(p["title"])}">
<meta property="og:description" content="{attr(p["description"])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{page_url(p)}">
{og_image}<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/gabarito-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<script type="application/ld+json">
{json_ld(p)}
</script>
</head>
<body class="project">
<a class="skip" href="#main">Skip to content</a>
<header class="field {p["theme"]} intro">
  <div class="wrap">
    <nav aria-label="Breadcrumb"><a class="link" href="./">All projects</a></nav>
    <div class="intro-row">
      <div class="copy">
        <h1>{name}</h1>
        <p class="tagline">{p["tagline"]}</p>
        <p class="actions">{primary}{github}</p>
        <p class="note">Compatibility: {p["compatibility"]}.</p>
      </div>
      {icon(p, "intro-icon")}
    </div>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
    <section class="opening">
      <div class="prose"><h2>What is {name}?</h2>{"".join(f"<p>{x}</p>" for x in p["about"])}</div>
      <dl class="facts">{facts}</dl>
    </section>
    {gallery}{wides}
    <section class="prose"><h2>{p["why_title"]}</h2>{"".join(f"<p>{x}</p>" for x in p["why"])}</section>
    <section><h2>What it does</h2><div class="features">{features}</div></section>
    <section class="choice">
      <div><h2>A good choice if</h2>{ul(p["fit"])}</div>
      <div><h2>Look elsewhere if</h2>{ul(p["misfit"])}</div>
    </section>
    <section class="prose start"><h2>{p["start_title"]}</h2>{steps}{note}{code}</section>
    <section><h2>Questions and answers</h2><div class="faq">{faq}</div></section>
  </div>
</main>
<footer class="foot">
  <div class="wrap">
    <h2>More projects</h2>
    <ul class="more">{others}</ul>
    <p><a href="./">All projects</a> <a href="https://github.com/simfeo">GitHub</a> <a href="https://play.google.com/store/apps/developer?id=idimus">Google Play</a></p>
    <p class="legal">Google Play, Android and Android Auto are trademarks of Google LLC. Other names belong to their owners.</p>
  </div>
</footer>
</body>
</html>
"""


def llms_txt():
    lines = [
        "# idimus", "",
        "> Android apps, desktop apps and C++ tools by idimus (GitHub: simfeo).", "",
        "## Projects", "",
    ]
    lines += [f"- [{p['name']}]({page_url(p)}): {p['description']} Source: {p['repo']}" for p in PROJECTS]
    lines += ["- [Blender on Android](https://blenderandroid.github.io/): Unofficial port of Blender for arm64 "
              "Android devices with Vulkan. Not affiliated with the Blender Foundation.", ""]
    return "\n".join(lines)


def main():
    for p in PROJECTS:
        if len(p["title"]) > 60 or len(p["description"]) > 160:
            print(f"warning: {p['slug']}: title {len(p['title'])}/60, description {len(p['description'])}/160")
        (ROOT / f"{p['slug']}.html").write_text(render(p), encoding="utf-8")
    urls = [SITE] + [page_url(p) for p in PROJECTS]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    (ROOT / "llms.txt").write_text(llms_txt(), encoding="utf-8")
    print(f"built {len(PROJECTS)} pages")


if __name__ == "__main__":
    main()
