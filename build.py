"""Build gon.foundation (before: gravitopennetwork.org, gravit.world) (DE / FR / IT / EN) into dist/.

    python build.py               # preview: PENDING texts highlighted, banner shown
    python build.py --production  # refuses to build while any PENDING text remains
    python build.py --base /preview

Standard library only. Content: src/content/site.py and statuten_de.json
(the statutes text is exported from the Foundation's legal package).
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from content import site as C  # noqa: E402

DIST = ROOT / "dist"


def _v(name):
    """Version tag for an asset, so browsers fetch the new file after each deploy (cache is 7 days)."""
    import hashlib
    return hashlib.sha256((ROOT / "assets" / name).read_bytes()).hexdigest()[:10]
TPL = ROOT / "src" / "templates"



def page_langs(slug: str) -> list[str]:
    return C.PAGES[slug].get("langs", C.LANGS)


def href(root: str, lang: str, slug: str | None) -> str:
    if slug and lang not in page_langs(slug):
        lang = "de"  # e.g. the English "Legal notice" link points to the German Impressum
    return f"{root}/{lang}/" + (f"{slug}/" if slug else "")


def nav(root, lang, current):
    return "\n".join(
        f'        <li><a href="{href(root, lang, s)}"{" aria-current=\"page\"" if s == current else ""}>{C.LABELS[s][lang]}</a></li>'
        for s in C.NAV if lang in page_langs(s))


def lang_switch(root, lang, slug):
    langs = page_langs(slug) if slug else C.ALL_LANGS
    if len(langs) <= 4:
        return " ".join(
            f'<a href="{href(root, l, slug)}" hreflang="{l}" lang="{l}" title="{C.LANG_NAMES[l]}"'
            f'{" aria-current=\"true\"" if l == lang else ""}>{l}</a>' for l in langs)
    items = "".join(
        f'<a href="{href(root, l, slug)}" hreflang="{l}" lang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{C.LANG_NAMES[l]}</a>'
        for l in langs)
    return (f'<details class="lang-menu"><summary aria-label="Language">{lang}</summary>'
            f'<div class="lang-list">{items}</div></details>')


FAMILY = {  # same strip as on gravit.space and gravitverifier.space; this site is the Foundation
    "en": ("Gravit family", "Foundation", "Network", "Verifier", "Code", "Standard", "Path"),
    "de": ("Gravit-Familie", "Foundation", "Netzwerk", "Verifier", "Code", "Standard", "Path"),
    "fr": ("Famille Gravit", "Fondation", "Réseau", "Vérificateur", "Code", "Standard", "Path"),
    "it": ("Famiglia Gravit", "Fondazione", "Rete", "Verificatore", "Codice", "Standard", "Path"),
}


def family(lang, top=False):
    t = FAMILY.get(lang, FAMILY["en"])
    links = [("https://gon.foundation", t[1], True), ("https://gravitopennetwork.org", t[2], False),
             ("https://gravitverifier.space", t[3], False), ("https://gravitpath.world", t[6], False), ("https://github.com/gon-foundation", t[4], False),
             ("https://datatracker.ietf.org/doc/draft-gravit-gevp/", t[5], False)]
    items = "".join(f'<a href="{u}"{" aria-current=\"true\"" if cur else ""}>{n}</a>' for u, n, cur in links)
    if top:  # 3 Dec 2026: the header repeats the family strip, without the "Gravit family" label
        return f'<nav class="family family-top" aria-label="{t[0]}">{items}</nav>'
    return f'<div class="family" aria-label="{t[0]}"><span class="family-label">{t[0]}</span>{items}</div>'


def footer(root, lang, slug=None):
    info = lang in C.INFO_LANGS
    links = " ".join(f'<a href="{href(root, lang, s)}">{C.LABELS[s][lang]}</a>' for s in (C.INFO_FOOTER if info else C.FOOTER_NAV))
    binding = ""
    if info:  # the legal documents exist in German, French and Italian only
        binding = (f'\n    <p class="footer-binding">{C.INFO[lang]["binding"]} <a href="{root}/de/" lang="de">Deutsch</a> · '
                   f'<a href="{root}/fr/" lang="fr">Français</a> · <a href="{root}/it/" lang="it">Italiano</a></p>')
    # same icons, order and markup as the gravit.space footer
    social = (TPL / "socials.html").read_text(encoding="utf-8")
    return f"""  <footer>
    {family(lang)}
    <nav class="footer-links footer-site" aria-label="Main"><ul>
{nav(root, lang, slug)}
    </ul></nav>
    <nav class="footer-links" aria-label="Legal">{links}</nav>{binding}
    <p class="footer-copy">{C.COMMON["copyright"][lang]}</p>
    {social}
    <div class="footer-origin"><span>{C.COMMON["from"][lang]}</span><span class="flag-emoji" role="img" aria-label="Schweiz">🇨🇭</span><span>{C.COMMON["to_world"][lang]}</span></div>
  </footer>"""


def board_html(root, lang):
    cards = []
    for slug, name, roles in C.BOARD:
        img = f"{root}/assets/img/people/{slug}"
        photo = (f'<img src="{img}-240.webp" srcset="{img}-240.webp 1x, {img}-480.webp 2x" width="120" height="120" alt="{name}" loading="lazy" decoding="async" />'
                 if (ROOT / "assets" / "img" / "people" / f"{slug}-240.webp").exists()
                 else f'<div class="initials" aria-hidden="true">{"".join(p[0] for p in name.replace("Dr. ", "").split()[:2])}</div>')  # until a photo is supplied
        cards.append(f"""<div class="person">
  {photo}
  <div class="name">{name}</div><div class="role">{roles[lang]}</div></div>""")
    return '<div class="people">' + "\n".join(cards) + "</div>"


def statutes_html(lang):
    data = json.loads((ROOT / "src" / "content" / "statuten_de.json").read_text(encoding="utf-8"))
    out = []
    if C.COMMON["german_prevails"][lang]:
        out.append(f'<p class="note">{C.COMMON["german_prevails"][lang]}</p>')
    intro = {
        "de": "Neufassung, angenommen von der Vereinsversammlung am 7. Oktober 2026. Sie ersetzt die an der Gründungsversammlung vom 12. Februar 2023 angenommenen Statuten.",
        "fr": "Nouvelle version adoptée par l'assemblée générale le 7 octobre 2026. Elle remplace les statuts adoptés lors de l'assemblée constitutive du 12 février 2023.",
        "it": "Nuova versione adottata dall'assemblea dei soci il 7 ottobre 2026. Sostituisce lo statuto adottato nell'assemblea costitutiva del 12 febbraio 2023.",
        "en": "Revised version adopted by the General Assembly on 7 October 2026. It replaces the statutes adopted at the founding assembly of 12 February 2023.",
    }
    out.append(f"<p>{intro[lang]}</p>")
    out.append('<div class="statute" lang="de">')
    for i, (title, body) in enumerate(data["articles"], 1):
        out.append(f"<h3>Artikel {i} – {html.escape(title)}</h3>")
        for b in body:
            if isinstance(b, list):
                out.append("<ol>" + "".join(f"<li>{html.escape(x)}</li>" for x in b) + "</ol>")
            else:
                out.append(f"<p>{html.escape(b)}</p>")
    out.append("</div>")
    return "\n".join(out)


def news_html(lang, limit=None):
    items = C.NEWS[:limit] if limit else C.NEWS
    return '<ul class="entries">' + "".join(
        f'<li><div class="date">{e[0]}</div><div class="title">{e[1][lang]}</div><div>{e[2][lang]}</div>'
        + (f'<div class="links">{e[3]}</div>' if len(e) > 3 else "") + "</li>"
        for e in items) + "</ul>"


def shell(root, lang, slug, title, description, main, draft):
    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{l}" href="{C.SITE_URL}{href("", l, slug)}" />'
        for l in (page_langs(slug) if slug else C.ALL_LANGS))
    banner = ('<div style="background:#3a2a00;color:#ffd27a;text-align:center;font-size:12px;padding:6px;letter-spacing:.05em">'
              'PREVIEW — highlighted texts await confirmation</div>') if draft else ""
    pending_css = "<style>.pending{background:#5a4100;color:#ffe6a6;padding:2px 6px;border-radius:4px}</style>" if draft else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}" />
  <meta property="og:title" content="{html.escape(title)}" />
  <meta property="og:description" content="{html.escape(description)}" />
  <meta property="og:image" content="{C.SITE_URL}/assets/img/og.png" />
  <meta property="og:type" content="website" />
{alternates}
  <link rel="icon" type="image/png" sizes="512x512" href="{root}/android-chrome-512x512.png" />
  <link rel="stylesheet" href="{root}/assets/site.css?v={_v("site.css")}" />
  <link rel="stylesheet" href="{root}/assets/theme.css?v={_v("theme.css")}" />
  <script src="{root}/assets/theme.js?v={_v("theme.js")}"></script>
  {pending_css}
</head>
<body>
{(TPL / "orbital.html").read_text(encoding="utf-8")}
<div class="page">
  {banner}
  <header>
    <a class="logo" href="https://gravitopennetwork.org/" aria-label="Gravit Open Network">
      <img class="astra" src="{root}/assets/img/logo-gon-162.webp" srcset="{root}/assets/img/logo-gon-162.webp 1x, {root}/assets/img/logo-gon-324.webp 2x, {root}/assets/img/logo-gon-486.webp 3x" width="132" height="198" alt="Gravit Open Network" decoding="async" fetchpriority="high" />
    </a>
    <div class="header-right">
      {family(lang, top=True)}
      <div class="lang-switch">{lang_switch(root, lang, slug)}</div>
    </div>
  </header>
{main}
{footer(root, lang, slug)}
</div>
</body>
</html>
"""


