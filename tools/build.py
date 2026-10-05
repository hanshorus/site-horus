#!/usr/bin/env python3
"""Gera as páginas estáticas do site Horus Group em português, inglês e espanhol.

Uso: python3 tools/build.py

Os textos ficam em tools/content.py. Este arquivo contém só a estrutura (HTML):
cabeçalho, rodapé, componentes e o layout de cada página, além de sitemap.xml,
robots.txt e o redirecionamento do endereço antigo /br/.
"""
import json
import math
import os
import struct
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import (CLIENTS, EMAIL, EMAIL_RH, LANGS, MEDIA_OUTLETS, PHONE, PRIVACY_URL,  # noqa: E402
                     SITE_URL, TEL, VIDEOS, WHATSAPP_NUMBER)

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE_KEYS = ["home", "about", "diff", "prevention", "risk", "multimedia", "contact"]

ICON = {
    "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/><path d="M10 13h6M10 17h4"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="1.5"/><rect x="3" y="13" width="18" height="7" rx="1.5"/><path d="M7 7.5h.01M7 16.5h.01"/>',
    "handshake": '<path d="M3 11l4-4 4 2 3-2 7 5"/><path d="M3 11v5l5 4 3-2 2 2 3-2 2 1 3-3"/><path d="m11 9 4 4"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "lock": '<rect x="5" y="11" width="14" height="10" rx="1.5"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "refresh": '<path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
    "map": '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12Z"/><circle cx="12" cy="9" r="2.5"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="m3 7 9 6 9-6"/>',
    "plug": '<path d="M9 2v6M15 2v6"/><path d="M6 8h12v4a6 6 0 0 1-12 0z"/><path d="M12 18v4"/>',
    "report": '<path d="M3 3v18h18"/><path d="M7 15l3-3 3 2 5-6"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="1.5"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/><path d="M3 13h18"/>',
    "play": '<path d="M8 5v14l11-7z"/>',
    "pause": '<path d="M9 5v14M15 5v14"/>',
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chat": '<path d="M20 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-4.2A8.5 8.5 0 1 1 20 11.5Z"/><path d="M9 9.5c.3 2.2 2.3 4.2 4.5 4.5"/>',
}
RISK_ICONS = ["users", "shield", "lock", "refresh", "chart", "eye", "report", "clock", "plug"]


def icon(name, cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'


ARROW = icon("arrow", "icon icon-arrow")


# ------------------------------------------------------------- utilitários
def image_size(path):
    """Largura e altura de um PNG, JPEG ou SVG, sem dependências externas."""
    with open(path, "rb") as f:
        data = f.read()
    if path.endswith(".svg"):
        import re
        vb = re.search(rb'viewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', data)
        return round(float(vb.group(1))), round(float(vb.group(2)))
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", data[16:24])
    i = 2
    while i < len(data):
        marker, size = data[i + 1], struct.unpack(">H", data[i + 2:i + 4])[0]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h
        i += 2 + size
    raise ValueError(f"tamanho não encontrado: {path}")


class Ctx:
    """Contexto de geração de uma página: idioma, caminhos e textos."""

    def __init__(self, lang, key):
        self.L = lang
        self.key = key
        self.ui = lang["ui"]
        self.nav = lang["nav"]
        self.P = lang["pages"][key]
        self.prefix = "../" if lang["dir"] else ""

    def asset(self, path):
        return f"{self.prefix}assets/{path}"

    def href(self, key, anchor=""):
        return self.L["slugs"][key] + (f"#{anchor}" if anchor else "")

    def logo(self, name):
        """Logo da empresa com o subtítulo no idioma da página (ex.: logo-horus-risk-en.jpg)."""
        suffix = "" if self.L["code"] == "pt" else "-" + self.L["code"]
        return f"img/logo-horus-{name}{suffix}.jpg"

    def img(self, path, alt, lazy=True, cls=""):
        w, h = image_size(os.path.join(OUT, "assets", path))
        c = f' class="{cls}"' if cls else ""
        lz = ' loading="lazy"' if lazy else ""
        return f'<img{c} src="{self.asset(path)}" alt="{alt}" width="{w}" height="{h}"{lz}>'

    @property
    def whatsapp(self):
        return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(self.ui['whatsapp_text'])}"

    def date(self, iso):
        y, m, d = iso.split("-")
        months = self.L.get("months")
        return self.L["date_format"].format(d=d if not months else int(d), m=m, y=y,
                                            mon=months[int(m) - 1] if months else "")


