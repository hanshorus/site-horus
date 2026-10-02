#!/usr/bin/env python3
"""Gera as páginas estáticas do site Horus Group (cabeçalho e rodapé compartilhados).

Uso: python3 tools/build.py
"""
import math
import os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ICON = {
    "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8.3 8 9 4.6-.7 8-4.5 8-9V6l-8-3Z"/><path d="m9 12 2 2 4-4"/>',
    "doc": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/><path d="M10 13h6M10 17h4"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 3.5 6"/>',
    "server": '<rect x="3" y="4" width="18" height="7" rx="1.5"/><rect x="3" y="13" width="18" height="7" rx="1.5"/><path d="M7 7.5h.01M7 16.5h.01"/>',
    "handshake": '<path d="M3 11l4-4 4 2 3-2 7 5"/><path d="M3 11v5l5 4 3-2 2 2 3-2 2 1 3-3"/><path d="m11 9 4 4"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "trend": '<path d="m3 17 6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
    "down": '<path d="m3 7 6 6 4-4 8 8"/><path d="M14 17h7v-7"/>',
    "coins": '<circle cx="9" cy="9" r="6"/><path d="M18.1 10.4A6 6 0 1 1 10.4 18"/>',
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
    "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chat": '<path d="M20 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-4.2A8.5 8.5 0 1 1 20 11.5Z"/><path d="M9 9.5c.3 2.2 2.3 4.2 4.5 4.5"/>',
}

PHONE = "+55 (11) 4858.5773"
TEL = "tel:+551148585773"
WHATSAPP = "https://wa.me/551148585773?text=Ol%C3%A1%21%20Vim%20pelo%20site%20da%20Horus%20Group."
EMAIL = "horus@horusgrp.com.br"