def _check_us_tile(lang, read):
    """18 Dec 2026 (Alex): full-width tile that leads to the Check us page."""
    from content import check_us_tile as CU
    t, d = CU.T[lang]
    return (f'<a class="wide" href="{CU.url(lang)}"><div class="ic"></div><div class="t">{html.escape(t)}</div>'
            f'<div class="d">{html.escape(d)}</div><div class="m">{read} →</div></a>')


def home(root, lang, draft):
    """Logo, menu, the three parts of the Gravit triad, footer (Alex, 27 Nov 2026).
    The Foundation's introduction and principle are on the Foundation page."""
    cards = []
    for i, (slug, title, sub, overlay, url) in enumerate(C.TRIAD):
        art = f"{root}/assets/img/{slug}"
        tagline = f'\n          <p class="card-overlay-sub" aria-hidden="true">{sub}</p>' if overlay else ""
        cards.append(f"""      <a class="card has-art" href="{url}">
        <div class="card-inner">
          <h2 class="visually-hidden">{title}: {sub}</h2>
          <img class="card-art" src="{art}-480.webp" srcset="{art}-480.webp 480w, {art}-960.webp 960w"
               sizes="(max-width: 900px) 90vw, 33vw" width="480" height="720" alt="{title}. {sub}."
               {'fetchpriority="high"' if i == 0 else 'loading="lazy"'} decoding="async" />{tagline}
        </div>
      </a>""")
    main = '  <main>\n    <div class="portal-row equal">\n' + "\n".join(cards) + "\n    </div>\n  </main>"
    # 5 Dec 2026 (Alex): the six Foundation tiles also under the three cards on the home page
    from content import foundation_tiles as FT
    ft, labels = FT.T[lang], dict(zip(C.SECTIONS, C.SECTION_LABELS[lang]))
    main += ('\n  <div class="l1-wrap"><div class="l1">' + "".join(
        f'<a href="{href(root, lang, "foundation")}#{k}"><div class="ic"></div><div class="t">{labels[k]}</div>'
        f'<div class="d">{ft[i]}</div><div class="m">{ft[6]} →</div></a>' for i, k in enumerate(C.SECTIONS))
             + _check_us_tile(lang, ft[6]) + "</div></div>")
    return shell(root, lang, None, "Gravit Open Network Foundation", C.HOME["intro"][lang], main, draft)