def abs_url(lang, key):
    path = f"/{lang['dir']}/" if lang["dir"] else "/"
    slug = lang["slugs"][key]
    return SITE_URL + path + ("" if slug == "index.html" else slug)


def rel_link(from_lang, to_lang, key):
    slug = to_lang["slugs"][key]
    if from_lang["dir"] == to_lang["dir"]:
        return slug
    if not from_lang["dir"]:
        return f"{to_lang['dir']}/{slug}"
    if not to_lang["dir"]:
        return f"../{slug}"
    return f"../{to_lang['dir']}/{slug}"


# ------------------------------------------------------- cabeçalho / rodapé
def header(c):
    nav, ui = c.nav, c.ui
    menu = [
        ("group", "about", [(nav["about"], c.href("about")), (nav["diff"], c.href("diff"))]),
        ("prevention", "prevention", [(nav["prev_about"], c.href("prevention")),
                                      (nav["prev_fraud"], c.href("prevention", "prevencao-a-fraudes"))]),
        ("risk", "risk", [(nav["risk_about"], c.href("risk")),
                          (nav["risk_services"], c.href("risk", "produtos-e-servicos"))]),
        ("multimedia", "multimedia", []),
    ]
    # Contato fica só no botão de destaque ("Fale conosco"), sem item repetido no menu
    active = {"about": "group", "diff": "group"}.get(c.key, c.key)
    items = []
    for label_key, page_key, sub in menu:
        label = nav[label_key]
        cur = ' aria-current="page"' if label_key == active else ""
        if sub:
            subs = "".join(f'<li><a href="{h}">{t}</a></li>' for t, h in sub)
            items.append(
                f'<li class="has-sub"><a href="{c.href(page_key)}"{cur}>{label}</a>'
                f'<button class="sub-toggle" aria-expanded="false" aria-label="{ui["submenu_open"]}: {label}">'
                f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>'
                f'<ul class="submenu">{subs}</ul></li>')
        else:
            items.append(f'<li><a href="{c.href(page_key)}"{cur}>{label}</a></li>')
    langs = "".join(
        f'<a href="{rel_link(c.L, M, c.key)}" hreflang="{M["html_lang"]}" lang="{M["html_lang"]}" title="{M["name"]}"'
        f'{" aria-current=" + chr(34) + "true" + chr(34) if M is c.L else ""}>{M["short"]}</a>'
        for M in LANGS)
    return f'''<a class="skip-link" href="#conteudo">{ui["skip"]}</a>
<header class="site-header">
  <div class="container header-inner">
    <a href="{c.href("home")}" class="brand">{c.img("img/logo-horus-group.png", "Horus Group", lazy=False)}</a>
    <nav class="main-nav" id="menu" aria-label="{ui["nav_label"]}">
      <ul class="nav-list">{"".join(items)}</ul>
      <div class="nav-extra">
        <span class="lang" role="group" aria-label="{ui["lang_label"]}">{langs}</span>
        <a href="{c.href("contact")}" class="btn btn-dark btn-sm"{' aria-current="page"' if c.key == "contact" else ""}>{ui["header_cta"]}</a>
      </div>
    </nav>
    <button class="menu-toggle" aria-controls="menu" aria-expanded="false" aria-label="{ui["menu_open"]}"
      data-label-open="{ui["menu_open"]}" data-label-close="{ui["menu_close"]}"><span></span><span></span><span></span></button>
  </div>
</header>'''