def icon(name, cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'


ARROW = icon("arrow", "icon icon-arrow")

NAV = [
    ("Horus Group", "quem-somos.html", "group", [
        ("Quem somos", "quem-somos.html"),
        ("Nossos diferenciais", "diferenciais.html"),
    ]),
    ("Horus Prevention", "horus-prevention.html", "prevention", [
        ("Sobre a Horus Prevention", "horus-prevention.html"),
        ("Prevenção a Fraudes", "horus-prevention.html#prevencao-a-fraudes"),
    ]),
    ("Horus Risk", "horus-risk.html", "risk", [
        ("Sobre a Horus Risk", "horus-risk.html"),
        ("Produtos e Serviços", "horus-risk.html#produtos-e-servicos"),
    ]),
    ("Multimídia", "multimidia.html", "multimidia", []),
    ("Contato", "contato.html", "contato", []),
]


def header(active):
    items = []
    for label, href, key, sub in NAV:
        cur = ' aria-current="page"' if key == active else ""
        if sub:
            subs = "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in sub)
            items.append(
                f'<li class="has-sub"><a href="{href}"{cur}>{label}</a>'
                f'<button class="sub-toggle" aria-expanded="false" aria-label="Abrir submenu {label}">'
                f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>'
                f'<ul class="submenu">{subs}</ul></li>')
        else:
            items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    return f'''<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header">
  <div class="container header-inner">
    <a href="index.html" class="brand"><img src="assets/img/logo-horus-group.png" alt="Horus Group" width="197" height="76"></a>
    <nav class="main-nav" id="menu" aria-label="Navegação principal">
      <ul class="nav-list">{"".join(items)}</ul>
      <div class="nav-extra">
        <span class="lang" aria-label="Idioma">
          <a href="index.html" aria-current="true" lang="pt-BR" title="Português">PT</a>
          <a href="https://www.horusgrp.com.br/en" lang="en" title="English">EN</a>
          <a href="https://www.horusgrp.com.br/es" lang="es" title="Español">ES</a>
        </span>
        <a href="contato.html" class="btn btn-dark btn-sm">Fale conosco</a>
      </div>
    </nav>
    <button class="menu-toggle" aria-controls="menu" aria-expanded="false" aria-label="Abrir menu"><span></span><span></span><span></span></button>
  </div>
</header>'''


FOOTER = f'''<footer class="site-footer">
  <div class="container footer-grid">
    <div class="footer-brand">
      <a href="index.html" class="brand"><img src="assets/img/logo-horus-group.png" alt="Horus Group" width="197" height="76" loading="lazy"></a>
      <p>Soluções em prevenção à fraude e gestão de risco, por meio da Horus Prevention e da Horus Risk.</p>
    </div>
    <div>
      <h2 class="footer-title">Horus Group</h2>
      <ul>
        <li><a href="quem-somos.html">Quem somos</a></li>
        <li><a href="diferenciais.html">Nossos diferenciais</a></li>
        <li><a href="multimidia.html">Multimídia</a></li>
        <li><a href="contato.html">Contato</a></li>
      </ul>
    </div>
    <div>
      <h2 class="footer-title">Empresas</h2>
      <ul>
        <li><a href="horus-prevention.html">Horus Prevention</a></li>
        <li><a href="horus-prevention.html#prevencao-a-fraudes">Prevenção a Fraudes</a></li>
        <li><a href="horus-risk.html">Horus Risk</a></li>
        <li><a href="horus-risk.html#produtos-e-servicos">Produtos e Serviços</a></li>
      </ul>
    </div>
    <div>
      <h2 class="footer-title">Contato</h2>
      <ul class="footer-contact">
        <li>{icon("phone")}<a href="{TEL}">{PHONE}</a></li>
        <li>{icon("chat")}<a href="{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a></li>
        <li>{icon("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>{icon("briefcase")}<a href="mailto:rh@horusgrp.com.br">rh@horusgrp.com.br</a></li>
      </ul>
    </div>
  </div>
  <div class="footer-bottom">
    <div class="container footer-bottom-inner">
      <span>Copyright © <span data-year>2026</span> Horus — Todos os direitos reservados</span>
      <a href="https://horusgrp.com.br/POLITICA_DE_LGPD.pdf" target="_blank" rel="noopener">Política de Privacidade</a>
    </div>
  </div>
</footer>
<script src="assets/js/main.js"></script>'''


def page(filename, title, description, active, body, theme=""):
    html = f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_BR">
  <meta name="theme-color" content="#111315">
  <link rel="icon" type="image/svg+xml" href="assets/img/favicon.svg">
  <link rel="preload" href="assets/fonts/manrope-latin-var.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/css/style.css">
  <script>document.documentElement.classList.add("js")</script>
</head>
<body{f' class="theme-{theme}"' if theme else ""}>
{header(active)}
<main id="conteudo">
{body}
</main>
{FOOTER}
</body>
</html>
'''
    with open(os.path.join(OUT, filename), "w", encoding="utf-8") as f:
        f.write(html)


def page_hero(kicker, title, lead, crumbs):
    trail = '<a href="index.html">Início</a>' + "".join(
        f'<span aria-hidden="true">/</span><span>{c}</span>' for c in crumbs)
    return f'''<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb" aria-label="Você está em">{trail}</nav>
    <p class="eyebrow">{kicker}</p>
    <h1>{title}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>'''


def section_head(kicker, title, sub="", center=False):
    s = f'<p class="section-sub">{sub}</p>' if sub else ""
    return f'''<div class="section-head{" section-head-center" if center else ""} reveal">
      <p class="eyebrow">{kicker}</p>
      <h2>{title}</h2>
      {s}
    </div>'''


def cta_band():
    return f'''<section class="cta-band">
  <div class="container cta-inner">
    <div>
      <h2>Vamos conversar sobre a sua operação?</h2>
      <p>Atendimento por telefone, WhatsApp e e-mail: {PHONE} · {EMAIL}</p>
    </div>
    <div class="cta-actions">
      <a href="{WHATSAPP}" class="btn btn-light" target="_blank" rel="noopener">{icon("chat")} Fale pelo WhatsApp</a>
      <a href="mailto:{EMAIL}" class="btn btn-outline-light">{icon("mail")} Enviar e-mail</a>
    </div>
  </div>
</section>'''


def check_list(items):
    return '<ul class="checklist">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def companies():
    return f'''<div class="company-grid">
      <article class="company-card company-prevention reveal">
        <div class="company-logo"><img src="assets/img/logo-horus-prevention.jpg" alt="Horus Prevention — Soluções em prevenção à fraude" width="250" height="101" loading="lazy"></div>
        <div class="company-body">
          <h3>Gestão de risco para meios eletrônicos de pagamento</h3>
          <p>Acompanha e identifica comportamentos suspeitos em transações no comércio eletrônico e com cartões no mundo físico.</p>
          <p class="markets"><span>Mercados</span>Bancos · Telefonia móvel e fixa · Financeiras · Varejo · E&#8209;commerce · Adquirentes</p>
        </div>
        <div class="card-links">
          <a href="horus-prevention.html" class="link-arrow">Sobre a Horus Prevention {ARROW}</a>
          <a href="horus-prevention.html#prevencao-a-fraudes" class="link-arrow">Prevenção a Fraudes {ARROW}</a>
        </div>
      </article>
      <article class="company-card company-risk reveal">
        <div class="company-logo"><img src="assets/img/logo-horus-risk.jpg" alt="Horus Risk — Soluções em gestão de risco" width="250" height="101" loading="lazy"></div>
        <div class="company-body">
          <h3>Gestão de risco para a concessão de crédito</h3>
          <p>Faz a análise prévia de propostas e documentações no ato da concessão de crédito, com mão de obra especializada e soluções sob medida.</p>
          <p class="markets"><span>Mercados</span>Bancos · Financeiras · Consignado · Veículos</p>
        </div>
        <div class="card-links">
          <a href="horus-risk.html" class="link-arrow">Sobre a Horus Risk {ARROW}</a>
          <a href="horus-risk.html#produtos-e-servicos" class="link-arrow">Produtos e Serviços {ARROW}</a>
        </div>
      </article>
    </div>'''


CLIENTS = [
    ("santander", "Santander"), ("get", "GetNet"), ("brb", "BRB — Banco de Brasília"),
    ("dacasa", "Dacasa Financeira"), ("panamericano", "Pan Americano"), ("avianca", "Avianca"),
    ("marisa", "Marisa"), ("besni", "Besni"), ("csu", "CSU"), ("redesplan", "Redesplan"),
    ("itssystem", "ITS System"), ("ibi", "ibi"), ("oipaggo", "Oi Paggo"), ("condutor", "Conductor"),
    ("comprafacil", "Comprafácil"), ("hermes", "Hermes"), ("credsystem", "Credsystem"),
    ("queroquero", "Quero-Quero"), ("policard", "Policard"), ("trip", "Trip Linhas Aéreas"),
    ("cea", "C&amp;A"), ("flytour", "Flytour"), ("fortbrasil", "FortBrasil"), ("carrefour", "Carrefour"),
    ("olhonoclick", "Olho no Click"), ("acsp", "Associação Comercial de São Paulo"), ("alelo", "Alelo"),
    ("viajanet", "ViajaNet"), ("braspag", "Braspag"), ("moip", "Moip"), ("tray", "Tray"),
    ("elavon", "Elavon"), ("sodexo", "Sodexo"), ("ticket", "Ticket"), ("webpremios", "Web Prêmios"),
    ("multiplus", "Multiplus"), ("tam", "TAM"), ("avista", "Avista"), ("pagpop", "PagPop"),
]


def clients_section():
    half = math.ceil(len(CLIENTS) / 2)
    rows = []
    for i, chunk in enumerate((CLIENTS[:half], CLIENTS[half:])):
        logos = "".join(f'<li><img src="assets/img/clientes/{k}.jpg" alt="{n}"></li>' for k, n in chunk)
        dup = "".join(f'<li aria-hidden="true"><img src="assets/img/clientes/{k}.jpg" alt=""></li>' for k, n in chunk)
        rows.append(f'<div class="marquee{" marquee-reverse" if i else ""}"><ul class="marquee-track">{logos}{dup}</ul></div>')
    return f'''<section class="section clients" id="clientes">
  <div class="container">
    {section_head("Clientes", "Empresas que confiam na Horus",
                  "Bancos, financeiras, varejo, e-commerce, adquirentes, companhias aéreas e meios de pagamento.", center=True)}
  </div>
  <div class="marquee-wrap reveal">{"".join(rows)}</div>
</section>'''


def mission(text, items):
    rows = "".join(
        f'<li><span class="mission-num">0{n}</span><span>{t}</span></li>' for n, t in enumerate(items, 1))
    return f'''<section class="section section-alt mission">
  <div class="container mission-inner">
    <div class="reveal">
      <p class="eyebrow">Nossa missão</p>
      <h2>{text}</h2>
    </div>
    <ol class="mission-list reveal">{rows}</ol>
  </div>
</section>'''


MISSION_PREV = ["Redução das perdas financeiras", "Redução dos custos operacionais", "Aumento de receita e rentabilidade"]
MISSION_RISK = ["Redução na entrada de propostas fraudulentas", "Redução dos custos operacionais", "Aumento de receita e rentabilidade"]

# ------------------------------------------------------------------ HOME
SOLUTIONS = [
    ("horus-prevention.html#consultoria", "Consultoria em prevenção a fraudes",
     "Diagnóstico dos fluxos operacionais, plano de ação e suporte na implantação das ações corretivas."),
    ("horus-prevention.html#gestao-terceirizada", "Gestão terceirizada de análise de fraudes",
     "Equipes de detecção coordenadas por profissionais qualificados, com atividade 24 horas nos 7 dias por semana."),
    ("horus-risk.html#produtos-e-servicos", "Serviços na concessão de crédito",
     "Verificação e análise de fraude em propostas e documentos antes da aprovação do crédito."),
    ("horus-prevention.html#treinamento", "Treinamento de prevenção à fraude",
     "Capacitação para gestão interna, ponto de venda e concessão de crédito."),
    ("horus-prevention.html#investigacao", "Investigação externa",
     "Pessoal especializado e suporte jurídico pré e pós-investigação, em todo o território nacional."),
]
sol_rows = "".join(
    f'''<li><a class="solution reveal" href="{h}"><span class="solution-num">0{i}</span>
        <span class="solution-text"><strong>{t}</strong><span>{d}</span></span>{ARROW}</a></li>'''
    for i, (h, t, d) in enumerate(SOLUTIONS, 1))

home = f'''
<section class="hero">
  <div class="container">
    <div class="hero-copy reveal">
      <p class="eyebrow">Prevenção à fraude e gestão de risco</p>
      <h1>Atuamos em todo o ciclo de prevenção à fraude.</h1>
      <p class="lead">Soluções sob medida para meios eletrônicos de pagamento e concessão de crédito, com profissionais
        especializados, infraestrutura segura e sistemas e processos customizados para cada cliente.</p>
      <div class="hero-actions">
        <a href="contato.html" class="btn btn-primary">Fale com a Horus</a>
        <a href="#solucoes" class="btn btn-outline-light">Conheça as soluções</a>
      </div>
    </div>
    <ul class="hero-facts reveal">
      <li><strong>24 h · 7 dias</strong><span>Atividade ininterrupta de análise e monitoramento</span></li>
      <li><strong>Acesso controlado</strong><span>Controle de acesso físico e lógico na operação</span></li>
      <li><strong>Contingência</strong><span>Plano nos mesmos requisitos do site principal</span></li>
      <li><strong>Qualquer sistema</strong><span>Operação adaptada à plataforma de cada cliente</span></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="container intro">
    <div class="reveal">
      <p class="eyebrow">Quem somos</p>
      <h2>Soluções customizadas de acordo com as necessidades de cada cliente.</h2>
    </div>
    <div class="intro-text reveal">
      <p class="lead-dark">A Horus Group elabora e desenvolve as melhores soluções para a implantação de operações,
        customizando sistemas e processos de acordo com as necessidades de cada cliente.</p>
      <p>A companhia disponibiliza recursos específicos, tais como instalações modernas, suporte tecnológico e
        soluções únicas para cada projeto, com o suporte de profissionais especializados.</p>
      <a href="quem-somos.html" class="link-arrow">Conheça o Horus Group {ARROW}</a>
    </div>
  </div>
</section>

<section class="section section-alt" id="empresas">
  <div class="container">
    {section_head("Empresas do grupo", "Duas especialidades complementares.",
                  "A Horus Group é composta pela Horus Prevention e pela Horus Risk.")}
    {companies()}
  </div>
</section>

<section class="section" id="solucoes">
  <div class="container solutions">
    <div class="solutions-head reveal">
      <p class="eyebrow">Produtos e serviços</p>
      <h2>Soluções para cada etapa da prevenção à fraude.</h2>
      <p class="section-sub">Do cadastramento do cliente ao monitoramento das transações e à recuperação de perdas.</p>
      <a href="contato.html" class="btn btn-secondary">Fale com um especialista</a>
    </div>
    <ol class="solution-list">{sol_rows}</ol>
  </div>
</section>

<section class="section section-dark" id="diferenciais">
  <div class="container">
    {section_head("Nossos diferenciais", "Pessoas, estrutura e experiência a serviço da sua operação.")}
    <div class="diff-grid">
      <a class="diff reveal" href="diferenciais.html#profissionais">
        {icon("users")}
        <h3>Profissionais altamente qualificados</h3>
        <p>A capacitação de nossos profissionais é a base de nosso negócio.</p>
        <span class="link-arrow">Saiba mais {ARROW}</span>
      </a>
      <a class="diff reveal" href="diferenciais.html#infraestrutura">
        {icon("server")}
        <h3>Infraestrutura moderna</h3>
        <p>Infraestrutura com alto nível de segurança e qualidade nas instalações.</p>
        <span class="link-arrow">Saiba mais {ARROW}</span>
      </a>
      <a class="diff reveal" href="diferenciais.html#terceirizacao">
        {icon("handshake")}
        <h3>Experiência em terceirização</h3>
        <p>O planejamento e a gestão compartilhada com nossos clientes são essenciais em nossos processos de terceirização.</p>
        <span class="link-arrow">Saiba mais {ARROW}</span>
      </a>
    </div>
  </div>
</section>

{clients_section()}

{cta_band()}
'''
page("index.html", "Horus Group | Prevenção à Fraude e Gestão de Risco",
     "A Horus Group atua em todo o ciclo de prevenção à fraude: Horus Prevention, para meios eletrônicos de pagamento, e Horus Risk, para concessão de crédito.",
     "home", home)

# ------------------------------------------------------------- QUEM SOMOS
quem = f'''
{page_hero("Quem somos", "Horus Group", "A Horus Group atua em todo o ciclo de prevenção à fraude.", ["Horus Group", "Quem somos"])}

<section class="section">
  <div class="container split">
    <div class="prose reveal">
      <p class="lead-dark">Elabora e desenvolve as melhores soluções para a implantação de operações, customizando sistemas e processos de acordo com as necessidades de cada cliente.</p>
      <p>A companhia disponibiliza recursos específicos, tais como: instalações modernas, suporte tecnológico e soluções únicas para cada projeto, com o suporte de profissionais especializados.</p>
      <p>É composta por duas empresas: a <a href="horus-prevention.html" class="txt-prevention">Horus Prevention</a>, que acompanha e identifica comportamentos suspeitos em transações no comércio eletrônico e com cartões no mundo físico,
        e a <a href="horus-risk.html" class="txt-risk">Horus Risk</a>, que faz a análise prévia de propostas e documentações no ato da concessão de crédito.</p>
      <ul class="feature-list">
        <li>{icon("server")}<span><strong>Instalações modernas</strong>Estrutura segura e preparada para cada operação.</span></li>
        <li>{icon("plug")}<span><strong>Suporte tecnológico</strong>Sistemas e processos customizados.</span></li>
        <li>{icon("users")}<span><strong>Profissionais especializados</strong>Soluções únicas para cada projeto.</span></li>
      </ul>
    </div>
    <figure class="photo reveal">
      <img src="assets/img/fotos/equipe-analise.jpg" alt="Profissionais da Horus analisando informações" width="277" height="416">
    </figure>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    {section_head("Empresas do grupo", "Conheça cada empresa e seus valores.")}
    {companies()}
  </div>
</section>

{cta_band()}
'''
page("quem-somos.html", "Quem somos | Horus Group",
     "A Horus Group atua em todo o ciclo de prevenção à fraude e é composta pela Horus Prevention e pela Horus Risk.",
     "group", quem)

# ----------------------------------------------------------- DIFERENCIAIS
dif = f'''
{page_hero("Nossos diferenciais", "Pessoas, estrutura e experiência", "Profissionais altamente qualificados, infraestrutura moderna e experiência em terceirização.", ["Horus Group", "Nossos diferenciais"])}

<nav class="subnav" aria-label="Diferenciais">
  <div class="container subnav-inner">
    <a href="#profissionais">Profissionais altamente qualificados</a>
    <a href="#infraestrutura">Infraestrutura moderna</a>
    <a href="#terceirizacao">Experiência em terceirização</a>
  </div>
</nav>

<section class="section feature-row" id="profissionais">
  <div class="container split split-center split-photo-left">
    <figure class="photo reveal"><img src="assets/img/fotos/profissionais.jpg" alt="Equipe de profissionais da Horus" width="277" height="416" loading="lazy"></figure>
    <div class="prose reveal">
      <p class="eyebrow">01 · Pessoas</p>
      <h2>Profissionais altamente qualificados</h2>
      <p class="lead-dark">Com as atividades de Monitoramento da Operação e Gestão da Qualidade, a Horus conta com profissionais treinados e altamente qualificados nas operações.</p>
      <p>A formação de profissionais em Prevenção à Fraude é a essência do sucesso e da eficiência de uma operação.</p>
      <p>A valorização e o plano de carreira proporcionam funcionários motivados, garantindo qualidade na operação a longo prazo e baixo índice de <em>turnover</em>.</p>
    </div>
  </div>
</section>

<section class="section section-alt feature-row" id="infraestrutura">
  <div class="container split split-center split-photo-right">
    <div class="prose reveal">
      <p class="eyebrow">02 · Estrutura</p>
      <h2>Infraestrutura moderna</h2>
      <p class="lead-dark">Com uma infraestrutura moderna, a Horus garante excelente produtividade e estabilidade nas operações.</p>
      <p>A Horus investe na infraestrutura de seu site principal com um parque tecnológico avançado. Possui plano de contingência nos mesmos requisitos do site principal.</p>
      <ul class="feature-list">
        <li>{icon("lock")}<span><strong>Alto nível de segurança</strong>Controle de acesso físico e lógico.</span></li>
        <li>{icon("refresh")}<span><strong>Plano de contingência</strong>Nos mesmos requisitos do site principal.</span></li>
        <li>{icon("chart")}<span><strong>Rápido acréscimo de Posições de Análise</strong>Atendendo à demanda dos clientes a qualquer momento, inclusive em períodos sazonais.</span></li>
      </ul>
    </div>
    <figure class="photo reveal"><img src="assets/img/fotos/seguranca.jpg" alt="Cadeado sobre teclado representando segurança" width="277" height="416" loading="lazy"></figure>
  </div>
</section>

<section class="section feature-row" id="terceirizacao">
  <div class="container split split-center split-photo-left">
    <figure class="photo reveal"><img src="assets/img/fotos/operacao.jpg" alt="Analistas da Horus na operação" width="277" height="416" loading="lazy"></figure>
    <div class="prose reveal">
      <p class="eyebrow">03 · Experiência</p>
      <h2>Experiência em terceirização</h2>
      <p class="lead-dark">A Horus tem grande experiência em terceirizações. Oferece mão de obra especializada, qualidade e baixo custo aos clientes.</p>
      <p>O planejamento é o início para o sucesso de uma migração.</p>
      <p>Investir em gestão de qualidade e na capacitação dos analistas de Prevenção a Fraudes é garantir a qualidade nas operações.</p>
      <p>A transparência do trabalho realizado e de seus resultados é demonstrada por meio de informações gerenciais, viabilizando alavancar constantemente os resultados.</p>
    </div>
  </div>
</section>

{cta_band()}
'''
page("diferenciais.html", "Nossos diferenciais | Horus Group",
     "Profissionais altamente qualificados, infraestrutura moderna com alto nível de segurança e grande experiência em terceirização.",
     "group", dif)


# -------------------------------------------------------------- PREVENTION
def company_aside(logo, alt, markets):
    lis = "".join(f"<li>{m}</li>" for m in markets)
    return f'''<aside class="company-aside reveal">
      <img src="{logo}" alt="{alt}" width="250" height="101">
      <h2 class="aside-title">Mercados de atuação</h2>
      <ul class="aside-list">{lis}</ul>
    </aside>'''


prev = f'''
{page_hero("Soluções em prevenção à fraude", "Horus Prevention",
           "Gestão de risco para meios eletrônicos de pagamento, com soluções sob medida para maximizar os resultados.",
           ["Horus Prevention"])}

<section class="section">
  <div class="container split">
    <div class="prose reveal">
      <p class="lead-dark">A Horus é especializada na gestão de risco para meios eletrônicos de pagamento, com soluções sob medida para maximizar os resultados por meio de avançados processos e tecnologias de gerenciamento da carteira de clientes.</p>
      <p>A Horus elabora e desenvolve as melhores soluções para implantação de suas operações, customizando seus sistemas e processos de acordo com as necessidades de cada cliente.</p>
      <p>Disponibilizamos recursos específicos para cada cliente, tais como: instalações modernas, suporte tecnológico e soluções específicas para cada projeto, com o suporte de profissionais especializados.</p>
    </div>
    {company_aside("assets/img/logo-horus-prevention.jpg", "Horus Prevention — Soluções em prevenção à fraude",
                   ["Bancos", "Telefonia móvel e fixa", "Financeiras", "Varejo", "E-commerce", "Adquirentes", "Entre outros"])}
  </div>
</section>

{mission("Desenvolver as melhores soluções e serviços de prevenção a fraudes para o setor de meio eletrônico de pagamento, com foco em:", MISSION_PREV)}

<section class="section" id="prevencao-a-fraudes">
  <div class="container">
    {section_head("Prevenção a Fraudes", "Consultoria em prevenção a fraudes")}
    <div class="split split-top" id="consultoria">
      <div class="reveal">
        <h3 class="h-sub">Objetivos do trabalho</h3>
        {check_list(["Identificar oportunidades de melhorias no processo de prevenção à fraude em suas várias etapas, como: cadastramento do cliente, monitoramento das transações e recuperação de perdas.",
                     "Definir como e onde atuar."])}
      </div>
      <div class="reveal">
        <h3 class="h-sub">Etapas de trabalho</h3>
        <ol class="timeline">
          <li><span class="tl-num">1</span><div><h4>Diagnóstico</h4>{check_list(["Mapeamento dos fluxos operacionais e contábeis.", "Visão completa dos riscos existentes.", "Identificação das oportunidades de melhorias."])}</div></li>
          <li><span class="tl-num">2</span><div><h4>Plano de ação</h4>{check_list(["Definição de pontos de controle.", "Esboço de novos processos.", "Definição de metas e prazos.", "Criação de novos projetos."])}</div></li>
          <li><span class="tl-num">3</span><div><h4>Plano de implantação</h4>{check_list(["Suporte e acompanhamento na implantação das ações corretivas."])}</div></li>
        </ol>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt" id="servicos">
  <div class="container">
    {section_head("Serviços de prevenção à fraude", "Operação, capacitação e investigação.")}

    <article class="service-detail reveal" id="gestao-terceirizada">
      <div class="sd-head">{icon("eye")}<h3>Gestão terceirizada de análise de fraudes</h3></div>
      <div class="sd-grid">
        {check_list(["Profissionais treinados e altamente qualificados para a coordenação das equipes de detecção.",
                     "Informações gerenciais que permitem ao cliente uma análise transparente do trabalho realizado e de seus resultados.",
                     "Atividade 24 horas nos 7 dias por semana."])}
        <div class="infra-box">
          <h4>Infraestrutura com alto nível de segurança</h4>
          <ul class="mini-list">
            <li>{icon("lock")}Controle de acesso físico e lógico</li>
            <li>{icon("refresh")}Plano de contingência</li>
            <li>{icon("chart")}Capacidade para um rápido acréscimo de Posições de Análise</li>
            <li>{icon("eye")}Atividade de Monitoramento da Operação e Gestão da Qualidade</li>
          </ul>
        </div>
      </div>
    </article>

    <div class="two-col">
      <article class="service-detail reveal" id="treinamento">
        <div class="sd-head">{icon("book")}<h3>Treinamento de prevenção à fraude</h3></div>
        {check_list(["Gestão interna", "Ponto de venda", "Concessão de crédito"])}
      </article>
      <article class="service-detail reveal" id="investigacao">
        <div class="sd-head">{icon("map")}<h3>Investigação externa</h3></div>
        {check_list(["Equipes de investigação externa com pessoal especializado.",
                     "Suporte jurídico que acompanha o processo pré e pós-investigação.",
                     "Atendimento em todo o território nacional."])}
      </article>
    </div>
  </div>
</section>

{cta_band()}
'''
page("horus-prevention.html", "Horus Prevention | Prevenção a Fraudes",
     "Horus Prevention: gestão de risco para meios eletrônicos de pagamento, consultoria em prevenção a fraudes, gestão terceirizada de análise, treinamento e investigação externa.",
     "prevention", prev, "prevention")

# -------------------------------------------------------------------- RISK
RISK_ITEMS = [
    ("users", "Profissionais treinados e altamente qualificados para verificar e analisar fraudes de propostas e documentos."),
    ("shield", "Infraestrutura com alto nível de segurança."),
    ("lock", "Controle de acesso físico e lógico."),
    ("refresh", "Plano de contingência."),
    ("chart", "Capacidade para um rápido acréscimo de Posições de Análise."),
    ("eye", "Atividade de Monitoramento da Operação e Gestão da Qualidade."),
    ("report", "Informações gerenciais que permitem ao cliente uma análise transparente do trabalho realizado e de seus resultados."),
    ("clock", "Atividade 24 horas nos 7 dias da semana."),
    ("plug", "Opera com qualquer sistema."),
]
risk_items = "".join(f'<li class="reveal">{icon(i)}<p>{t}</p></li>' for i, t in RISK_ITEMS)

risk = f'''
{page_hero("Soluções em gestão de risco", "Horus Risk",
           "Gestão de risco para a concessão de crédito, com mão de obra especializada e soluções sob medida.",
           ["Horus Risk"])}

<section class="section">
  <div class="container split">
    <div class="prose reveal">
      <p class="lead-dark">A Horus Risk é especializada na gestão de risco para a concessão de crédito, com mão de obra especializada e soluções sob medida para maximizar os resultados por meio de processo.</p>
      <p>A Horus elabora e desenvolve as melhores soluções para a implantação de suas operações, customizando seus sistemas e processos de acordo com as necessidades de cada cliente.</p>
      <p>Para cada cliente disponibilizamos recursos específicos, tais como: instalações modernas, suporte tecnológico e soluções específicas para cada projeto, com o suporte de profissionais especializados.</p>
    </div>
    {company_aside("assets/img/logo-horus-risk.jpg", "Horus Risk — Soluções em gestão de risco",
                   ["Bancos", "Financeiras", "Consignado", "Veículos", "Entre outros"])}
  </div>
</section>

{mission("Desenvolver as melhores soluções e análise de propostas e de documentos na concessão de crédito de diversos segmentos, com foco em:", MISSION_RISK)}

<section class="section" id="produtos-e-servicos">
  <div class="container">
    {section_head("Produtos e Serviços", "Serviços na concessão de crédito",
                  "Gestão terceirizada de verificação e análise de fraude nas propostas de concessão de crédito.")}
    <ul class="risk-grid">{risk_items}</ul>
  </div>
</section>

{cta_band()}
'''
page("horus-risk.html", "Horus Risk | Gestão de Risco na Concessão de Crédito",
     "Horus Risk: gestão terceirizada de verificação e análise de fraude em propostas e documentos na concessão de crédito para bancos, financeiras, consignado e veículos.",
     "risk", risk, "risk")

# -------------------------------------------------------------- MULTIMÍDIA
VIDEOS = [
    ("17DlpnjiQtE", "12/04/2011", "Segurança dos Cartões de Crédito com Chip"),
    ("Kw983qtIhRw", "04/12/2009", "Fraudes e clonagens (Hoje em Dia – Record) — Parte II"),
    ("YAIy-q3MAyk", "04/12/2009", "Fraudes e clonagens (Hoje em Dia – Record) — Parte I"),
    ("zNmCQ0_bJLo", "17/08/2009", "Clonagem (SP no Ar – TV Record) — Parte II"),
    ("eHemOYG5k60", "17/08/2009", "Clonagem (SP no Ar – TV Record) — Parte I"),
    ("c8vhHbb6U2Y", "07/08/2009", "Cresce o número de cartões clonados (TV Gazeta)"),
    ("0Vjk3f2TB-E", "02/07/2009", "Quadrilha de clonagem é presa em SP — Jornal SP Record (TV Record)"),
    ("QbKpSqnWGKA", "02/07/2009", "Chupa-cabra: armadilha no caixa eletrônico — SP no Ar (TV Record)"),
    ("ydEAIJOJctI", "02/07/2009", "Reportagem sobre clonagem — Fala Brasil (TV Record)"),
]
vid_cards = "".join(
    f'''<li><button class="video-card{" is-active" if i == 0 else ""}" data-video="{v}" data-title="{t}" data-date="{d}">
      <span class="vc-thumb"><img src="https://i.ytimg.com/vi/{v}/mqdefault.jpg" alt="" width="320" height="180" loading="lazy">{icon("play", "vc-play")}</span>
      <span class="vc-meta"><time>{d}</time><strong>{t}</strong></span></button></li>'''
    for i, (v, d, t) in enumerate(VIDEOS))
v0 = VIDEOS[0]
mm = f'''
{page_hero("Multimídia", "Horus na mídia", "Reportagens e entrevistas sobre prevenção a fraudes, clonagem de cartões e segurança.", ["Multimídia"])}

<section class="section">
  <div class="container">
    {section_head("Vídeos", "Reportagens em TV")}
    <div class="video-layout">
      <div class="video-main reveal">
        <div class="video-frame" id="video-frame" data-video="{v0[0]}">
          <button class="video-poster" aria-label="Reproduzir vídeo: {v0[2]}">
            <img src="https://i.ytimg.com/vi/{v0[0]}/hqdefault.jpg" alt="" width="480" height="360">
            {icon("play", "vp-play")}
          </button>
        </div>
        <p class="video-caption"><time id="video-date">{v0[1]}</time> <strong id="video-title">{v0[2]}</strong></p>
      </div>
      <ul class="video-list reveal">{vid_cards}</ul>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    {section_head("Áudio", "Entrevistas em rádio")}
    <div class="audio-grid">
      <article class="audio-card reveal">
        {icon("mic")}
        <div>
          <h3>Entrevista de Eduardo Daghum, presidente da Horus, à Rádio BandNews FM</h3>
          <p class="muted">26/04/2012 · por BandNews FM</p>
          <audio controls preload="none"><source src="assets/audio/entrevista-eduardo-daghum-2012.mp3" type="audio/mpeg">Seu navegador não suporta o player de MP3.</audio>
        </div>
      </article>
      <article class="audio-card reveal">
        {icon("mic")}
        <div>
          <h3>Rádio Record — Segurança total na internet</h3>
          <p class="muted">Rádio Record</p>
          <audio controls preload="none"><source src="assets/audio/radio-record-seguranca-internet.mp3" type="audio/mpeg">Seu navegador não suporta o player de MP3.</audio>
        </div>
      </article>
    </div>
  </div>
</section>

{cta_band()}
'''
page("multimidia.html", "Multimídia | Horus Group",
     "Reportagens em TV e entrevistas em rádio com a Horus sobre prevenção a fraudes, clonagem de cartões e segurança.",
     "multimidia", mm)

# ----------------------------------------------------------------- CONTATO
ct = f'''
{page_hero("Contato", "Fale com a Horus", "Atendimento por telefone, WhatsApp e e-mail.", ["Contato"])}

<section class="section">
  <div class="container">
    <div class="channel-grid">
      <article class="channel reveal">
        {icon("chat")}
        <p class="channel-label">Telefone e WhatsApp</p>
        <a class="channel-value" href="{TEL}">{PHONE}</a>
        <p class="muted">Fale com nossa equipe por ligação ou mensagem.</p>
        <div class="channel-actions">
          <a href="{WHATSAPP}" class="btn btn-primary" target="_blank" rel="noopener">{icon("chat")} Conversar no WhatsApp</a>
          <a href="{TEL}" class="btn btn-secondary">{icon("phone")} Ligar</a>
        </div>
      </article>
      <article class="channel reveal">
        {icon("mail")}
        <p class="channel-label">E-mail</p>
        <a class="channel-value" href="mailto:{EMAIL}">{EMAIL}</a>
        <p class="muted">Envie sua mensagem e nossa equipe retornará o contato.</p>
        <div class="channel-actions">
          <a href="mailto:{EMAIL}" class="btn btn-primary">{icon("mail")} Enviar e-mail</a>
        </div>
      </article>
      <article class="channel channel-dark reveal">
        {icon("briefcase")}
        <p class="channel-label">Trabalhe conosco</p>
        <a class="channel-value" href="mailto:rh@horusgrp.com.br?subject=Curr%C3%ADculo">rh@horusgrp.com.br</a>
        <p>Para fazer parte de nossa equipe, basta enviar seu currículo para o e&#8209;mail acima.</p>
        <div class="channel-actions">
          <a href="mailto:rh@horusgrp.com.br?subject=Curr%C3%ADculo" class="btn btn-light">{icon("mail")} Enviar currículo</a>
        </div>
      </article>
    </div>
  </div>
</section>
'''
page("contato.html", "Contato | Horus Group",
     "Entre em contato com a Horus Group: +55 (11) 4858.5773 (telefone e WhatsApp) · horus@horusgrp.com.br. Trabalhe conosco: rh@horusgrp.com.br.",
     "contato", ct)

print("ok")