def inner(root, lang, slug, draft):
    p = C.PAGES[slug]
    body = p["body"][lang]
    body = (body.replace("{board}", board_html(root, lang))
                .replace("{statutes}", statutes_html(lang) if "{statutes}" in body else "")
                .replace("{news}", news_html(lang) if "{news}" in body else "")
                .replace("{latest}", news_html(lang, 3) if "{latest}" in body else ""))
    title = p["title"][lang]
    main = f"""  <main class="page-main">
    <article class="content">
      <div class="eyebrow">Gravit Open Network Foundation</div>
      <h1>{html.escape(title)}</h1>
      <div class="tagline">{p["tagline"][lang]}</div>
{body}
    </article>
  </main>"""
    return shell(root, lang, slug, f"{title} · Gravit Open Network Foundation", f"{title} — Gravit Open Network Foundation", main, draft)


ROOT_INDEX = """<!DOCTYPE html>
<html lang="de"><head><meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>Gravit Open Network Foundation</title>
<link rel="stylesheet" href="{root}/assets/site.css?v={vsite}" />
<link rel="stylesheet" href="{root}/assets/theme.css?v={vtheme}" />
<script src="{root}/assets/theme.js?v={vjs}"></script>
<script>
(function(){{var l=(navigator.languages||[navigator.language||"de"]).map(function(x){{return x.slice(0,2)}});
var ok={ok};for(var i=0;i<l.length;i++){{if(ok.indexOf(l[i])>=0){{location.replace("{root}/"+l[i]+"/");return}}}}
location.replace("{root}/de/");}})();
</script></head>
<body><main class="page-main"><div class="content" style="text-align:center">
<h1>Gravit Open Network Foundation</h1>
<p>{links}</p>
</div></main></body></html>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--production", action="store_true")
    ap.add_argument("--base", default="")
    a = ap.parse_args()
    draft = not a.production
    root = a.base.rstrip("/")

    def root_index(langs, sub=""):
        links = " · ".join(f'<a href="{root}/{l}/{sub}" lang="{l}">{C.LANG_NAMES[l]}</a>' for l in langs)
        page = ROOT_INDEX.format(root=root, ok=json.dumps(langs), links=links, vsite=_v("site.css"), vtheme=_v("theme.css"), vjs=_v("theme.js"))
        return page.replace('+l[i]+"/"', f'+l[i]+"/{sub}"').replace('"/de/");', f'"/de/{sub}");') if sub else page
    out = {"index.html": root_index(C.ALL_LANGS)}
    # /blog/ (also reached from gon.foundation/blog): to the blog in the reader's language (German, French or Italian)
    out["blog/index.html"] = root_index(C.LEGAL_LANGS, "blog/")
    for lang in C.ALL_LANGS:
        out[f"{lang}/index.html"] = home(root, lang, draft)
        for slug in C.PAGES:
            if lang in page_langs(slug):
                out[f"{lang}/{slug}/index.html"] = inner(root, lang, slug, draft)

    pending = sorted({n for n, t in out.items() if 'data-pending="1"' in t})
    if a.production and pending:
        print("Refusing production build; PENDING text remains in: " + ", ".join(pending), file=sys.stderr)
        return 1

    # only now touch dist/: a refused build leaves the previous output intact
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT / "assets", DIST / "assets")
    shutil.copytree(ROOT / "static", DIST, dirs_exist_ok=True)
    for name, text in out.items():
        p = DIST / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    refs = {m for t in out.values() for m in re.findall(r'(?:src|href|srcset)="' + re.escape(root) + r'(/[^"#? ]+)', t)}
    missing = sorted(r for r in refs if not (DIST / r.lstrip("/")).exists() and not (DIST / r.lstrip("/") / "index.html").exists())
    if missing:
        print("Broken internal links/assets: " + ", ".join(missing), file=sys.stderr)
        return 1
    print(f"built {len(out)} pages ({'production' if a.production else 'preview'}), {len(pending)} with pending text")
    return 0


if __name__ == "__main__":
    sys.exit(main())