def footer(c):
    nav, ui = c.nav, c.ui
    return f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      <a href="{c.href("home")}" class="brand">{c.img("img/logo-horus-group.png", "Horus Group")}</a>
      <p>{ui["footer_about"]}</p>
    </div>
    <div>
      <h2 class="footer-title">Horus Group</h2>
      <ul>
        <li><a href="{c.href("about")}">{nav["about"]}</a></li>
        <li><a href="{c.href("diff")}">{nav["diff"]}</a></li>
        <li><a href="{c.href("multimedia")}">{nav["multimedia"]}</a></li>
        <li><a href="{c.href("contact")}">{nav["contact"]}</a></li>
      </ul>
    </div>
    <div>
      <h2 class="footer-title">{ui["footer_companies"]}</h2>
      <ul>
        <li><a href="{c.href("prevention")}">Horus Prevention</a></li>
        <li><a href="{c.href("prevention", "prevencao-a-fraudes")}">{nav["prev_fraud"]}</a></li>
        <li><a href="{c.href("risk")}">Horus Risk</a></li>
        <li><a href="{c.href("risk", "produtos-e-servicos")}">{nav["risk_services"]}</a></li>
      </ul>
    </div>
    <div>
      <h2 class="footer-title">{ui["footer_contact"]}</h2>
      <ul class="footer-contact">
        <li>{icon("phone")}<a href="{TEL}">{PHONE}</a></li>
        <li>{icon("chat")}<a href="{c.whatsapp}" target="_blank" rel="noopener">WhatsApp</a></li>
        <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{icon("briefcase")}<a href="mailto:{EMAIL_RH}">{EMAIL_RH}</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="container footer-bottom-inner">
      <span>Copyright © <span data-year>2026</span> {ui["rights"]}</span>
      <a href="{PRIVACY_URL}" target="_blank" rel="noopener">{ui["privacy"]}</a>
    </div>
  </div>
</footer>
<a class="whatsapp-float" href="{c.whatsapp}" target="_blank" rel="noopener" aria-label="{ui["whatsapp_float"]}" title="{ui["whatsapp_float"]}">{icon("chat")}</a>
<script src="{c.asset("js/main.js")}"></script>'''


def structured_data(c, crumbs):
    L = c.L
    data = []
    if c.key == "home":
        data.append({
            "@context": "https://schema.org", "@type": "Organization",
            "name": "Horus Group", "url": abs_url(L, "home"),
            "logo": f"{SITE_URL}/assets/img/logo-horus-group.png",
            "email": EMAIL, "telephone": "+55-11-4858-5773",
            "description": L["pages"]["home"]["description"],
            "contactPoint": [{"@type": "ContactPoint", "contactType": "customer service",
                              "telephone": "+55-11-4858-5773", "email": EMAIL,
                              "areaServed": "BR", "availableLanguage": ["Portuguese"]}],
            "subOrganization": [
                {"@type": "Organization", "name": "Horus Prevention", "url": abs_url(L, "prevention")},
                {"@type": "Organization", "name": "Horus Risk", "url": abs_url(L, "risk")},
            ],
        })
    else:
        items = [{"@type": "ListItem", "position": 1, "name": c.ui["home"], "item": abs_url(L, "home")}]
        for i, (name, key) in enumerate(crumbs, 2):
            items.append({"@type": "ListItem", "position": i, "name": name, "item": abs_url(L, key)})
        data.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    return "".join(
        f'\n  <script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in data)


def write_page(c, body, crumbs=(), theme=""):
    L, P = c.L, c.P
    alternates = "".join(
        f'\n  <link rel="alternate" hreflang="{M["html_lang"]}" href="{abs_url(M, c.key)}">' for M in LANGS)
    alternates += f'\n  <link rel="alternate" hreflang="x-default" href="{abs_url(LANGS[0], c.key)}">'
    og_alt = "".join(f'\n  <meta property="og:locale:alternate" content="{M["og_locale"]}">'
                     for M in LANGS if M is not L)
    og_image = f"{SITE_URL}/assets/img/og-image-{L['code']}.png"
    html = f'''<!doctype html>
<html lang="{L["html_lang"]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{P["title"]}</title>
  <meta name="description" content="{P["description"]}">
  <link rel="canonical" href="{abs_url(L, c.key)}">{alternates}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Horus Group">
  <meta property="og:title" content="{P["title"]}">
  <meta property="og:description" content="{P["description"]}">
  <meta property="og:url" content="{abs_url(L, c.key)}">
  <meta property="og:image" content="{og_image}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{L["og_locale"]}">{og_alt}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="theme-color" content="#111315">
  <link rel="icon" type="image/svg+xml" href="{c.asset("img/favicon.svg")}">
  <link rel="preload" href="{c.asset("fonts/manrope-latin-var.woff2")}" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{c.asset("fonts/inter-latin-var.woff2")}" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{c.asset("css/style.css")}">
  <script>document.documentElement.classList.add("js")</script>{structured_data(c, crumbs)}
