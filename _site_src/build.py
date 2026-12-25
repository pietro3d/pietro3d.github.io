"""Generate the public pages without a server-side runtime."""
from html import escape
import json
from pathlib import Path
from string import Template

SOURCE = Path(__file__).resolve().parent
SITE = SOURCE.parent
ROOT = "https://" + (SITE / "CNAME").read_text().strip()
COPY = json.loads((SOURCE / "text.json").read_text(encoding="utf-8"))
TEMPLATE = Template((SOURCE / "index.tpl").read_text(encoding="utf-8"))
PATHS = {lang: ("/" if lang == "it" else f"/{lang}/") for lang in COPY}
ALIASES = {**PATHS, "x-default": "/"}
TABLES = ["01", "02", "03", "04", "05", "06", "08", "09"]
DRAWINGS = {
    "globe": '<circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/>',
    "burger": '<path d="M3 6h18M3 12h18M3 18h18"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "downloadIcon": '<path d="M12 3v12m-5-5 5 5 5-5M4 16v4h16v-4"/>',
    "left": '<path d="m15 6-6 6 6 6"/>',
    "right": '<path d="m9 6 6 6-6 6"/>',
    "up": '<path d="M12 20V4m-7 7 7-7 7 7"/>',
    "expand": '<path d="M9 4H4v5m11-5h5v5M4 15v5h5m11-5v5h-5"/>',
    "x": '<path d="m5 5 14 14m0-14L5 19"/>',
}
ICONS = {key: f'<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true">{value}</svg>' for key, value in DRAWINGS.items()}
FEATURES = [
    '<circle cx="18" cy="15" r="7"/><path d="M4 40v-3a14 12 0 0 1 28 0v3H4ZM30 9a7 7 0 0 1 0 13m6 5a12 11 0 0 1 8 10v3h-7"/>',
    '<g transform="rotate(-16 21 24)"><rect x="6" y="7" width="23" height="32" rx="3"/><path d="m13 12 2 3-2 3-2-3z"/></g><g transform="rotate(13 30 25)"><rect x="18" y="9" width="23" height="33" rx="3" fill="var(--bar)"/><path d="m29.5 18 5 7-5 7-5-7z" fill="currentColor"/></g>',
    '<path d="M19 4h10M24 4v5m12 5 4-4M7 10l4 4"/><circle cx="24" cy="27" r="17"/><path d="M24 15v3m9 9h3M24 36v3M12 27h3m9 0 6-6"/><circle cx="24" cy="27" r="1.7"/>',
]


def render(code, data):
    path = PATHS[code]
    native = {k: escape(v) for k, v in data.items() if isinstance(v, str)}
    ios = f"https://apps.apple.com/{data['locale'][-2:].lower()}/app/burraco-3d-master/id6758113075"
    android = f"https://play.google.com/store/apps/details?id=com.digitalzeta.burraco3donline&hl={code}"
    urls = [f"/assets/tables/{i}.webp" for i in TABLES]
    schema = {
        "@context": "https://schema.org",
        "@type": ["VideoGame", "MobileApplication"],
        "name": "Burraco 3D Master",
        "url": ROOT + path,
        "image": ROOT + "/assets/burraco-3d-master.jpg",
        "description": data["description"],
        "applicationCategory": "GameApplication",
        "operatingSystem": ["Android", "iOS", "iPadOS"],
        "inLanguage": list(COPY),
        "downloadUrl": [ios, android],
        "screenshot": [ROOT + u for u in urls],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
    }
    languages, features, choices, questions = [], [], [], []
    for lang, link in PATHS.items():
        current = ' aria-current="page"' if lang == code else ""
        languages.append(f'<a href="{link}" lang="{lang}" hreflang="{lang}"{current}>{escape(COPY[lang]["lang"])}</a>')
    for icon, (name, text) in zip(FEATURES, data["features"], strict=True):
        features.append(f'<div class="feature"><svg width="48" height="48" viewBox="0 0 48 48" aria-hidden="true">{icon}</svg>'
                        f'<div><h2>{escape(name)}</h2><p>{escape(text)}</p></div></div>')
    for i, (url, name) in enumerate(zip(urls, data["tableNames"], strict=True)):
        selected = ' aria-current="true"' if i == 0 else ""
        choices.append(f'<a href="{url}" title="{escape(name)}" aria-label="{escape(name)}"{selected}>'
                       '</a>')
    for question, answer in data["questions"]:
        questions.append(f"<details><summary>{escape(question)}</summary><p>{escape(answer)}</p></details>")
    page = TEMPLATE.substitute(
        **native, **ICONS, code=code, short=code.upper(), path=path, canonical=ROOT+path, root=ROOT,
        ios=ios, android=escape(android), badgeWidth=127 if code == "fr" else 120,
        alternates="\n  ".join(f'<link rel="alternate" hreflang="{k}" href="{ROOT}{v}">' for k, v in ALIASES.items()),
        schema=json.dumps(schema, ensure_ascii=False, indent=2).replace("<", r"\u003c"),
        languages="\n            ".join(languages), featuresHtml="\n        ".join(features),
        line1=escape(data["headline"][0]), line2=escape(data["headline"][1]),
        first=escape(data["tableNames"][0]), firstUrl=urls[0], choices="\n            ".join(choices),
        accordion="\n        ".join(questions),
    )
    folder = SITE / path.strip("/")
    folder.mkdir(exist_ok=True)
    (folder / "index.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    for key, copy in COPY.items():
        render(key, copy)
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for page in [*PATHS.values(), "/privacy-policy.html"]:
        sitemap.append(f"  <url><loc>{ROOT}{page}</loc></url>")
    sitemap.append("</urlset>")
    (SITE / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ROOT}/sitemap.xml\n", encoding="utf-8")
