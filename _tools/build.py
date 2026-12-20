#!/usr/bin/env python3
"""Generuje strony HTML serwisu Serwis z Sercem.

Wspólny nagłówek, stopka i dane firmy są tutaj w jednym miejscu.
Po zmianie uruchom:  python3 _tools/build.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# --preview KATALOG: kopia do podglądu, linki z jawnym index.html
PREVIEW = "--preview" in sys.argv
if PREVIEW:
    ROOT = sys.argv[sys.argv.index("--preview") + 1]
SITE = "https://www.serwiszsercem.pl"
PHONE = "+48 500 450 121"
PHONE_RAW = "+48500450121"
WA = "https://wa.me/48500450121"
TG = "https://t.me/Serwiszsercem"
FB = "https://www.facebook.com/share/1AQjcumZ3G/"
IG = "https://www.instagram.com/serwis_z_sercem"
EMAIL = "serwiszsercem@gmail.com"
STREET = "Fabryczna 10/B7"
POSTAL = "53-609"
CITY = "Wrocław"
MAPS = "https://maps.app.goo.gl/ijS3xtDMVVvyEhdz9"  # profil firmy w Google Maps

# Opinie klientów z Google – wpisywane ręcznie (tylko prawdziwe opinie!).
# Format: ("Imię", liczba gwiazdek 1-5, "Treść opinii"),
REVIEWS = [
    ("Piotr C.", 5, "Pełen profesjonalizm, rzetelność i świetne podejście do klienta. Usterka została szybko zdiagnozowana i sprawnie usunięta, bez naciągania na zbędne koszty. Wszystko dokładnie wyjaśnione przed naprawą, auto odebrane na czas i w pełni sprawne. Zdecydowanie polecam i na pewno wrócę!"),
    ("Krzysztof M.", 5, "Fantastyczny warsztat i profesjonalna obsługa. Pomogli nam w podbramkowej sytuacji, kiedy byliśmy na urlopie 500 km od domu. Wykazali się ogromną empatią i profesjonalizmem. Właściwi ludzie na właściwym miejscu. Bardzo polecamy ten warsztat i pozdrawiamy całą ekipę!"),
    ("Mateusz R.", 5, "Pełen profesjonalizm, świetny kontakt i terminowość. Wszystko dokładnie wytłumaczone, usterka usunięta sprawnie i bez zbędnego przeciągania. Bardzo doceniam uczciwe podejście do wyceny i dbałość o detale. Zdecydowanie 5/5!"),
    ("Mini Mikki", 5, "Trafiłam tu przypadkowo, bo musiałam pilnie wymienić olej. Zaskoczyło mnie, że mogłam przyjechać od razu! Wszystko sprawnie, szybko i na temat. Ostateczna cena była nawet niższa niż zapowiedź. Na pewno wrócę, polecam za uczciwe podejście i świetną obsługę!"),
    ("Kris J.", 5, "Warsztat zapewnia niespotykaną i autentyczną chęć pomocy w rozwiązaniu wszelkich problemów z samochodem. Panowie znają się na swojej pracy, są terminowi i mają sensowne ceny. Następnym razem też do nich pojadę."),
    ("Michał P.", 5, "Fajny warsztat, chłopaki szybko ogarnęli mojego Nissana. I co jest fajne, naprawiają karoserię. Wszystko w jednym miejscu, polecam."),
    ("Gosia G.", 5, "Z całego serca polecam! Pełen profesjonalizm i dobre podejście do klienta."),
    ("Michał P.", 5, "Gorąco polecam. Super fachowcy, krótkie terminy i przystępne ceny! Jestem zadowolony ze współpracy."),
    ("Artem", 5, "Profesjonaliści! Obsługa klienta na najwyższym poziomie. Jeśli zastanawiasz się między tą a innymi stacjami, wybierz tę."),
    ("Dawid", 5, "Bardzo dobry i szybki serwis auta, dziękuję za miłą obsługę."),
]
REVIEWS_VISIBLE = 6  # ile opinii widać od razu, reszta pod przyciskiem "Pokaż więcej"
# Link do profilu firmy w Google Maps (przyciski "Zobacz wszystkie opinie" i "Wystaw opinię").
GOOGLE_PROFILE = "https://maps.app.goo.gl/ijS3xtDMVVvyEhdz9"
GOOGLE_REVIEW = ""  # bezpośredni link do formularza opinii (z Profilu Firmy w Google); jeśli pusty, prowadzi do GOOGLE_PROFILE

ICONS = {
    "phone": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.7-.4z"/></svg>',
    "telegram": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.9 4.3 18.8 19c-.2 1-.8 1.3-1.7.8l-4.6-3.4-2.2 2.1c-.2.2-.5.4-1 .4l.3-4.7 8.6-7.8c.4-.3-.1-.5-.6-.2L7 12.9l-4.5-1.4c-1-.3-1-1 .2-1.5L20.6 3c.8-.3 1.6.2 1.3 1.3z"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8V6.5c0-.7.2-1.2 1.3-1.2H17V2.2A23 23 0 0 0 14.5 2C12 2 10.4 3.5 10.4 6.2V8H7.6v3.3h2.8V22H14V11.3h2.8l.4-3.3H14z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.2 5.6a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM21.9 7.8c-.1-1.6-.4-3-1.6-4.1-1.2-1.2-2.6-1.5-4.1-1.6-1.6-.1-6.5-.1-8.1 0-1.6.1-3 .4-4.1 1.6C2.8 4.8 2.5 6.2 2.4 7.8c-.1 1.6-.1 6.5 0 8.1.1 1.6.4 3 1.6 4.1 1.2 1.2 2.6 1.5 4.1 1.6 1.6.1 6.5.1 8.1 0 1.6-.1 3-.4 4.1-1.6 1.2-1.2 1.5-2.6 1.6-4.1.1-1.6.1-6.5 0-8.1zm-2.1 9.9a3.3 3.3 0 0 1-1.9 1.9c-1.3.5-4.3.4-5.7.4s-4.4.1-5.7-.4a3.3 3.3 0 0 1-1.9-1.9c-.5-1.3-.4-4.3-.4-5.7s-.1-4.4.4-5.7A3.3 3.3 0 0 1 6.5 4.4c1.3-.5 4.3-.4 5.7-.4s4.4-.1 5.7.4a3.3 3.3 0 0 1 1.9 1.9c.5 1.3.4 4.3.4 5.7s.1 4.4-.4 5.7z"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "eye": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "wrench": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s7-6.3 7-12a7 7 0 1 0-14 0c0 5.7 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg>',
    "car": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 17H3v-5l2-5h14l2 5v5h-2"/><circle cx="7.5" cy="17" r="2"/><circle cx="16.5" cy="17" r="2"/><path d="M3 12h18"/></svg>',
    "calendar": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
    "user": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>',
}

NAV = [
    ("index", "", "Home"),
    ("uslugi", "uslugi/", "Usługi"),
    ("dla-firm", "dla-firm/", "Dla Firm"),
    ("o-nas", "o-nas/", "O nas"),
    ("kontakt", "kontakt/", "Kontakt"),
]

BUSINESS = {
    "@type": "AutoRepair",
    "@id": SITE + "/#warsztat",
    "name": "Serwis z Sercem",
    "legalName": "Serwis Z Sercem Sp. z o.o.",
    "description": "Warsztat samochodowy we Wrocławiu: serwis okresowy, wymiana oleju, naprawa hamulców i zawieszenia, mechanika silnikowa, diagnostyka auta przed zakupem.",
    "url": SITE + "/",
    "telephone": PHONE_RAW,
    "email": EMAIL,
    "image": SITE + "/img/og-serwis-z-sercem.jpg",
    "logo": SITE + "/img/logo-serwis-z-sercem.png",
    "priceRange": "$$",
    "taxID": "8971974631",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": STREET,
        "postalCode": POSTAL,
        "addressLocality": CITY,
        "addressRegion": "dolnośląskie",
        "addressCountry": "PL",
    },
    "areaServed": {"@type": "City", "name": "Wrocław"},
    "openingHoursSpecification": [{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
        "opens": "08:00",
        "closes": "17:00",
    }],
    "hasMap": MAPS,
    "sameAs": [FB, IG, MAPS],
}


def img(r, name, alt, cls="", sizes="(max-width: 760px) 100vw, 50vw", lazy=True, w=None, h=None):
    """Obrazek WebP z wersją mniejszą dla telefonów."""
    base = f"{r}img/galeria/{name}"
    attrs = f'src="{base}.webp" srcset="{base}-640.webp 640w, {base}.webp 1400w" sizes="{sizes}" alt="{alt}"'
    if cls:
        attrs += f' class="{cls}"'
    if w and h:
        attrs += f' width="{w}" height="{h}"'
    attrs += ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f"<img {attrs}>"


def btns(r, light=True):
    ghost = "btn--ghost" if light else "btn--outline"
    return f'''<div class="btn-row">
          <a class="btn btn--red" href="tel:{PHONE_RAW}">{ICONS["phone"]} Umów wizytę</a>
          <a class="btn {ghost}" href="{WA}" target="_blank" rel="noopener">{ICONS["whatsapp"]} WhatsApp</a>
          <a class="btn {ghost}" href="{TG}" target="_blank" rel="noopener">{ICONS["telegram"]} Telegram</a>
        </div>'''


def header(r, active):
    items = []
    for key, href, label in NAV:
        cur = ' aria-current="page"' if key == active else ""
        items.append(f'<li><a href="{r}{href}"{cur}>{label}</a></li>')
    return f'''<a class="skip-link" href="#tresc">Przejdź do treści</a>
<header class="site-header">
  <div class="container">
    <a class="logo" href="{r}" aria-label="Serwis z Sercem – strona główna">
      <img src="{r}img/logo-serwis-z-sercem.png" alt="Serwis z Sercem – warsztat samochodowy Wrocław" width="150" height="55">
    </a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false" aria-controls="nav">{ICONS["menu"]}</button>
    <nav class="nav" id="nav" aria-label="Główna nawigacja">
      <ul>
        {"".join(items)}
        <li><a class="btn btn--red" href="tel:{PHONE_RAW}">{ICONS["phone"]} {PHONE}</a></li>
      </ul>
    </nav>
  </div>
</header>'''


def footer(r):
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <img src="{r}img/logo-serwis-z-sercem.png" alt="Serwis z Sercem" width="170" height="63" loading="lazy">
        <p>Naprawiamy auta z głową, traktujemy ludzi z sercem.</p>
        <div class="social">
          <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook Serwis z Sercem">{ICONS["facebook"]}</a>
          <a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram Serwis z Sercem">{ICONS["instagram"]}</a>
        </div>
      </div>
      <div>
        <h2>Strony</h2>
        <ul>
          <li><a href="{r}">Strona główna</a></li>
          <li><a href="{r}uslugi/">Usługi</a></li>
          <li><a href="{r}dla-firm/">Dla Firm</a></li>
          <li><a href="{r}o-nas/">O nas</a></li>
          <li><a href="{r}kontakt/">Kontakt</a></li>
        </ul>
      </div>
      <div>
        <h2>Kontakt</h2>
        <ul>
          <li><a href="tel:{PHONE_RAW}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{MAPS}" target="_blank" rel="noopener">{STREET}, {POSTAL} {CITY}</a></li>
        </ul>
      </div>
      <div>
        <h2>Godziny otwarcia</h2>
        <ul>
          <li>Poniedziałek–Piątek: <span style="white-space:nowrap">8:00–17:00</span></li>
          <li>Sobota: po uzgodnieniu</li>
          <li>Niedziela: nieczynne</li>
        </ul>
      </div>
      <div>
        <h2>Dane firmy</h2>
        <ul>
          <li>Serwis Z Sercem Sp. z o.o.</li>
          <li>NIP 8971974631</li>
          <li>KRS 0001249107</li>
          <li>REGON 545051886</li>
          <li>© <span id="year">2026</span> Serwis z Sercem</li>
        </ul>
      </div>
    </div>
  </div>
</footer>
<a class="float-call" href="tel:{PHONE_RAW}" aria-label="Zadzwoń: {PHONE}">{ICONS["phone"]}</a>
<script src="{r}js/main.js" defer></script>'''


def page(path, active, title, desc, body, schema=None, crumbs=None):
    depth = path.count("/")
    r = "../" * depth
    url = SITE + "/" + (path[:-len("index.html")] if path.endswith("index.html") else path)
    graph = [BUSINESS]
    if crumbs:
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + u}
                for i, (n, u) in enumerate([("Strona główna", "")] + crumbs)
            ],
        })
    if schema:
        graph.extend(schema)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    html = f'''<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1f3142">
<meta property="og:type" content="website">
<meta property="og:locale" content="pl_PL">
<meta property="og:site_name" content="Serwis z Sercem">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/og-serwis-z-sercem.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{r}img/favicon.png">
<link rel="stylesheet" href="{r}css/style.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
{header(r, active)}
<main id="tresc">
{body(r)}
</main>
{footer(r)}
</body>
</html>
'''
    if PREVIEW:
        import re as _re
        html = _re.sub(r'href="((?:\.\./)*)((?:uslugi|dla-firm|o-nas|kontakt)/)?(#[^"]*)?"',
                       lambda m: f'href="{m.group(1)}{m.group(2) or ""}index.html{m.group(3) or ""}"' if (m.group(2) or m.group(1) or m.group(0) == 'href=""') else m.group(0), html)
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("zapisano", path)


def booking_form(r, firma=False):
    if firma:
        extra = '''<div><label for="firma">Nazwa firmy <span class="req">*</span></label><input id="firma" name="firma" required autocomplete="organization"></div>
        <div><label for="flota">Liczba samochodów we flocie</label><input id="flota" name="flota" inputmode="numeric" placeholder="np. 5"></div>'''
        title = "Zapytaj o warunki współpracy"
        opis = "Czego potrzebujecie? (np. przeglądy floty, naprawy, stała obsługa) <span class=\"req\">*</span>"
        kind = "firma"
    else:
        extra = '''<div><label for="auto">Marka i model auta <span class="req">*</span></label><input id="auto" name="auto" required placeholder="np. Volkswagen Passat 2015"></div>
        <div><label for="naped">Rodzaj napędu <span class="req">*</span></label>
          <select id="naped" name="naped" required>
            <option value="">Wybierz…</option>
            <option>Benzyna</option><option>Benzyna + LPG</option><option>Diesel</option><option>Hybryda</option><option>Elektryczny (EV)</option>
          </select></div>'''
        title = "Umów się na bezstresową wizytę"
        opis = "Opis zgłoszenia (co się dzieje z autem?)"
        kind = "wizyta"
    return f'''<form class="form" data-booking="{kind}">
        <h2>{title}</h2>
        <div><label for="imie">Imię <span class="req">*</span></label><input id="imie" name="imie" required autocomplete="given-name"></div>
        <div><label for="telefon">Numer telefonu <span class="req">*</span></label><input id="telefon" name="telefon" type="tel" required autocomplete="tel"></div>
        <div class="full"><label for="email">E-mail <span class="req">*</span></label><input id="email" name="email" type="email" required autocomplete="email"></div>
        {extra}
        <div class="full"><label for="opis">{opis}</label><textarea id="opis" name="opis"{" required" if firma else ""}></textarea></div>
        <label class="consent full"><input type="checkbox" required> Wyrażam zgodę na przetwarzanie moich danych osobowych przez Serwis Z Sercem Sp. z o.o. w celu obsługi zgłoszenia.</label>
        <div class="full btn-row">
          <button class="btn btn--red" type="submit" value="whatsapp">{ICONS["whatsapp"]} Wyślij przez WhatsApp</button>
          <button class="btn btn--outline" type="submit" value="email">{ICONS["mail"]} Wyślij e-mailem</button>
        </div>
        <p class="note full"><span class="req">*</span> pole obowiązkowe. Odezwiemy się najszybciej, jak to możliwe. Wolisz porozmawiać? Zadzwoń: <a href="tel:{PHONE_RAW}">{PHONE}</a></p>
      </form>'''


def contact_block(r, light=False):
    return f'''<div class="contact-box">
          <div class="contact-item"><span class="feature__icon">{ICONS["pin"]}</span><div><strong>Adres</strong><a href="{MAPS}" target="_blank" rel="noopener">{STREET}, {POSTAL} {CITY}</a></div></div>
          <div class="contact-item"><span class="feature__icon">{ICONS["phone"]}</span><div><strong>Telefon</strong><a href="tel:{PHONE_RAW}">{PHONE}</a></div></div>
          <div class="contact-item"><span class="feature__icon">{ICONS["mail"]}</span><div><strong>E-mail</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
          <div class="contact-item"><span class="feature__icon">{ICONS["clock"]}</span><div><strong>Godziny otwarcia</strong>
            <table class="hours"><tbody>
              <tr><td>Poniedziałek–Piątek</td><td>8:00–17:00</td></tr>
              <tr><td>Sobota</td><td>po uzgodnieniu</td></tr>
              <tr><td>Niedziela</td><td>nieczynne</td></tr>
            </tbody></table></div></div>
        </div>'''


MAP_IFRAME = '<iframe class="map" title="Mapa dojazdu – Serwis z Sercem, Fabryczna 10, Wrocław" src="https://www.google.com/maps?q=Fabryczna+10,+53-609+Wroc%C5%82aw&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>'


def location_section(r):
    return f'''<section class="section" id="dojazd" aria-labelledby="dojazd-h">
  <div class="container grid grid--2">
    <div>
      <h2 id="dojazd-h">Tu znajdziesz Serwis z Sercem</h2>
      {contact_block(r)}
    </div>
    {MAP_IFRAME}
  </div>
</section>'''


def form_section(r, firma=False):
    return f'''<section class="section section--blue" id="rezerwacja" aria-label="Formularz kontaktowy">
  <div class="container grid grid--2">
    <div>
      <h2>{"Porozmawiajmy o obsłudze Waszej floty" if firma else "Nie oszczędzamy na bezpieczeństwie Twoim i Twoich bliskich"}</h2>
      <p class="lead">{"Masz pytania odnośnie współpracy? Skontaktuj się z nami, wszystko wyjaśnimy i zaproponujemy najlepsze warunki." if firma else "Stosujemy certyfikowane części w rozsądnych cenach. Nie proponujemy zbędnych usług, ale zawsze powiemy, co zagraża Twojemu bezpieczeństwu na drodze."}</p>
      <ul class="checklist">
        <li>Wycena przed rozpoczęciem pracy</li>
        <li>Telefon i akceptacja kosztów przed każdą naprawą</li>
        <li>Pokazujemy stare części po wymianie</li>
      </ul>
    </div>
    {booking_form(r, firma)}
  </div>
</section>'''


# ---------------------------------------------------------------- HOME
def home(r):
    return f'''<section class="hero">
  {img(r, "samochod-na-podnosniku-wroclaw", "", "hero__bg", "100vw", lazy=False)}
  <div class="container">
    <h1>Serwis z Sercem<span class="h1-sub">Warsztat samochodowy we Wrocławiu, któremu zaufasz</span></h1>
    <p>Naprawiamy auta z głową, traktujemy ludzi z sercem. Zanim zaczniemy pracę, dzwonimy i ustalamy z Tobą koszt. Bez niespodzianek na fakturze.</p>
    {btns(r)}
    <ul class="hero-badges">
      <li>Wycena przed naprawą</li>
      <li>Certyfikowane części</li>
      <li>Fabryczna 10, Wrocław</li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="uslugi-h">
  <div class="container">
    <div class="center">
      <h2 id="uslugi-h">Nasze usługi</h2>
      <p class="lead">Szanujemy Twój czas i Twoje pieniądze. Koszt naprawy zależy od marki, stanu auta i złożoności pracy. Zanim cokolwiek zrobimy, nasz doradca przedstawi Ci wycenę.</p>
    </div>
    <div class="grid grid--3" style="margin-top:2.5rem">
      <article class="card">
        {img(r, "wymiana-filtra-kabinowego", "Wymiana filtrów podczas serwisu okresowego – stary i nowy filtr w warsztacie Serwis z Sercem", "card__img", "(max-width: 760px) 100vw, 33vw")}
        <div class="card__body">
          <h3>Serwis okresowy, przegląd i oleje</h3>
          <ul>
            <li>Wymiana oleju i filtrów</li>
            <li>Wymiana i kontrola płynów eksploatacyjnych</li>
            <li>Pełna kontrola stanu technicznego</li>
          </ul>
          {price_line(r, "Wymiana oleju i filtra")}
          <a class="btn btn--outline" href="{r}uslugi/#serwis-okresowy">Szczegóły</a>
        </div>
      </article>
      <article class="card">
        {img(r, "regeneracja-zacisku-hamulcowego", "Wyregenerowany czerwony zacisk hamulcowy z nową tarczą – naprawa hamulców Wrocław", "card__img", "(max-width: 760px) 100vw, 33vw")}
        <div class="card__body">
          <h3>Diagnostyka i naprawa zawieszenia oraz hamulców</h3>
          <ul>
            <li>Komputerowa i mechaniczna diagnoza stuków i luzów</li>
            <li>Tarcze, klocki, zaciski hamulcowe</li>
            <li>Geometria i serwis zawieszenia</li>
          </ul>
          {price_line(r, "Wymiana klocków hamulcowych", label="Wymiana klocków")}
          <a class="btn btn--outline" href="{r}uslugi/#hamulce">Szczegóły</a>
        </div>
      </article>
      <article class="card">
        {img(r, "diagnostyka-komory-silnika", "Komora silnika podczas diagnostyki samochodu przed zakupem", "card__img", "(max-width: 760px) 100vw, 33vw")}
        <div class="card__body">
          <h3>Sprawdzenie auta przed zakupem</h3>
          <ul>
            <li>Komputerowa diagnostyka silnika i elektroniki</li>
            <li>Ocena zawieszenia i podwozia na podnośniku</li>
            <li>Pomiar grubości lakieru, wykrywanie szkód powypadkowych</li>
          </ul>
          {price_line(r, "Przegląd przed zakupem")}
          <a class="btn btn--outline" href="{r}uslugi/#przed-zakupem">Szczegóły</a>
        </div>
      </article>
    </div>
    <p class="center" style="margin-top:2.5rem"><a class="btn btn--red" href="{r}uslugi/">Zobacz wszystkie usługi</a></p>
  </div>
</section>

<section class="section section--soft" aria-labelledby="dlaczego-h">
  <div class="container">
    <div class="center">
      <h2 id="dlaczego-h">Dlaczego Serwis z Sercem?</h2>
      <p class="lead">Stawiamy na pełną przejrzystość. Przed rozpoczęciem jakichkolwiek prac dzwonimy do Ciebie i ustalamy koszt.</p>
    </div>
    <div class="grid grid--4" style="margin-top:2.5rem">
      <div class="feature"><span class="feature__icon">{ICONS["eye"]}</span><h3>100% transparentności</h3><p>Żadnych niespodzianek na fakturze. Wiesz, za co płacisz, zanim zaczniemy pracę.</p></div>
      <div class="feature"><span class="feature__icon">{ICONS["shield"]}</span><h3>Bezpieczeństwo i uczciwość</h3><p>Nie wymyślamy usterek. Po wymianie pokazujemy Ci stare części.</p></div>
      <div class="feature"><span class="feature__icon">{ICONS["wrench"]}</span><h3>Kompleksowa obsługa</h3><p>Od wymiany oleju aż po wymianę silnika. Wszystko w jednym miejscu.</p></div>
      <div class="feature"><span class="feature__icon">{ICONS["chat"]}</span><h3>Jasna komunikacja</h3><p>Tłumaczymy po ludzku, co się dzieje z autem, i proponujemy części na różny budżet.</p></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="jak-h">
  <div class="container">
    <div class="center">
      <h2 id="jak-h">Wiesz, co się dzieje z Twoim autem<span class="h2-sub">Od diagnozy do odbioru</span></h2>
    </div>
    <ol class="steps">
      <li><h3>Zgłoszenie</h3><p>Zadzwoń, napisz na WhatsApp lub Telegram albo wypełnij formularz.</p></li>
      <li><h3>Diagnoza</h3><p>Sprawdzamy auto i szukamy prawdziwej przyczyny usterki.</p></li>
      <li><h3>Wycena i akceptacja</h3><p>Dzwonimy, wyjaśniamy problem i podajemy koszt. Bez Twojej zgody nic nie robimy.</p></li>
      <li><h3>Naprawa i odbiór</h3><p>Naprawiamy, pokazujemy wymienione części i oddajemy sprawne auto.</p></li>
    </ol>
  </div>
</section>

<section class="section section--soft" aria-labelledby="realizacje-h">
  <div class="container">
    <div class="center">
      <h2 id="realizacje-h">Zobacz, jak pracujemy</h2>
    </div>
    <div class="gallery gallery--4" style="margin-top:2rem">
      <figure>{img(r, "wymiana-lancucha-rozrzadu", "Wymiana łańcucha rozrządu – głowica silnika z wałkami rozrządu", sizes="(max-width: 760px) 50vw, 25vw")}</figure>
      <figure>{img(r, "nowe-klocki-i-tarcza-hamulcowa", "Nowe klocki i tarcza hamulcowa zamontowane w zacisku", sizes="(max-width: 760px) 50vw, 25vw")}</figure>
      <figure>{img(r, "silnik-alfa-romeo-v6", "Silnik Alfa Romeo V6 podczas serwisu w warsztacie we Wrocławiu", sizes="(max-width: 760px) 50vw, 25vw")}</figure>
      <figure>{img(r, "naprawa-pokolizyjna-blotnik", "Drobna naprawa pokolizyjna – błotnik przygotowany do lakierowania", sizes="(max-width: 760px) 50vw, 25vw")}</figure>
    </div>
    <p class="center" style="margin-top:2rem"><a class="btn btn--outline" href="{r}o-nas/#galeria">Cała galeria</a></p>
  </div>
</section>

{location_section(r)}
{form_section(r)}

{reviews_section(r)}

<section class="section" aria-labelledby="faq-h">
  <div class="container">
    <div class="center"><h2 id="faq-h">Najczęstsze pytania</h2></div>
    <div class="faq">
      {"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)}
    </div>
  </div>
</section>'''


def reviews_section(r):
    """Blok "Opinie klientów". Pokazuje się tylko, gdy lista REVIEWS nie jest pusta."""
    if not REVIEWS:
        return ""
    from html import escape

    def card(name, stars, text):
        stars = max(1, min(5, int(stars)))
        return f'''<figure class="review">
        <div class="review__stars" aria-label="Ocena: {stars} na 5">{"★" * stars}<span>{"★" * (5 - stars)}</span></div>
        <blockquote><p>{escape(text)}</p></blockquote>
        <figcaption><strong>{escape(name)}</strong> · Opinia z Google</figcaption>
      </figure>'''

    cards = "".join(card(*x) for x in REVIEWS)
    more = '<p class="center"><button class="btn btn--outline reviews-toggle" type="button" aria-controls="opinie-lista" aria-expanded="false">Pokaż więcej opinii</button></p>' if len(REVIEWS) > REVIEWS_VISIBLE else ""
    avg = sum(int(x[1]) for x in REVIEWS) / len(REVIEWS)
    avg_txt = f"{avg:.1f}".replace(".", ",")
    links = []
    if GOOGLE_PROFILE:
        links.append(f'<a class="btn btn--red" href="{GOOGLE_PROFILE}" target="_blank" rel="noopener">Zobacz wszystkie opinie w Google</a>')
    if GOOGLE_REVIEW or GOOGLE_PROFILE:
        links.append(f'<a class="btn btn--outline" href="{GOOGLE_REVIEW or GOOGLE_PROFILE}" target="_blank" rel="noopener">Wystaw opinię</a>')
    btns_html = f'<div class="reviews-buttons">{"".join(links)}</div>' if links else ""
    return f'''<section class="section" aria-labelledby="opinie-h">
  <div class="container">
    <div class="center">
      <h2 id="opinie-h">Opinie klientów</h2>
      <p class="rating"><span class="review__stars" aria-hidden="true">★★★★★</span> <strong>{avg_txt}</strong> / 5 · średnia ocena w Google</p>
    </div>
    <div class="reviews" id="opinie-lista" style="--visible:{REVIEWS_VISIBLE}">
      {cards}
    </div>
    {more}
    <div class="center">{btns_html}</div>
  </div>
</section>'''


FAQ = [
    ("Czy przed naprawą poznam jej koszt?", "Tak. Po diagnozie dzwonimy do Ciebie, wyjaśniamy, co trzeba zrobić, i podajemy koszt. Pracę zaczynamy dopiero po Twojej akceptacji."),
    ("Jak umówić wizytę w warsztacie?", f"Najszybciej telefonicznie pod numerem {PHONE}, przez WhatsApp lub Telegram. Możesz też wypełnić formularz na stronie."),
    ("Czy mogę zobaczyć wymienione części?", "Oczywiście. Po wymianie pokazujemy stare części, żebyś wiedział, co i dlaczego zostało wymienione."),
    ("Czy sprawdzacie samochody przed zakupem?", "Tak. Robimy komputerową diagnostykę silnika i elektroniki, sprawdzamy zawieszenie i podwozie na podnośniku oraz mierzymy grubość lakieru."),
    ("Czy pracujecie w soboty?", "Od poniedziałku do piątku pracujemy w godzinach 8:00–17:00. Wizytę w sobotę można umówić po wcześniejszym uzgodnieniu."),
    ("Gdzie znajduje się warsztat?", f"Warsztat Serwis z Sercem znajduje się przy ul. {STREET}, {POSTAL} {CITY}."),
]

FAQ_SCHEMA = [{
    "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ],
}]

# ---------------------------------------------------------------- USŁUGI
SERVICES = [
    ("mechanika", "Mechanika silnikowa", "Diagnostyka i kompleksowa naprawa silnika oraz jego osprzętu.",
     ["Diagnostyka i naprawa silnika", "Wymiana paska i łańcucha rozrządu", "Naprawa bloku silnika", "Wymiana panewek"],
     "wymiana-lancucha-rozrzadu", "Wymiana łańcucha rozrządu w silniku – mechanika silnikowa Wrocław"),
    ("hamulce", "Serwis hamulców", "Skuteczne hamulce to podstawa bezpieczeństwa. Sprawdzamy cały układ i wymieniamy tylko to, co naprawdę trzeba.",
     ["Diagnostyka i naprawa układu hamulcowego", "Wymiana klocków i tarcz hamulcowych", "Wymiana przewodów hamulcowych", "Regeneracja zacisków hamulcowych"],
     "nowe-klocki-i-tarcza-hamulcowa", "Nowa tarcza i klocki hamulcowe po wymianie w warsztacie Serwis z Sercem"),
    ("zawieszenie", "Układ zawieszenia", "Stuki, luzy, ściąganie auta na bok? Znajdziemy przyczynę i naprawimy zawieszenie.",
     ["Diagnostyka i naprawa zawieszenia", "Wymiana wahaczy i amortyzatorów", "Wymiana (wciskanie) tulei", "Wymiana łożysk kół"],
     "honda-civic-naprawa-zawieszenia", "Honda Civic bez przednich kół podczas naprawy zawieszenia"),
    ("serwis-okresowy", "Przegląd i serwis okresowy", "Regularny serwis to mniej awarii i dłuższe życie auta.",
     ["Kontrola wizualna stanu auta", "Wymiana oleju i filtrów", "Kontrola i wymiana płynów eksploatacyjnych", "Kontrola stanu opon"],
     "wymiana-filtra-kabinowego", "Wymiana filtrów podczas serwisu okresowego – stary i nowy filtr"),
    ("przed-zakupem", "Diagnostyka auta przed zakupem", "Kupujesz używane auto? Sprawdzimy je, zanim zapłacisz.",
     ["Kompleksowa kontrola przed zakupem", "Komputerowa diagnostyka silnika i elektroniki", "Diagnostyka zawieszenia na podnośniku", "Pomiar grubości powłoki lakierniczej", "Sprawdzenie pracy silnika"],
     "diagnostyka-komory-silnika", "Komora silnika podczas diagnostyki auta przed zakupem"),
    ("pokolizyjne", "Drobne naprawy pokolizyjne", "Usuwamy niewielkie uszkodzenia nadwozia po stłuczkach.",
     ["Naprawa drobnych uszkodzeń nadwozia", "Naprawa zderzaków i obudów reflektorów", "Lakierowanie punktowe", "Spasowanie elementów karoserii"],
     "naprawa-pokolizyjna-blotnik", "Błotnik przygotowany do lakierowania – drobne naprawy pokolizyjne Wrocław"),
    ("antykorozja", "Zabezpieczenie antykorozyjne", "Chronimy podwozie przed rdzą i przedłużamy życie karoserii.",
     ["Antykorozyjna powłoka podwozia", "Przedłużenie żywotności nadwozia", "Demontaż elementów wydechu i zawieszenia", "Usuwanie ognisk rdzy i zabezpieczanie korozji"],
     "wymiana-sprzegla", "Podwozie samochodu podczas prac warsztatowych"),
    ("kosmetyka", "Kosmetyka samochodowa", "Odświeżamy wygląd Twojego auta.",
     ["Polerowanie lakieru", "Regeneracja reflektorów", "Zaprawki lakiernicze", "Usuwanie rys"],
     "bmw-po-naprawie", "Czarne BMW z odświeżonym lakierem i reflektorami"),
    ("detailing", "Detailing wnętrza", "Czyste i świeże wnętrze, jak po wyjeździe z salonu.",
     ["Odkurzanie wnętrza", "Pranie foteli i podłogi", "Punktowe usuwanie plam", "Ozonowanie i odgrzybianie klimatyzacji"],
     "serwis-klimatyzacji-wroclaw", "Czerwone auto podłączone do stacji klimatyzacji – ozonowanie i odgrzybianie klimatyzacji"),
]

# Cennik (z profilu w Google Maps, za zgodą właściciela).
# Format: ("Nazwa usługi", cena w zł, True jeśli "od")
PRICES = [
    ("Serwis i diagnostyka", [
        ("Wymiana oleju i filtra", 100, False),
        ("Diagnostyka komputerowa", 100, False),
        ("Diagnostyka zawieszenia", 100, False),
        ("Endoskopia silnika", 200, True),
        ("Przegląd przed zakupem", 300, False),
    ]),
    ("Hamulce i zawieszenie", [
        ("Wymiana klocków hamulcowych", 150, True),
        ("Wymiana klocków i tarcz hamulcowych", 200, True),
        ("Wymiana amortyzatora", 200, True),
    ]),
    ("Silnik i napęd", [
        ("Wymiana oleju w skrzyni automatycznej", 350, True),
        ("Wymiana paska rozrządu", 600, False),
        ("Wymiana sprzęgła", 600, True),
        ("Wymiana turbosprężarki", 600, True),
        ("Wymiana skrzyni biegów", 650, True),
        ("Wymiana łańcucha rozrządu", 1000, True),
        ("Wymiana silnika", 2000, True),
    ]),
]
PRICE_NOTE = "Ceny orientacyjne. Ostateczny koszt zależy od modelu auta i zakresu pracy, dlatego dokładną wycenę zawsze podajemy przed naprawą."
# Która cena pokazuje się przy danej usłudze (klucz z SERVICES -> nazwa z PRICES)
SERVICE_PRICE = {
    "mechanika": "Wymiana paska rozrządu",
    "hamulce": "Wymiana klocków hamulcowych",
    "zawieszenie": "Diagnostyka zawieszenia",
    "serwis-okresowy": "Wymiana oleju i filtra",
    "przed-zakupem": "Przegląd przed zakupem",
}


def price_txt(value, od):
    v = f"{value:,}".replace(",", "\u00a0")
    return ("od " if od else "") + v + "\u00a0zł"


def price_of(name):
    for _, items in PRICES:
        for n, v, od in items:
            if n == name:
                return price_txt(v, od)
    raise KeyError(name)


def price_line(r, name, here=False, label=None):
    href = "#cennik" if here else f"{r}uslugi/#cennik"
    return f'<p class="price-line">{label or name}: <strong>{price_of(name)}</strong> <a href="{href}">Cennik</a></p>'


def cennik_section(r):
    cols = []
    for group, items in PRICES:
        rows = "".join(f'<li><span>{n}</span><strong>{price_txt(v, od)}</strong></li>' for n, v, od in items)
        cols.append(f'<div class="price-card"><h3>{group}</h3><ul>{rows}</ul></div>')
    return f'''<section class="section" id="cennik" aria-labelledby="cennik-h">
  <div class="container">
    <div class="center">
      <h2 id="cennik-h">Cennik</h2>
      <p class="lead">{PRICE_NOTE}</p>
    </div>
    <div class="price-grid">{"".join(cols)}</div>
    <p class="center" style="margin-top:2rem"><a class="btn btn--red" href="#rezerwacja">Zapytaj o wycenę</a></p>
  </div>
</section>'''


def uslugi(r):
    chips = "".join(f'<li><a href="#{k}">{t}</a></li>' for k, t, *_ in SERVICES)
    blocks = []
    for k, t, d, items, im, alt in SERVICES:
        lis = "".join(f"<li>{i}</li>" for i in items)
        blocks.append(f'''<article class="service" id="{k}">
      {img(r, im, alt, sizes="(max-width: 760px) 100vw, 45vw")}
      <div class="service__body">
        <h2>{t}</h2>
        <p>{d}</p>
        <ul class="checklist">{lis}</ul>
        {price_line(r, SERVICE_PRICE[k], here=True) if k in SERVICE_PRICE else ""}
        <a class="btn btn--red" href="#rezerwacja">Umów wizytę</a>
      </div>
    </article>''')
    return f'''<section class="hero hero--small">
  {img(r, "nowy-zacisk-hamulcowy", "", "hero__bg", "100vw", lazy=False)}
  <div class="container">
    <h1>Usługi warsztatu samochodowego we Wrocławiu</h1>
    <p>Zawsze wiesz, co się dzieje z Twoim autem, od pierwszej diagnozy do odbioru. Wycenę podajemy przed rozpoczęciem pracy.</p>
    {btns(r)}
    <ul class="chips">{chips}</ul>
  </div>
</section>

<section class="section section--soft" aria-label="Lista usług">
  <div class="container">
    <div class="center" style="margin-bottom:2.5rem">
      <h2>Wszystko, czego potrzebuje Twoje auto</h2>
      <p class="lead">Koszt naprawy zależy od marki, stanu auta i zakresu pracy. Przed każdą naprawą dzwonimy i ustalamy cenę.</p>
    </div>
    {"".join(blocks)}
  </div>
</section>

{cennik_section(r)}
{form_section(r)}
{location_section(r)}'''


USLUGI_SCHEMA = [{
    "@type": "OfferCatalog",
    "name": "Usługi warsztatu Serwis z Sercem",
    "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": t, "description": d, "provider": {"@id": SITE + "/#warsztat"}, "areaServed": "Wrocław"}}
        for k, t, d, *_ in SERVICES
    ],
}, {
    "@type": "OfferCatalog",
    "name": "Cennik warsztatu Serwis z Sercem",
    "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "provider": {"@id": SITE + "/#warsztat"}},
         "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "PLN", ("minPrice" if od else "price"): v}}
        for _, items in PRICES for n, v, od in items
    ],
}]


# ---------------------------------------------------------------- DLA FIRM
def dla_firm(r):
    return f'''<section class="hero hero--small">
  {img(r, "serwis-klimatyzacji-wroclaw", "", "hero__bg", "100vw", lazy=False)}
  <div class="container">
    <h1>Serwis samochodów firmowych i flot we Wrocławiu</h1>
    <p>Współpracujemy z firmami. Zajmiemy się Waszymi autami tak, żeby jak najmniej czasu stały w warsztacie, a Ty zawsze wiedział, ile to kosztuje.</p>
    <div class="btn-row">
      <a class="btn btn--red" href="#rezerwacja">Zapytaj o współpracę</a>
      <a class="btn btn--ghost" href="tel:{PHONE_RAW}">{ICONS["phone"]} {PHONE}</a>
      <a class="btn btn--ghost" href="{WA}" target="_blank" rel="noopener">{ICONS["whatsapp"]} WhatsApp</a>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="korzysci-h">
  <div class="container">
    <div class="center">
      <h2 id="korzysci-h">Co zyskuje Twoja firma</h2>
      <p class="lead">Masz pytania odnośnie współpracy? Skontaktuj się z nami, wszystko wyjaśnimy i zaproponujemy najlepsze warunki.</p>
    </div>
    <div class="grid grid--3" style="margin-top:2.5rem">
      <div class="feature"><span class="feature__icon">{ICONS["doc"]}</span><h3>Faktura VAT na firmę</h3><p>Rozliczenie na firmę i przejrzysta specyfikacja wykonanych prac oraz części.</p></div>
      <div class="feature"><span class="feature__icon">{ICONS["eye"]}</span><h3>Akceptacja kosztów</h3><p>Przed każdą naprawą dzwonimy i ustalamy koszt. Bez zgody nic nie robimy.</p></div>
      <div class="feature"><span class="feature__icon">{ICONS["calendar"]}</span><h3>Planowanie przeglądów</h3><p>Pomagamy zaplanować serwis okresowy całej floty, żeby auta nie wypadały z pracy.</p></div>
      <div class="feature"><span class="feature__icon">{ICONS["user"]}</span><h3>Jeden kontakt</h3><p>Kontaktujesz się z jedną osobą, która zna Wasze auta i ich historię.</p></div>
      <div class="feature"><span class="feature__icon">{ICONS["wrench"]}</span><h3>Kompleksowa obsługa</h3><p>Od wymiany oleju, przez hamulce i zawieszenie, po mechanikę silnikową.</p></div>
      <div class="feature"><span class="feature__icon">{ICONS["shield"]}</span><h3>Indywidualne warunki</h3><p>Warunki współpracy dopasowujemy do wielkości floty i potrzeb firmy.</p></div>
    </div>
  </div>
</section>

<section class="section section--soft" aria-labelledby="zakres-h">
  <div class="container grid grid--2">
    {img(r, "honda-civic-naprawa-zawieszenia", "Samochód na stanowisku warsztatowym podczas naprawy – serwis floty firmowej", "photo")}
    <div>
      <h2 id="zakres-h">Czym zajmiemy się w Waszych autach</h2>
      <ul class="checklist">
        <li>Serwis okresowy i wymiana oleju według zaleceń producenta</li>
        <li>Diagnostyka komputerowa i mechaniczna</li>
        <li>Naprawa hamulców i zawieszenia</li>
        <li>Mechanika silnikowa, rozrząd</li>
        <li>Drobne naprawy pokolizyjne</li>
        <li>Diagnostyka aut przed zakupem do floty</li>
      </ul>
      <a class="btn btn--red" href="{r}uslugi/">Zobacz wszystkie usługi</a>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="wspolpraca-h">
  <div class="container">
    <div class="center"><h2 id="wspolpraca-h">Współpraca krok po kroku</h2></div>
    <ol class="steps">
      <li><h3>Kontakt</h3><p>Napisz lub zadzwoń i powiedz, ile macie aut i czego potrzebujecie.</p></li>
      <li><h3>Propozycja</h3><p>Przygotujemy warunki współpracy dopasowane do Waszej firmy.</p></li>
      <li><h3>Pierwsze auto</h3><p>Przyjmujemy pierwszy samochód, żebyście mogli sprawdzić, jak pracujemy.</p></li>
      <li><h3>Stała obsługa</h3><p>Dbamy o Wasze auta na bieżąco, a Wy skupiacie się na biznesie.</p></li>
    </ol>
  </div>
</section>

{form_section(r, firma=True)}'''


# ---------------------------------------------------------------- O NAS
GALLERY = [
    ("tarcza-hamulcowa-przed-i-po-wymianie", "Zużyta i nowa tarcza hamulcowa – porównanie przed i po wymianie"),
    ("turbosprezarka-naprawa", "Turbosprężarka zdjęta do naprawy"),
    ("serwis-klimatyzacji-wroclaw", "Czerwone auto podłączone do stacji serwisu klimatyzacji"),
    ("remont-bloku-silnika", "Rozebrany blok silnika podczas remontu"),
    ("wymiana-lancucha-rozrzadu", "Głowica silnika z łańcuchem rozrządu podczas wymiany"),
    ("nowe-klocki-i-tarcza-hamulcowa", "Nowe klocki i tarcza hamulcowa w zacisku"),
    ("klocki-hamulcowe-stare-i-nowe", "Stare i nowe klocki hamulcowe – porównanie"),
    ("wymiana-tarcz-hamulcowych", "Tarcza hamulcowa przed i po wymianie"),
    ("diagnostyka-komory-silnika", "Komora silnika podczas diagnostyki"),
    ("tarcza-hamulcowa-stara-i-nowa", "Skorodowana i nowa tarcza hamulcowa"),
    ("nowa-tarcza-na-piascie", "Nowa tarcza hamulcowa zamontowana na piaście"),
    ("wymiana-miski-olejowej", "Wymiana miski olejowej silnika"),
    ("silnik-alfa-romeo-v6", "Silnik Alfa Romeo V6 podczas serwisu"),
    ("wymiana-sprzegla", "Prace przy sprzęgle i skrzyni biegów od spodu auta"),
    ("bmw-po-naprawie", "Czarne BMW w warsztacie Serwis z Sercem"),
    ("regeneracja-zacisku-hamulcowego", "Wyregenerowany czerwony zacisk hamulcowy"),
    ("tarcza-hamulcowa-piasta", "Tarcza hamulcowa i piasta koła"),
    ("naprawa-silnika-vw", "Komora silnika Volkswagena podczas naprawy"),
    ("nowy-zacisk-hamulcowy", "Czerwony zacisk hamulcowy z nową tarczą"),
    ("nowe-hamulce-montaz", "Nowe hamulce zamontowane przy kole"),
    ("wymiana-oleju-vw-longlife", "Oleje VW LongLife IV 0W-20 przygotowane do wymiany"),
    ("honda-civic-naprawa-zawieszenia", "Honda Civic podczas naprawy zawieszenia"),
    ("wymiana-filtra-kabinowego", "Stary i nowy filtr kabinowy podczas wymiany"),
    ("samochod-na-podnosniku-wroclaw", "Czerwony samochód sportowy na podnośniku z otwartą maską"),
    ("naprawa-pokolizyjna-blotnik", "Błotnik przygotowany do lakierowania"),
]


def o_nas(r):
    figs = "".join(f'<figure>{img(r, n, a, sizes="(max-width: 760px) 50vw, 25vw")}</figure>' for n, a in GALLERY)
    return f'''<section class="hero hero--small">
  {img(r, "remont-bloku-silnika", "", "hero__bg", "100vw", lazy=False)}
  <div class="container">
    <h1>O nas<span class="h1-sub">Profesjonaliści, którzy znają się na swojej pracy</span></h1>
    <p>Doświadczenie i wiedza to podstawa. Nie szukamy szybkich rozwiązań. Szukamy prawdziwej przyczyny usterki.</p>
    {btns(r)}
  </div>
</section>

<section class="section" aria-labelledby="kim-h">
  <div class="container grid grid--2">
    <div>
      <h2 id="kim-h">Naprawiamy tam, gdzie inni się poddali</h2>
      <p>Często trafiają do nas auta po kilku nieudanych naprawach w innych warsztatach. Dlatego zawsze zaczynamy od dokładnej diagnozy i szukamy źródła problemu, a nie tylko jego objawów.</p>
      <p>Kiedy części są niedostępne, korzystamy z druku 3D: odtwarzamy brakujące elementy lub projektujemy własne.</p>
      <p>Każda naprawa to inny przypadek. Zaufaj naszej pracy.</p>
      <ul class="checklist">
        <li>Certyfikowane części w rozsądnych cenach</li>
        <li>Żadnych zbędnych usług</li>
        <li>Zawsze mówimy, co zagraża bezpieczeństwu na drodze</li>
      </ul>
    </div>
    {img(r, "silnik-alfa-romeo-v6", "Mechanik Serwis z Sercem podczas serwisu silnika Alfa Romeo V6", "photo photo--tall")}
  </div>
</section>

<section class="section section--soft" id="galeria" aria-labelledby="galeria-h">
  <div class="container">
    <div class="center"><h2 id="galeria-h">Zaufaj naszej pracy</h2><p class="lead">Kilka napraw, które wykonaliśmy w naszym warsztacie we Wrocławiu.</p></div>
    <div class="gallery" style="margin-top:2rem">{figs}</div>
  </div>
</section>

<section class="section" aria-labelledby="dane-h">
  <div class="container">
    <h2 id="dane-h">Dane firmy</h2>
    <p class="legal">Serwis Z Sercem Sp. z o.o., ul. Św. Mikołaja 8 lok. 11/208, 50-125 Wrocław<br>NIP 8971974631 · KRS 0001249107 · REGON 545051886</p>
  </div>
</section>

{form_section(r)}'''


# ---------------------------------------------------------------- KONTAKT
def kontakt(r):
    return f'''<section class="hero hero--small">
  {img(r, "bmw-po-naprawie", "", "hero__bg", "100vw", lazy=False)}
  <div class="container">
    <h1>Kontakt<span class="h1-sub">Warsztat samochodowy Serwis z Sercem, Wrocław</span></h1>
    <p>Jesteśmy zawsze otwarci na kontakt. Zadzwoń, napisz albo przyjedź. Łatwo nas znaleźć.</p>
    {btns(r)}
  </div>
</section>

{location_section(r)}
{form_section(r)}

<section class="section" aria-labelledby="dane-h">
  <div class="container">
    <h2 id="dane-h">Dane firmy</h2>
    <p class="legal">Serwis Z Sercem Sp. z o.o., ul. Św. Mikołaja 8 lok. 11/208, 50-125 Wrocław<br>NIP 8971974631 · KRS 0001249107 · REGON 545051886</p>
    <div class="social" style="margin-top:1rem">
      <a class="btn btn--outline" href="{FB}" target="_blank" rel="noopener">Facebook</a>
      <a class="btn btn--outline" href="{IG}" target="_blank" rel="noopener">Instagram</a>
    </div>
  </div>
</section>'''


def not_found(r):
    return f'''<section class="hero hero--small"><div class="container">
    <h1>Nie znaleziono strony</h1>
    <p>Ta strona nie istnieje albo została przeniesiona.</p>
    <div class="btn-row"><a class="btn btn--red" href="/">Strona główna</a><a class="btn btn--ghost" href="tel:{PHONE_RAW}">{ICONS["phone"]} {PHONE}</a></div>
  </div></section>'''


def redirect(old, new):
    """Stare adresy z Webflow przekierowują na nowe (żeby Google nie zgubił stron)."""
    url = SITE + "/" + new
    html = f'''<!DOCTYPE html>
<html lang="pl"><head><meta charset="utf-8">
<title>Przekierowanie…</title>
<link rel="canonical" href="{url}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=../{new}">
</head><body><p>Strona została przeniesiona: <a href="../{new}">{url}</a></p></body></html>
'''
    out = os.path.join(ROOT, old, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("przekierowanie", old, "->", new)


if __name__ == "__main__":
    page("index.html", "index",
         "Warsztat samochodowy Wrocław – mechanik | Serwis z Sercem",
         "Serwis z Sercem – warsztat samochodowy we Wrocławiu (Fabryczna 10). Serwis okresowy, wymiana oleju, hamulce, zawieszenie, diagnostyka przed zakupem. Wycena przed naprawą. ☎ 500 450 121",
         home, schema=FAQ_SCHEMA)
    page("uslugi/index.html", "uslugi",
         "Usługi i ceny – warsztat samochodowy Wrocław | Serwis z Sercem",
         "Mechanika silnikowa, hamulce, zawieszenie, serwis okresowy, diagnostyka przed zakupem, naprawy pokolizyjne i detailing we Wrocławiu. Certyfikowane części, uczciwe ceny.",
         uslugi, schema=USLUGI_SCHEMA, crumbs=[("Usługi", "uslugi/")])
    page("dla-firm/index.html", "dla-firm",
         "Serwis aut firmowych i flot Wrocław | Serwis z Sercem",
         "Obsługa samochodów firmowych i flot we Wrocławiu: serwis okresowy, naprawy, diagnostyka, faktura VAT i akceptacja kosztów przed naprawą. Zapytaj o warunki współpracy.",
         dla_firm, crumbs=[("Dla Firm", "dla-firm/")])
    page("o-nas/index.html", "o-nas",
         "O nas – mechanik z doświadczeniem, Wrocław | Serwis z Sercem",
         "Poznaj Serwis z Sercem: doświadczeni mechanicy z Wrocławia, którzy szukają prawdziwej przyczyny usterki. Zobacz galerię naszych napraw.",
         o_nas, crumbs=[("O nas", "o-nas/")])
    page("kontakt/index.html", "kontakt",
         "Kontakt – warsztat samochodowy Wrocław, Fabryczna 10 | Serwis z Sercem",
         "Serwis z Sercem, Fabryczna 10/B7, 53-609 Wrocław. Tel. +48 500 450 121, pn–pt 8:00–17:00. Umów wizytę telefonicznie, przez WhatsApp lub Telegram.",
         kontakt, crumbs=[("Kontakt", "kontakt/")])
    page("404.html", "", "Nie znaleziono strony | Serwis z Sercem",
         "Strona nie istnieje. Przejdź na stronę główną warsztatu Serwis z Sercem we Wrocławiu.", not_found)
    redirect("uslugi-warsztat-samochowy-wroclaw", "uslugi/")
    redirect("o-nas-warsztat-samochodowy-wroclaw", "o-nas/")
    redirect("kontakt-warsztat-samochodowy-wroclaw", "kontakt/")