</head>
<body{f' class="theme-{theme}"' if theme else ""}>
{header(c)}
<main id="conteudo">
{body}
</main>
{footer(c)}
</body>
</html>
'''
    folder = os.path.join(OUT, L["dir"]) if L["dir"] else OUT
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, L["slugs"][c.key]), "w", encoding="utf-8") as f:
        f.write(html)


# ---------------------------------------------------------------- componentes
def page_hero(c, crumbs):
    P = c.P
    trail = f'<a href="{c.href("home")}">{c.ui["home"]}</a>' + "".join(
        f'<span aria-hidden="true">/</span><span>{name}</span>' for name, _ in crumbs)
    return f'''<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb" aria-label="{c.ui["breadcrumb"]}">{trail}</nav>
    <p class="eyebrow">{P["kicker"]}</p>
    <h1>{P["h1"]}</h1>
    <p class="lead">{P["lead"]}</p>
  </div>
</section>'''


def section_head(kicker, title, sub="", center=False):
    s = f'<p class="section-sub">{sub}</p>' if sub else ""
    return f'''<div class="section-head{" section-head-center" if center else ""} reveal">
      <p class="eyebrow">{kicker}</p>
      <h2>{title}</h2>
      {s}
    </div>'''


def cta_band(c):
    ui = c.ui
    return f'''<section class="cta-band">
  <div class="container cta-inner">
    <div>
      <h2>{ui["cta_title"]}</h2>
      <p>{ui["cta_text"]} {PHONE} · {EMAIL}</p>
    </div>
    <div class="cta-actions">
      <a href="{c.whatsapp}" class="btn btn-light" target="_blank" rel="noopener">{icon("chat")} {ui["cta_whatsapp"]}</a>
      <a href="mailto:{EMAIL}" class="btn btn-outline-light">{icon("mail")} {ui["cta_email"]}</a>
    </div>
  </div>
</section>'''


def check_list(items):
    return '<ul class="checklist">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def nobreak(text):
    return text.replace("E-commerce", "E&#8209;commerce")


def companies(c):
    C, nav, ui = c.L["companies"], c.nav, c.ui
    return f'''<div class="company-grid">
      <article class="company-card company-prevention reveal">
        <div class="company-logo">{c.img(c.logo("prevention"), C["prev_alt"])}</div>
        <div class="company-body">
          <h3>{C["prev_title"]}</h3>
          <p>{C["prev_text"]}</p>
          <p class="markets"><span>{ui["markets"]}</span>{nobreak(" · ".join(C["prev_markets"]))}</p>
        </div>
        <div class="card-links">
          <a href="{c.href("prevention")}" class="link-arrow">{nav["prev_about"]} {ARROW}</a>
          <a href="{c.href("prevention", "prevencao-a-fraudes")}" class="link-arrow">{nav["prev_fraud"]} {ARROW}</a>
        </div>
      </article>
      <article class="company-card company-risk reveal">
        <div class="company-logo">{c.img(c.logo("risk"), C["risk_alt"])}</div>
        <div class="company-body">
          <h3>{C["risk_title"]}</h3>
          <p>{C["risk_text"]}</p>
          <p class="markets"><span>{ui["markets"]}</span>{" · ".join(C["risk_markets"])}</p>
        </div>
        <div class="card-links">
          <a href="{c.href("risk")}" class="link-arrow">{nav["risk_about"]} {ARROW}</a>
          <a href="{c.href("risk", "produtos-e-servicos")}" class="link-arrow">{nav["risk_services"]} {ARROW}</a>
        </div>
      </article>
    </div>'''


def clients_section(c):
    T, ui = c.L["clients"], c.ui
    half = math.ceil(len(CLIENTS) / 2)
    rows = []
    for i, chunk in enumerate((CLIENTS[:half], CLIENTS[half:])):
        logos = "".join(f'<li>{c.img(f"img/clientes/{k}.jpg", n, lazy=False)}</li>' for k, n in chunk)
        dup = "".join(f'<li aria-hidden="true">{c.img(f"img/clientes/{k}.jpg", "", lazy=False)}</li>' for k, n in chunk)
        rows.append(f'<div class="marquee{" marquee-reverse" if i else ""}"><ul class="marquee-track">{logos}{dup}</ul></div>')
    return f'''<section class="section clients" id="clientes">
  <div class="container">
    {section_head(T["kicker"], T["title"], T["sub"], center=True)}
  </div>
  <div class="marquee-wrap reveal">{"".join(rows)}</div>
  <div class="container marquee-controls">
    <button class="marquee-toggle" type="button" aria-pressed="false" data-label-pause="{ui["pause"]}" data-label-play="{ui["play"]}">
      {icon("pause", "icon icon-pause")}{icon("play", "icon icon-play")}<span>{ui["pause"]}</span>
    </button>
  </div>
</section>'''


def media_strip(c):
    M = c.L["media"]
    outlets = "".join(f"<li>{o}</li>" for o in MEDIA_OUTLETS)
    return f'''<section class="media-strip">
  <div class="container media-inner reveal">
    <div>
      <p class="eyebrow">{M["kicker"]}</p>
      <p class="media-title">{M["title"]}</p>
    </div>
    <ul class="media-outlets">{outlets}</ul>
    <a href="{c.href("multimedia")}" class="link-arrow">{M["link"]} {ARROW}</a>
  </div>
</section>'''


def mission(c, which):
    M = c.L["mission"]
    rows = "".join(f'<li><span class="mission-num">0{n}</span><span>{t}</span></li>'
                   for n, t in enumerate(M[f"{which}_items"], 1))
    return f'''<section class="section section-alt mission">
  <div class="container mission-inner">
    <div class="reveal">
      <p class="eyebrow">{M["kicker"]}</p>
      <h2>{M[f"{which}_text"]}</h2>
    </div>
    <ol class="mission-list reveal">{rows}</ol>
  </div>
</section>'''


def feature_list(items):
    lis = "".join(f'<li>{icon(i)}<span><strong>{t}</strong>{d}</span></li>' for i, t, d in items)
    return f'<ul class="feature-list">{lis}</ul>'


def company_aside(c, logo, alt, markets):
    lis = "".join(f"<li>{nobreak(m)}</li>" for m in markets + [c.ui["among_others"]])
    return f'''<aside class="company-aside reveal">
      {c.img(logo, alt)}
      <h2 class="aside-title">{c.ui["markets_served"]}</h2>
      <ul class="aside-list">{lis}</ul>
    </aside>'''


# --------------------------------------------------------------------- páginas
def build_home(c):
    P, ui = c.P, c.ui
    facts = "".join(f"<li><strong>{t}</strong><span>{d}</span></li>" for t, d in P["facts"])
    sols = "".join(
        f'''<li><a class="solution reveal" href="{c.href(page, anchor)}"><span class="solution-num">0{i}</span>
        <span class="solution-text"><strong>{t}</strong><span>{d}</span></span>{ARROW}</a></li>'''
        for i, (page, anchor, t, d) in enumerate(P["solutions"], 1))
    diff_anchor = ["profissionais", "infraestrutura", "terceirizacao"]
    diff_icon = ["users", "server", "handshake"]
    diffs = "".join(
        f'''<a class="diff reveal" href="{c.href("diff", a)}">
        {icon(ic)}
        <h3>{t}</h3>
        <p>{d}</p>
        <span class="link-arrow">{ui["learn_more"]} {ARROW}</span>
      </a>''' for (t, d), a, ic in zip(c.L["diff_items"], diff_anchor, diff_icon))
    body = f'''
<section class="hero">
  <div class="container">
    <div class="hero-copy reveal">
      <p class="eyebrow">{P["kicker"]}</p>
      <h1>{P["h1"]}</h1>
      <p class="lead">{P["lead"]}</p>
      <div class="hero-actions">
        <a href="{c.href("contact")}" class="btn btn-primary">{P["btn_primary"]}</a>
        <a href="#solucoes" class="btn btn-outline-light">{P["btn_secondary"]}</a>
      </div>
    </div>
    <ul class="hero-facts reveal">{facts}</ul>
  </div>
</section>

<section class="section">
  <div class="container intro">
    <div class="reveal">
      <p class="eyebrow">{P["intro_kicker"]}</p>
      <h2>{P["intro_title"]}</h2>
    </div>
    <div class="intro-text reveal">
      <p class="lead-dark">{P["intro_lead"]}</p>
      <p>{P["intro_text"]}</p>
      <a href="{c.href("about")}" class="link-arrow">{P["intro_link"]} {ARROW}</a>
    </div>
  </div>
</section>

<section class="section section-alt" id="empresas">
  <div class="container">
    {section_head(P["companies_kicker"], P["companies_title"], P["companies_sub"])}
    {companies(c)}
  </div>
</section>

<section class="section" id="solucoes">
  <div class="container solutions">
    <div class="solutions-head reveal">
      <p class="eyebrow">{P["solutions_kicker"]}</p>
      <h2>{P["solutions_title"]}</h2>
      <p class="section-sub">{P["solutions_sub"]}</p>
      <a href="{c.href("contact")}" class="btn btn-secondary">{P["solutions_btn"]}</a>
    </div>
    <ol class="solution-list">{sols}</ol>
  </div>
</section>

<section class="section section-dark" id="diferenciais">
  <div class="container">
    {section_head(P["diff_kicker"], P["diff_title"])}
    <div class="diff-grid">{diffs}</div>
  </div>
</section>

{clients_section(c)}

{media_strip(c)}

{cta_band(c)}
'''
    write_page(c, body)


def build_about(c):
    P, nav = c.P, c.nav
    crumbs = [(nav["group"], "about"), (nav["about"], "about")]
    composition = P["composition"].format(
        prevention=f'<a href="{c.href("prevention")}" class="txt-prevention">Horus Prevention</a>',
        risk=f'<a href="{c.href("risk")}" class="txt-risk">Horus Risk</a>')
    body = f'''
{page_hero(c, crumbs)}

<section class="section">
  <div class="container split">
    <div class="prose reveal">
      <p class="lead-dark">{P["text_lead"]}</p>
      <p>{P["text"]}</p>
      <p>{composition}</p>
      {feature_list(P["features"])}
    </div>
    <figure class="photo reveal">{c.img("img/fotos/equipe-analise.jpg", P["photo_alt"], lazy=False)}</figure>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    {section_head(P["companies_kicker"], P["companies_title"])}
    {companies(c)}
  </div>
</section>

{cta_band(c)}
'''
    write_page(c, body, crumbs[1:])


def build_diff(c):
    P, nav = c.P, c.nav
    crumbs = [(nav["group"], "about"), (nav["diff"], "diff")]
    links = "".join(f'<a href="#{s["id"]}">{t}</a>' for s, (t, _) in zip(P["sections"], c.L["diff_items"]))
    sections = []
    for i, (s, (title, _)) in enumerate(zip(P["sections"], c.L["diff_items"])):
        photo = f'<figure class="photo reveal">{c.img("img/fotos/" + s["photo"], s["alt"])}</figure>'
        paras = "".join(f"<p>{p}</p>" for p in s["paragraphs"])
        feats = feature_list(s["features"]) if s.get("features") else ""
        text = f'''<div class="prose reveal">
      <p class="eyebrow">{s["kicker"]}</p>
      <h2>{title}</h2>
      <p class="lead-dark">{s["lead"]}</p>
      {paras}
      {feats}
    </div>'''
        right = i % 2 == 1
        layout = "split-photo-right" if right else "split-photo-left"
        inner = text + photo if right else photo + text
        alt = " section-alt" if right else ""
        sections.append(f'''<section class="section{alt} feature-row" id="{s["id"]}">
  <div class="container split split-center {layout}">
    {inner}
  </div>
</section>''')
    body = f'''
{page_hero(c, crumbs)}

<nav class="subnav" aria-label="{P["subnav_label"]}">
  <div class="container subnav-inner">{links}</div>
</nav>

{"".join(sections)}

{cta_band(c)}
'''
    write_page(c, body, crumbs[1:])


def build_prevention(c):
    P, nav = c.P, c.nav
    crumbs = [(nav["prevention"], "prevention")]
    paras = "".join(f"<p>{p}</p>" for p in P["paragraphs"])
    steps = "".join(
        f'<li><span class="tl-num">{n}</span><div><h4>{t}</h4>{check_list(items)}</div></li>'
        for n, (t, items) in enumerate(P["steps"], 1))
    infra_icons = ["lock", "refresh", "chart", "eye"]
    infra = "".join(f"<li>{icon(i)}{t}</li>" for i, t in zip(infra_icons, P["infra"]))
    body = f'''
{page_hero(c, crumbs)}

<section class="section">
  <div class="container split">
    <div class="prose reveal">
      <p class="lead-dark">{P["text_lead"]}</p>
      {paras}
    </div>
    {company_aside(c, c.logo("prevention"), c.L["companies"]["prev_alt"], c.L["companies"]["prev_markets"])}
  </div>
</section>

{mission(c, "prev")}

<section class="section" id="prevencao-a-fraudes">
  <div class="container">
    {section_head(nav["prev_fraud"], P["consulting_title"])}
    <div class="split split-top" id="consultoria">
      <div class="reveal">
        <h3 class="h-sub">{P["objectives_title"]}</h3>
        {check_list(P["objectives"])}
      </div>
      <div class="reveal">
        <h3 class="h-sub">{P["steps_title"]}</h3>
        <ol class="timeline">{steps}</ol>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt" id="servicos">
  <div class="container">
    {section_head(P["services_kicker"], P["services_title"])}

    <article class="service-detail reveal" id="gestao-terceirizada">
      <div class="sd-head">{icon("eye")}<h3>{P["outsourcing_title"]}</h3></div>
      <div class="sd-grid">
        {check_list(P["outsourcing"])}
        <div class="infra-box">
          <h4>{P["infra_title"]}</h4>
          <ul class="mini-list">{infra}</ul>
        </div>
      </div>
    </article>

    <div class="two-col">
      <article class="service-detail reveal" id="treinamento">
        <div class="sd-head">{icon("book")}<h3>{P["training_title"]}</h3></div>
        {check_list(P["training"])}
      </article>
      <article class="service-detail reveal" id="investigacao">
        <div class="sd-head">{icon("map")}<h3>{P["investigation_title"]}</h3></div>
        {check_list(P["investigation"])}
      </article>
    </div>
  </div>
</section>

{cta_band(c)}
'''
    write_page(c, body, crumbs, "prevention")


def build_risk(c):
    P, nav = c.P, c.nav
    crumbs = [(nav["risk"], "risk")]
    paras = "".join(f"<p>{p}</p>" for p in P["paragraphs"])
    items = "".join(f'<li class="reveal">{icon(i)}<p>{t}</p></li>' for i, t in zip(RISK_ICONS, P["services"]))
    body = f'''
{page_hero(c, crumbs)}

<section class="section">
  <div class="container split">
    <div class="prose reveal">
      <p class="lead-dark">{P["text_lead"]}</p>
      {paras}
    </div>
    {company_aside(c, c.logo("risk"), c.L["companies"]["risk_alt"], c.L["companies"]["risk_markets"])}
  </div>
</section>

{mission(c, "risk")}

<section class="section" id="produtos-e-servicos">
  <div class="container">
    {section_head(nav["risk_services"], P["services_title"], P["services_sub"])}
    <ul class="risk-grid">{items}</ul>
  </div>
</section>

{cta_band(c)}
'''
    write_page(c, body, crumbs, "risk")


def build_multimedia(c):
    P, nav = c.P, c.nav
    crumbs = [(nav["multimedia"], "multimedia")]
    cards = "".join(
        f'''<li><button class="video-card{" is-active" if i == 0 else ""}" data-video="{v}" data-title="{t}" data-date="{c.date(d)}">
      <span class="vc-thumb"><img src="https://i.ytimg.com/vi/{v}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy">{icon("play", "vc-play")}</span>
      <span class="vc-meta"><time datetime="{d}">{c.date(d)}</time><strong lang="pt-BR">{t}</strong></span></button></li>'''
        for i, (v, d, t) in enumerate(VIDEOS))
    v0 = VIDEOS[0]
    audios = "".join(
        f'''<article class="audio-card reveal">
        {icon("mic")}
        <div>
          <h3>{t}</h3>
          <p class="muted">{meta}</p>
          <audio controls preload="none" lang="pt-BR"><source src="{c.asset("audio/" + f)}" type="audio/mpeg">{P["no_audio"]}</audio>
        </div>
      </article>''' for f, t, meta in P["audios"])
    body = f'''
{page_hero(c, crumbs)}

<section class="section">
  <div class="container">
    {section_head(P["videos_kicker"], P["videos_title"])}
    <div class="video-layout">
      <div class="video-main reveal">
        <div class="video-frame" id="video-frame" data-video="{v0[0]}">
          <button class="video-poster" aria-label="{P["play"]}: {v0[2]}">
            <img src="https://i.ytimg.com/vi/{v0[0]}/hqdefault.jpg" alt="" width="480" height="360">
            {icon("play", "vp-play")}
          </button>
        </div>
        <p class="video-caption"><time id="video-date" datetime="{v0[1]}">{c.date(v0[1])}</time> <strong id="video-title" lang="pt-BR">{v0[2]}</strong></p>
      </div>
      <ul class="video-list reveal">{cards}</ul>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    {section_head(P["audio_kicker"], P["audio_title"])}
    <div class="audio-grid">{audios}</div>
  </div>
</section>

{cta_band(c)}
'''
    write_page(c, body, crumbs)


def build_contact(c):
    P, nav = c.P, c.nav
    crumbs = [(nav["contact"], "contact")]
    jobs_mail = f"mailto:{EMAIL_RH}?subject={quote(P['jobs_subject'])}"
    J = P["careers"]
    body = f'''
{page_hero(c, crumbs)}

<section class="section">
  <div class="container">
    <div class="channel-grid">
      <article class="channel reveal">
        {icon("chat")}
        <p class="channel-label">{P["phone_label"]}</p>
        <a class="channel-value" href="{TEL}">{PHONE}</a>
        <p class="muted">{P["phone_text"]}</p>
        <div class="channel-actions">
          <a href="{c.whatsapp}" class="btn btn-primary" target="_blank" rel="noopener">{icon("chat")} {P["phone_whatsapp"]}</a>
          <a href="{TEL}" class="btn btn-secondary">{icon("phone")} {P["phone_call"]}</a>
        </div>
      </article>
      <article class="channel reveal">
        {icon("mail")}
        <p class="channel-label">{P["email_label"]}</p>
        <a class="channel-value" href="mailto:{EMAIL}">{EMAIL}</a>
        <p class="muted">{P["email_text"]}</p>
        <div class="channel-actions">
          <a href="mailto:{EMAIL}" class="btn btn-primary">{icon("mail")} {P["email_btn"]}</a>
        </div>
      </article>
      <article class="channel reveal">
        {icon("briefcase")}
        <p class="channel-label">{P["jobs_label"]}</p>
        <a class="channel-value" href="{jobs_mail}">{EMAIL_RH}</a>
        <p class="muted">{P["jobs_text"]}</p>
        <div class="channel-actions">
          <a href="#trabalhe-conosco" class="btn btn-primary">{icon("users")} {P["jobs_more"]}</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section section-alt careers" id="trabalhe-conosco">
  <div class="container split split-center split-photo-left">
    <figure class="photo reveal">{c.img("img/fotos/profissionais.jpg", J["alt"])}</figure>
    <div class="prose reveal">
      <p class="eyebrow">{J["kicker"]}</p>
      <h2>{J["title"]}</h2>
      <p class="lead-dark">{J["lead"]}</p>
      <p>{J["text"]}</p>
      {feature_list(J["features"])}
      <p class="careers-cta-text">{J["cta_text"]}</p>
      <a href="{jobs_mail}" class="btn btn-primary">{icon("mail")} {P["jobs_btn"]}</a>
    </div>
  </div>
</section>
'''
    write_page(c, body, crumbs)


BUILDERS = {
    "home": build_home, "about": build_about, "diff": build_diff, "prevention": build_prevention,
    "risk": build_risk, "multimedia": build_multimedia, "contact": build_contact,
}


# ------------------------------------------------- sitemap, robots e redirect
def build_sitemap():
    urls = []
    for L in LANGS:
        for key in PAGE_KEYS:
            alts = "".join(
                f'\n    <xhtml:link rel="alternate" hreflang="{M["html_lang"]}" href="{abs_url(M, key)}"/>' for M in LANGS)
            urls.append(f"  <url>\n    <loc>{abs_url(L, key)}</loc>{alts}\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(urls) + "\n</urlset>\n")
    with open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    with open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")


def build_br_redirect():
    """O site antigo usava /br/; este arquivo leva quem chegar por lá para a página inicial."""
    os.makedirs(os.path.join(OUT, "br"), exist_ok=True)
    html = f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <title>Horus Group</title>
  <meta name="robots" content="noindex">
  <link rel="canonical" href="{SITE_URL}/">
  <meta http-equiv="refresh" content="0; url=../index.html">
</head>
<body><p><a href="../index.html">Horus Group</a></p></body>
</html>
'''
    with open(os.path.join(OUT, "br", "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    for lang in LANGS:
        for key in PAGE_KEYS:
            BUILDERS[key](Ctx(lang, key))
    build_sitemap()
    build_br_redirect()
    print(f"ok: {len(LANGS) * len(PAGE_KEYS)} páginas, sitemap.xml, robots.txt, br/index.html")
