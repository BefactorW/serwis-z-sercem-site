#!/usr/bin/env python3
"""Generuje strony HTML serwisu Serwis z Sercem (PL + EN, DE, RU, UA).

Wspólny nagłówek, stopka i dane firmy są tutaj w jednym miejscu.
Teksty piszemy po polsku, tłumaczenia są w _tools/tlumaczenia/.
Po zmianie uruchom:  python3 _tools/build.py
"""
import json
import os
import re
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
REVIEWS_VISIBLE = 6  # ile opinii pokazujemy na stronie (na telefonie 3), reszta jest w Google
# Link do profilu firmy w Google Maps (przyciski "Zobacz wszystkie opinie" i "Wystaw opinię").
GOOGLE_PROFILE = "https://maps.app.goo.gl/ijS3xtDMVVvyEhdz9"
GOOGLE_REVIEW = ""  # bezpośredni link do formularza opinii (z Profilu Firmy w Google); jeśli pusty, prowadzi do GOOGLE_PROFILE

ICONS = {
    "phone": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.7-.4z"/></svg>',
    "telegram": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21.9 4.3 18.8 19c-.2 1-.8 1.3-1.7.8l-4.6-3.4-2.2 2.1c-.2.2-.5.4-1 .4l.3-4.7 8.6-7.8c.4-.3-.1-.5-.6-.2L7 12.9l-4.5-1.4c-1-.3-1-1 .2-1.5L20.6 3c.8-.3 1.6.2 1.3 1.3z"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8V6.5c0-.7.2-1.2 1.3-1.2H17V2.2A23 23 0 0 0 14.5 2C12 2 10.4 3.5 10.4 6.2V8H7.6v3.3h2.8V22H14V11.3h2.8l.4-3.3H14z"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.2 5.6a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM21.9 7.8c-.1-1.6-.4-3-1.6-4.1-1.2-1.2-2.6-1.5-4.1-1.6-1.6-.1-6.5-.1-8.1 0-1.6.1-3 .4-4.1 1.6C2.8 4.8 2.5 6.2 2.4 7.8c-.1 1.6-.1 6.5 0 8.1.1 1.6.4 3 1.6 4.1 1.2 1.2 2.6 1.5 4.1 1.6 1.6.1 6.5.1 8.1 0 1.6-.1 3-.4 4.1-1.6 1.2-1.2 1.5-2.6 1.6-4.1.1-1.6.1-6.5 0-8.1zm-2.1 9.9a3.3 3.3 0 0 1-1.9 1.9c-1.3.5-4.3.4-5.7.4s-4.4.1-5.7-.4a3.3 3.3 0 0 1-1.9-1.9c-.5-1.3-.4-4.3-.4-5.7s-.1-4.4.4-5.7A3.3 3.3 0 0 1 6.5 4.4c1.3-.5 4.3-.4 5.7-.4s4.4-.1 5.7.4a3.3 3.3 0 0 1 1.9 1.9c.5 1.3.4 4.3.4 5.7s.1 4.4-.4 5.7z"/></svg>',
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
    "chevron": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
}

# ---------------------------------------------------------------- JĘZYKI
# Polski jest głównym językiem (adresy bez prefiksu). Pozostałe wersje mają
# własne foldery. Tłumaczenia są w _tools/tlumaczenia/<kod>.py jako słownik
# {"tekst po polsku": "tłumaczenie"}. Jeśli tekst po polsku się zmieni,
# trzeba zmienić go też w tłumaczeniach (build pokaże, czego brakuje).
LANGS = ["pl", "en", "de", "ru", "uk"]
LANG_INFO = {
    # kod: (folder, skrót na przycisku, nazwa języka, og:locale, hl dla mapy)
    "pl": ("", "PL", "Polski", "pl_PL", "pl"),
    "en": ("en/", "EN", "English", "en_GB", "en"),
    "de": ("de/", "DE", "Deutsch", "de_DE", "de"),
    "ru": ("ru/", "RU", "Русский", "ru_RU", "ru"),
    "uk": ("ua/", "UA", "Українська", "uk_UA", "uk"),
}
SLUGS = {
    "pl": {"index": "", "uslugi": "uslugi/", "dla-firm": "dla-firm/", "o-nas": "o-nas/", "kontakt": "kontakt/"},
    "en": {"index": "", "uslugi": "services/", "dla-firm": "for-business/", "o-nas": "about/", "kontakt": "contact/"},
    "de": {"index": "", "uslugi": "leistungen/", "dla-firm": "fuer-firmen/", "o-nas": "ueber-uns/", "kontakt": "kontakt/"},
    "ru": {"index": "", "uslugi": "uslugi/", "dla-firm": "dlya-biznesa/", "o-nas": "o-nas/", "kontakt": "kontakty/"},
    "uk": {"index": "", "uslugi": "posluhy/", "dla-firm": "dlya-biznesu/", "o-nas": "pro-nas/", "kontakt": "kontakty/"},
}
LANG = "pl"  # język aktualnie generowanych stron
TR = {}
MISSING = {}


def load_translations():
    import importlib.util
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tlumaczenia")
    for lang in LANGS[1:]:
        spec = importlib.util.spec_from_file_location("tr_" + lang, os.path.join(folder, lang + ".py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        TR[lang] = mod.T


USED = {}


def _(s):
    """Tłumaczy tekst na aktualny język (po polsku zwraca bez zmian)."""
    if LANG == "pl":
        return s
    t = TR[LANG].get(s)
    if t is None:
        MISSING.setdefault(LANG, []).append(s)
        return s
    USED.setdefault(LANG, set()).add(s)
    return t


def _c(ctx, s):
    """Jak _(), ale z kontekstem ("krok|Kontakt"), gdy to samo polskie słowo
    w innym miejscu trzeba przetłumaczyć inaczej. Bez wpisu z kontekstem
    używa zwykłego tłumaczenia."""
    if LANG != "pl" and ctx and (ctx + "|" + s) in TR[LANG]:
        USED.setdefault(LANG, set()).add(ctx + "|" + s)
        return TR[LANG][ctx + "|" + s]
    return _(s)


def path_of(lang, key):
    """Adres strony względem głównego katalogu, np. 'en/services/'."""
    return LANG_INFO[lang][0] + SLUGS[lang][key]


def L(r, key):
    """Link do strony w aktualnym języku."""
    return r + path_of(LANG, key)


NAV = [
    ("index", "Home"),
    ("uslugi", "Usługi"),
    ("dla-firm", "Dla Firm"),
    ("o-nas", "O nas"),
    ("kontakt", "Kontakt"),
]


def business():
    return {
        "@type": "AutoRepair",
        "@id": SITE + "/#warsztat",
        "name": "Serwis z Sercem",
        "legalName": "Serwis Z Sercem Sp. z o.o.",
        "description": _("Warsztat samochodowy we Wrocławiu: serwis okresowy, wymiana oleju, naprawa hamulców i zawieszenia, mechanika silnikowa, diagnostyka auta przed zakupem."),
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
          <a class="btn btn--red" href="tel:{PHONE_RAW}">{ICONS["phone"]} {_("Umów wizytę")}</a>
          <a class="btn {ghost}" href="{WA}" target="_blank" rel="noopener">{ICONS["whatsapp"]} WhatsApp</a>
          <a class="btn {ghost}" href="{TG}" target="_blank" rel="noopener">{ICONS["telegram"]} Telegram</a>
        </div>'''


def lang_switcher(r, key):
    """Przełącznik języka: prowadzi do tej samej strony w innym języku."""
    key = key or "index"
    folder, code, name, *_x = LANG_INFO[LANG]
    items = []
    for lang in LANGS:
        if lang == LANG:
            continue
        _f, c, n, *_y = LANG_INFO[lang]
        items.append(f'<li><a href="{r}{path_of(lang, key)}" hreflang="{lang}" lang="{lang}" aria-label="{n}">{c}</a></li>')
    return f'''<details class="lang">
      <summary aria-label="{_("Wybierz język")}: {name}">{code}{ICONS["chevron"]}</summary>
      <ul>{"".join(items)}</ul>
    </details>'''


def header(r, active):
    items = []
    for key, label in NAV:
        cur = ' aria-current="page"' if key == active else ""
        items.append(f'<li><a href="{L(r, key)}"{cur}>{_(label)}</a></li>')
    return f'''<a class="skip-link" href="#tresc">{_("Przejdź do treści")}</a>
<header class="site-header">
  <div class="container">
    <a class="logo" href="{L(r, "index")}" aria-label="{_("Serwis z Sercem – strona główna")}">
      <img src="{r}img/logo-serwis-z-sercem.png" alt="{_("Serwis z Sercem – warsztat samochodowy Wrocław")}" width="150" height="55">
    </a>
    <nav class="nav" id="nav" aria-label="{_("Główna nawigacja")}">
      <ul>
        {"".join(items)}
        <li><a class="btn btn--red" href="tel:{PHONE_RAW}">{ICONS["phone"]} {PHONE}</a></li>
      </ul>
    </nav>
    {lang_switcher(r, active)}
    <button class="nav-toggle" aria-label="{_("Menu")}" aria-expanded="false" aria-controls="nav">{ICONS["menu"]}</button>
  </div>
</header>'''


def footer(r):
    pages = "".join(f'<li><a href="{L(r, k)}">{_("Strona główna") if k == "index" else _(label)}</a></li>' for k, label in NAV)
    return f'''<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <img src="{r}img/logo-serwis-z-sercem.png" alt="Serwis z Sercem" width="170" height="63" loading="lazy">
        <p>{_("Naprawiamy auta z głową, traktujemy ludzi z sercem.")}</p>
        <div class="social">
          <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook Serwis z Sercem">{ICONS["facebook"]}</a>
          <a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram Serwis z Sercem">{ICONS["instagram"]}</a>
        </div>
      </div>
      <div>
        <h2>{_("Strony")}</h2>
        <ul>
          {pages}
        </ul>
      </div>
      <div>
        <h2>{_("Kontakt")}</h2>
        <ul>
          <li><a href="tel:{PHONE_RAW}">{PHONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="{MAPS}" target="_blank" rel="noopener">{STREET}, {POSTAL} {CITY}</a></li>
        </ul>
      </div>
      <div>
        <h2>{_("Godziny otwarcia")}</h2>
        <ul>
          <li>{_("Poniedziałek–Piątek")}: <span style="white-space:nowrap">8:00–17:00</span></li>
          <li>{_("Sobota")}: {_("po uzgodnieniu")}</li>
          <li>{_("Niedziela")}: {_("nieczynne")}</li>
        </ul>
      </div>
      <div>
        <h2>{_("Dane firmy")}</h2>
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
<a class="float-call" href="tel:{PHONE_RAW}" aria-label="{_("Zadzwoń")}: {PHONE}">{ICONS["phone"]}</a>
<script src="{r}js/main.js" defer></script>'''


def preview_links(html):
    """Podgląd bez serwera: linki do folderów dostają jawne index.html."""
    def fix(m):
        h = m.group(1)
        if h.startswith(("http:", "https:", "mailto:", "tel:", "#", "data:")):
            return m.group(0)
        path, sep, frag = h.partition("#")
        if path == "" or path.endswith("/"):
            path += "index.html"
            return f'href="{path}{sep}{frag}"'
        return m.group(0)
    return re.sub(r'href="([^"]*)"', fix, html)


def page(key, title, desc, body, schema=None, path=None):
    """Zapisuje stronę. key: index/uslugi/dla-firm/o-nas/kontakt albo None (404)."""
    if path is None:
        path = path_of(LANG, key) + "index.html"
    r = "../" * path.count("/")
    if key is None and not PREVIEW:
        r = "/"  # strona 404 może się pokazać pod dowolnym adresem
    url = SITE + "/" + (path[:-len("index.html")] if path.endswith("index.html") else path)
    graph = [business()]
    if key and key != "index":
        label = dict(NAV)[key]
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + "/" + u}
                for i, (n, u) in enumerate([(_("Strona główna"), path_of(LANG, "index")), (_(label), path_of(LANG, key))])
            ],
        })
    if schema:
        graph.extend(schema())
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    locale = LANG_INFO[LANG][3]
    alt = ""
    if key:
        links = [f'<link rel="alternate" hreflang="{l}" href="{SITE}/{path_of(l, key)}">' for l in LANGS]
        links.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}/{path_of("pl", key)}">')
        links += [f'<meta property="og:locale:alternate" content="{LANG_INFO[l][3]}">' for l in LANGS if l != LANG]
        alt = "\n".join(links) + "\n"
    html = f'''<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{alt}<meta name="theme-color" content="#1f3142">
<meta property="og:type" content="website">
<meta property="og:locale" content="{locale}">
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
{header(r, key)}
<main id="tresc">
{body(r)}
</main>
{footer(r)}
</body>
</html>
'''
    if PREVIEW:
        html = preview_links(html)
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print("zapisano", path)


def booking_form(r, firma=False):
    req = '<span class="req">*</span>'
    if firma:
        extra = f'''<div><label for="firma">{_("Nazwa firmy")} {req}</label><input id="firma" name="firma" required autocomplete="organization"></div>
        <div><label for="flota">{_("Liczba samochodów we flocie")}</label><input id="flota" name="flota" inputmode="numeric" placeholder="{_("np. 5")}"></div>'''
        title = _("Zapytaj o warunki współpracy")
        opis = _("Czego potrzebujecie? (np. przeglądy floty, naprawy, stała obsługa)") + " " + req
        kind = "firma"
    else:
        opts = "".join(f"<option>{_(o)}</option>" for o in ["Benzyna", "Benzyna + LPG", "Diesel", "Hybryda", "Elektryczny (EV)"])
        extra = f'''<div><label for="auto">{_("Marka i model auta")} {req}</label><input id="auto" name="auto" required placeholder="{_("np. Volkswagen Passat 2015")}"></div>
        <div><label for="naped">{_("Rodzaj napędu")} {req}</label>
          <select id="naped" name="naped" required>
            <option value="">{_("Wybierz…")}</option>
            {opts}
          </select></div>'''
        title = _("Umów się na bezstresową wizytę")
        opis = _("Opis zgłoszenia (co się dzieje z autem?)")
        kind = "wizyta"
    # Podpisy w wiadomości WhatsApp / e-mail (w języku klienta)
    msg = {
        "title": _("Zapytanie o współpracę (firma)") if firma else _("Rezerwacja wizyty"),
        "imie": _("Imię"), "telefon": _("Telefon"), "email": "E-mail", "firma": _("Firma"),
        "flota": _("Liczba aut"), "auto": _("Auto"), "naped": _("Napęd"), "opis": _("Opis"),
    }
    from html import escape
    msg_attr = escape(json.dumps(msg, ensure_ascii=False), quote=True)
    return f'''<form class="form" data-booking="{kind}" data-msg="{msg_attr}">
        <h2>{title}</h2>
        <div><label for="imie">{_("Imię")} {req}</label><input id="imie" name="imie" required autocomplete="given-name"></div>
        <div><label for="telefon">{_("Numer telefonu")} {req}</label><input id="telefon" name="telefon" type="tel" required autocomplete="tel"></div>
        <div class="full"><label for="email">E-mail {req}</label><input id="email" name="email" type="email" required autocomplete="email"></div>
        {extra}
        <div class="full"><label for="opis">{opis}</label><textarea id="opis" name="opis"{" required" if firma else ""}></textarea></div>
        <label class="consent full"><input type="checkbox" required> {_("Wyrażam zgodę na przetwarzanie moich danych osobowych przez Serwis Z Sercem Sp. z o.o. w celu obsługi zgłoszenia.")}</label>
        <div class="full btn-row">
          <button class="btn btn--red" type="submit" value="whatsapp">{ICONS["whatsapp"]} {_("Wyślij przez WhatsApp")}</button>
          <button class="btn btn--outline" type="submit" value="email">{ICONS["mail"]} {_("Wyślij e-mailem")}</button>
        </div>
        <p class="note full">{req} {_("pole obowiązkowe. Odezwiemy się najszybciej, jak to możliwe. Wolisz porozmawiać? Zadzwoń:")} <a href="tel:{PHONE_RAW}">{PHONE}</a></p>
      </form>'''


def hours_rows():
    return f'''<tr><td>{_("Poniedziałek–Piątek")}</td><td>8:00–17:00</td></tr>
              <tr><td>{_("Sobota")}</td><td>{_("po uzgodnieniu")}</td></tr>
              <tr><td>{_("Niedziela")}</td><td>{_("nieczynne")}</td></tr>'''


def contact_block(r, light=False):
    return f'''<div class="contact-box">
          <div class="contact-item"><span class="feature__icon">{ICONS["pin"]}</span><div><strong>{_("Adres")}</strong><a href="{MAPS}" target="_blank" rel="noopener">{STREET}, {POSTAL} {CITY}</a></div></div>
          <div class="contact-item"><span class="feature__icon">{ICONS["phone"]}</span><div><strong>{_("Telefon")}</strong><a href="tel:{PHONE_RAW}">{PHONE}</a></div></div>
          <div class="contact-item"><span class="feature__icon">{ICONS["mail"]}</span><div><strong>E-mail</strong><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
          <div class="contact-item"><span class="feature__icon">{ICONS["clock"]}</span><div><strong>{_("Godziny otwarcia")}</strong>
            <table class="hours"><tbody>
              {hours_rows()}
            </tbody></table></div></div>
        </div>'''


def map_iframe():
    hl = LANG_INFO[LANG][4]
    return f'<iframe class="map" title="{_("Mapa dojazdu – Serwis z Sercem, Fabryczna 10, Wrocław")}" src="https://www.google.com/maps?q=Serwis+z+Sercem,+Fabryczna+10%2FB7,+53-609+Wroc%C5%82aw&amp;z=17&amp;hl={hl}&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>'


def location_section(r):
    return f'''<section class="section" id="dojazd" aria-labelledby="dojazd-h">
  <div class="container grid grid--2">
    <div>
      <h2 id="dojazd-h">{_("Tu znajdziesz Serwis z Sercem")}</h2>
      {contact_block(r)}
    </div>
    {map_iframe()}
  </div>
</section>'''


def form_section(r, firma=False):
    if firma:
        h2 = _("Porozmawiajmy o obsłudze Waszej floty")
        lead = _("Masz pytania odnośnie współpracy? Skontaktuj się z nami, wszystko wyjaśnimy i zaproponujemy najlepsze warunki.")
    else:
        h2 = _("Nie oszczędzamy na bezpieczeństwie Twoim i Twoich bliskich")
        lead = _("Stosujemy certyfikowane części w rozsądnych cenach. Nie proponujemy zbędnych usług, ale zawsze powiemy, co zagraża Twojemu bezpieczeństwu na drodze.")
    return f'''<section class="section section--blue" id="rezerwacja" aria-label="{_("Formularz kontaktowy")}">
  <div class="container grid grid--2">
    <div>
      <h2>{h2}</h2>
      <p class="lead">{lead}</p>
      <ul class="checklist">
        <li>{_("Wycena przed rozpoczęciem pracy")}</li>
        <li>{_("Telefon i akceptacja kosztów przed każdą naprawą")}</li>
        <li>{_("Pokazujemy stare części po wymianie")}</li>
      </ul>
    </div>
    {booking_form(r, firma)}
  </div>
</section>'''


# ---------------------------------------------------------------- HOME
HOME_CARDS = [
    ("wymiana-filtra-kabinowego", "Wymiana filtrów podczas serwisu okresowego – stary i nowy filtr w warsztacie Serwis z Sercem",
     "Serwis okresowy, przegląd i oleje",
     ["Wymiana oleju i filtrów", "Wymiana i kontrola płynów eksploatacyjnych", "Pełna kontrola stanu technicznego"],
     ("Wymiana oleju i filtra", None), "serwis-okresowy"),
    ("regeneracja-zacisku-hamulcowego", "Wyregenerowany czerwony zacisk hamulcowy z nową tarczą – naprawa hamulców Wrocław",
     "Diagnostyka i naprawa zawieszenia oraz hamulców",
     ["Komputerowa i mechaniczna diagnoza stuków i luzów", "Tarcze, klocki, zaciski hamulcowe", "Geometria i serwis zawieszenia"],
     ("Wymiana klocków hamulcowych", "Wymiana klocków"), "hamulce"),
    ("diagnostyka-komory-silnika", "Komora silnika podczas diagnostyki samochodu przed zakupem",
     "Sprawdzenie auta przed zakupem",
     ["Komputerowa diagnostyka silnika i elektroniki", "Ocena zawieszenia i podwozia na podnośniku", "Pomiar grubości lakieru, wykrywanie szkód powypadkowych"],
     ("Przegląd przed zakupem", None), "przed-zakupem"),
]

HOME_STEPS = [
    ("Zgłoszenie", "Zadzwoń, napisz na WhatsApp lub Telegram albo wypełnij formularz."),
    ("Diagnoza", "Sprawdzamy auto i szukamy prawdziwej przyczyny usterki."),
    ("Wycena i akceptacja", "Dzwonimy, wyjaśniamy problem i podajemy koszt. Bez Twojej zgody nic nie robimy."),
    ("Naprawa i odbiór", "Naprawiamy, pokazujemy wymienione części i oddajemy sprawne auto."),
]

HOME_GALLERY = [
    ("wymiana-lancucha-rozrzadu", "Wymiana łańcucha rozrządu – głowica silnika z wałkami rozrządu"),
    ("nowe-klocki-i-tarcza-hamulcowa", "Nowe klocki i tarcza hamulcowa zamontowane w zacisku"),
    ("silnik-alfa-romeo-v6", "Silnik Alfa Romeo V6 podczas serwisu w warsztacie we Wrocławiu"),
    ("naprawa-pokolizyjna-blotnik", "Drobna naprawa pokolizyjna – błotnik przygotowany do lakierowania"),
]


def steps(items, ctx=None):
    return "\n".join(f"      <li><h3>{_c(ctx, h)}</h3><p>{_(p)}</p></li>" for h, p in items)


def home(r):
    cards = []
    for im, alt, title, items, (price, label), anchor in HOME_CARDS:
        lis = "\n".join(f"            <li>{_(i)}</li>" for i in items)
        cards.append(f'''      <article class="card">
        {img(r, im, _(alt), "card__img", "(max-width: 760px) 100vw, 33vw")}
        <div class="card__body">
          <h3>{_(title)}</h3>
          <ul>
{lis}
          </ul>
          {price_line(r, price, label=label)}
          <a class="btn btn--outline" href="{L(r, "uslugi")}#{anchor}">{_("Szczegóły")}</a>
        </div>
      </article>''')
    figs = "\n".join(f'      <figure>{img(r, n, _(a), sizes="(max-width: 760px) 50vw, 25vw")}</figure>' for n, a in HOME_GALLERY)
    return f'''<section class="hero">
  {img(r, "samochod-na-podnosniku-wroclaw", "", "hero__bg", "100vw", lazy=False)}
  <div class="container">
    <h1>Serwis z Sercem<span class="h1-sub">{_("Warsztat samochodowy we Wrocławiu, któremu zaufasz")}</span></h1>
    <p>{_("Naprawiamy auta z głową, traktujemy ludzi z sercem. Zanim zaczniemy pracę, dzwonimy i ustalamy z Tobą koszt. Bez niespodzianek na fakturze.")}</p>
    {btns(r)}
    <ul class="hero-badges">
      <li>{_("Wycena przed naprawą")}</li>
      <li>{_("Certyfikowane części")}</li>
      <li>Fabryczna 10, Wrocław</li>
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="uslugi-h">
  <div class="container">
    <div class="center">
      <h2 id="uslugi-h">{_("Nasze usługi")}</h2>
      <p class="lead">{_("Szanujemy Twój czas i Twoje pieniądze. Koszt naprawy zależy od marki, stanu auta i złożoności pracy. Zanim cokolwiek zrobimy, nasz doradca przedstawi Ci wycenę.")}</p>
    </div>
    <div class="grid grid--3" style="margin-top:2.5rem">
{"".join(cards)}
    </div>
    <p class="center" style="margin-top:2.5rem"><a class="btn btn--red" href="{L(r, "uslugi")}">{_("Zobacz wszystkie usługi")}</a></p>
  </div>
</section>

<section class="section" aria-labelledby="jak-h">
  <div class="container">
    <div class="center">
      <h2 id="jak-h">{_("Wiesz, co się dzieje z Twoim autem")}<span class="h2-sub">{_("Od diagnozy do odbioru")}</span></h2>
    </div>
    <ol class="steps">
{steps(HOME_STEPS)}
    </ol>
  </div>
</section>

<section class="section section--soft" aria-labelledby="realizacje-h">
  <div class="container">
    <div class="center">
      <h2 id="realizacje-h">{_("Zobacz, jak pracujemy")}</h2>
    </div>
    <div class="gallery gallery--4" style="margin-top:2rem">
{figs}
    </div>
    <p class="center" style="margin-top:2rem"><a class="btn btn--outline" href="{L(r, "o-nas")}#galeria">{_("Cała galeria")}</a></p>
  </div>
</section>


{reviews_section(r)}

<section class="section" aria-labelledby="faq-h">
  <div class="container">
    <div class="center"><h2 id="faq-h">{_("Najczęstsze pytania")}</h2></div>
    <div class="faq">
      {"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq())}
    </div>
  </div>
</section>

{location_section(r)}
{form_section(r)}'''


def reviews_section(r):
    """Blok "Opinie klientów". Pokazuje się tylko, gdy lista REVIEWS nie jest pusta.
    Treść opinii zostaje w oryginale (po polsku) we wszystkich wersjach językowych."""
    if not REVIEWS:
        return ""
    from html import escape

    def card(name, stars, text):
        stars = max(1, min(5, int(stars)))
        return f'''<figure class="review">
        <div class="review__stars" aria-label="{_("Ocena: {n} na 5").format(n=stars)}">{"★" * stars}<span>{"★" * (5 - stars)}</span></div>
        <blockquote lang="pl"><p>{escape(text)}</p></blockquote>
        <figcaption><strong>{escape(name)}</strong> · {_("Opinia z Google")}</figcaption>
      </figure>'''

    cards = "".join(card(*x) for x in REVIEWS[:REVIEWS_VISIBLE])
    avg = sum(int(x[1]) for x in REVIEWS) / len(REVIEWS)
    avg_txt = f"{avg:.1f}".replace(".", ",") if LANG != "en" else f"{avg:.1f}"
    note = f'\n      <p class="reviews-note">{_("Opinie pokazujemy w oryginale, tak jak napisali je klienci.")}</p>' if LANG != "pl" else ""
    btns_html = f'<p class="center" style="margin-top:2rem"><a class="btn btn--red" href="{GOOGLE_PROFILE}" target="_blank" rel="noopener">{_("Zobacz wszystkie opinie w Google")}</a></p>' if GOOGLE_PROFILE else ""
    return f'''<section class="section" aria-labelledby="opinie-h">
  <div class="container">
    <div class="center">
      <h2 id="opinie-h">{_("Opinie klientów")}</h2>
      <p class="rating"><span class="review__stars" aria-hidden="true">★★★★★</span> <strong>{avg_txt}</strong> / 5 · {_("średnia ocena w Google")}</p>{note}
    </div>
    <div class="reviews" id="opinie-lista" style="--visible:{REVIEWS_VISIBLE}">
      {cards}
    </div>
    {btns_html}
  </div>
</section>'''


FAQ = [
    ("Czy przed naprawą poznam jej koszt?", "Tak. Po diagnozie dzwonimy do Ciebie, wyjaśniamy, co trzeba zrobić, i podajemy koszt. Pracę zaczynamy dopiero po Twojej akceptacji."),
    ("Jak umówić wizytę w warsztacie?", "Najszybciej telefonicznie pod numerem {phone}, przez WhatsApp lub Telegram. Możesz też wypełnić formularz na stronie."),
    ("Czy mogę zobaczyć wymienione części?", "Oczywiście. Po wymianie pokazujemy stare części, żebyś wiedział, co i dlaczego zostało wymienione."),
    ("Czy sprawdzacie samochody przed zakupem?", "Tak. Robimy komputerową diagnostykę silnika i elektroniki, sprawdzamy zawieszenie i podwozie na podnośniku oraz mierzymy grubość lakieru."),
    ("Czy pracujecie w soboty?", "Od poniedziałku do piątku pracujemy w godzinach 8:00–17:00. Wizytę w sobotę można umówić po wcześniejszym uzgodnieniu."),
    ("Gdzie znajduje się warsztat?", "Warsztat Serwis z Sercem znajduje się przy ul. {street}, {postal} {city}."),
]


def faq():
    return [(_(q), _(a).format(phone=PHONE, street=STREET, postal=POSTAL, city=CITY)) for q, a in FAQ]


def faq_schema():
    return [{
        "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq()],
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
        ("Wymiana oleju i filtra", 100, True),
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
    # po angielsku 1,000, po niemiecku 1.000, w pozostałych językach 1 000
    v = f"{value:,}".replace(",", {"en": ",", "de": "."}.get(LANG, "\u00a0"))
    return (_("od") + " " if od else "") + v + "\u00a0" + _("zł")


def price_of(name):
    for _g, items in PRICES:
        for n, v, od in items:
            if n == name:
                return price_txt(v, od)
    raise KeyError(name)


def price_line(r, name, here=False, label=None):
    href = "#cennik" if here else f"{L(r, 'uslugi')}#cennik"
    return f'<p class="price-line">{_(label or name)}: <strong>{price_of(name)}</strong> <a href="{href}">{_("Cennik")}</a></p>'


def cennik_section(r):
    cols = []
    for group, items in PRICES:
        rows = "".join(f'<li><span>{_(n)}</span><strong>{price_txt(v, od)}</strong></li>' for n, v, od in items)
        cols.append(f'<div class="price-card"><h3>{_(group)}</h3><ul>{rows}</ul></div>')
    return f'''<section class="section" id="cennik" aria-labelledby="cennik-h">
  <div class="container">
    <div class="center">
      <h2 id="cennik-h">{_("Cennik")}</h2>
      <p class="lead">{_(PRICE_NOTE)}</p>
    </div>
    <div class="price-grid">{"".join(cols)}</div>
    <p class="center" style="margin-top:2rem"><a class="btn btn--red" href="#rezerwacja">{_("Zapytaj o wycenę")}</a></p>
  </div>
</section>'''


def uslugi(r):
    chips = "".join(f'<li><a href="#{k}">{_(t)}</a></li>' for k, t, *_x in SERVICES)
    blocks = []
    for k, t, d, items, im, alt in SERVICES:
        lis = "".join(f"<li>{_(i)}</li>" for i in items)
        blocks.append(f'''<article class="service" id="{k}">
      {img(r, im, _(alt), sizes="(max-width: 760px) 100vw, 45vw")}
      <div class="service__body">
        <h2>{_(t)}</h2>
        <p>{_(d)}</p>
        <ul class="checklist">{lis}</ul>
        {price_line(r, SERVICE_PRICE[k], here=True) if k in SERVICE_PRICE else ""}
        <a class="btn btn--red" href="#rezerwacja">{_("Umów wizytę")}</a>
      </div>
    </article>''')
    return f'''<section class="hero hero--small">
  {img(r, "nowy-zacisk-hamulcowy", "", "hero__bg", "100vw", lazy=False)}
  <div class="container">
    <h1>{_("Usługi warsztatu samochodowego we Wrocławiu")}</h1>
    <p>{_("Zawsze wiesz, co się dzieje z Twoim autem, od pierwszej diagnozy do odbioru. Wycenę podajemy przed rozpoczęciem pracy.")}</p>
    {btns(r)}
    <ul class="chips">{chips}</ul>
  </div>
</section>

<section class="section section--soft" aria-label="{_("Lista usług")}">
  <div class="container">
    <div class="center" style="margin-bottom:2.5rem">
      <h2>{_("Wszystko, czego potrzebuje Twoje auto")}</h2>
      <p class="lead">{_("Koszt naprawy zależy od marki, stanu auta i zakresu pracy. Przed każdą naprawą dzwonimy i ustalamy cenę.")}</p>
    </div>
    {"".join(blocks)}
  </div>
</section>

{cennik_section(r)}
{form_section(r)}
{location_section(r)}'''


def uslugi_schema():
    return [{
        "@type": "OfferCatalog",
        "name": _("Usługi warsztatu Serwis z Sercem"),
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": _(t), "description": _(d), "provider": {"@id": SITE + "/#warsztat"}, "areaServed": "Wrocław"}}
            for k, t, d, *_x in SERVICES
        ],
    }, {
        "@type": "OfferCatalog",
        "name": _("Cennik warsztatu Serwis z Sercem"),
        "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": _(n), "provider": {"@id": SITE + "/#warsztat"}},
             "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "PLN", ("minPrice" if od else "price"): v}}
            for _g, items in PRICES for n, v, od in items
        ],
    }]


# ---------------------------------------------------------------- DLA FIRM
FIRM_FEATURES = [
    ("doc", "Faktura VAT na firmę", "Rozliczenie na firmę i przejrzysta specyfikacja wykonanych prac oraz części."),
    ("eye", "Akceptacja kosztów", "Przed każdą naprawą dzwonimy i ustalamy koszt. Bez zgody nic nie robimy."),
    ("calendar", "Planowanie przeglądów", "Pomagamy zaplanować serwis okresowy całej floty, żeby auta nie wypadały z pracy."),
    ("user", "Jeden kontakt", "Kontaktujesz się z jedną osobą, która zna Wasze auta i ich historię."),
    ("wrench", "Kompleksowa obsługa", "Od wymiany oleju, przez hamulce i zawieszenie, po mechanikę silnikową."),
    ("shield", "Indywidualne warunki", "Warunki współpracy dopasowujemy do wielkości floty i potrzeb firmy."),
]

FIRM_SCOPE = [
    "Serwis okresowy i wymiana oleju według zaleceń producenta",
    "Diagnostyka komputerowa i mechaniczna",
    "Naprawa hamulców i zawieszenia",
    "Mechanika silnikowa, rozrząd",
    "Drobne naprawy pokolizyjne",
    "Diagnostyka aut przed zakupem do floty",
]

FIRM_STEPS = [
    ("Kontakt", "Napisz lub zadzwoń i powiedz, ile macie aut i czego potrzebujecie."),
    ("Propozycja", "Przygotujemy warunki współpracy dopasowane do Waszej firmy."),
    ("Pierwsze auto", "Przyjmujemy pierwszy samochód, żebyście mogli sprawdzić, jak pracujemy."),
    ("Stała obsługa", "Dbamy o Wasze auta na bieżąco, a Wy skupiacie się na biznesie."),
]


def dla_firm(r):
    feats = "\n".join(f'      <div class="feature"><span class="feature__icon">{ICONS[i]}</span><h3>{_(h)}</h3><p>{_(p)}</p></div>' for i, h, p in FIRM_FEATURES)
    scope = "\n".join(f"        <li>{_(s)}</li>" for s in FIRM_SCOPE)
    return f'''<section class="hero hero--small">
  {img(r, "serwis-klimatyzacji-wroclaw", "", "hero__bg hero__bg--przytnij", "100vw", lazy=False)}
  <div class="container">
    <h1>{_("Serwis samochodów firmowych i flot we Wrocławiu")}</h1>
    <p>{_("Współpracujemy z firmami. Zajmiemy się Waszymi autami tak, żeby jak najmniej czasu stały w warsztacie, a Ty zawsze wiedział, ile to kosztuje.")}</p>
    <div class="btn-row">
      <a class="btn btn--red" href="#rezerwacja">{_("Zapytaj o współpracę")}</a>
      <a class="btn btn--ghost" href="tel:{PHONE_RAW}">{ICONS["phone"]} {_("Zadzwoń")}</a>
      <a class="btn btn--ghost" href="{WA}" target="_blank" rel="noopener">{ICONS["whatsapp"]} WhatsApp</a>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="korzysci-h">
  <div class="container">
    <div class="center">
      <h2 id="korzysci-h">{_("Co zyskuje Twoja firma")}</h2>
      <p class="lead">{_("Masz pytania odnośnie współpracy? Skontaktuj się z nami, wszystko wyjaśnimy i zaproponujemy najlepsze warunki.")}</p>
    </div>
    <div class="grid grid--3" style="margin-top:2.5rem">
{feats}
    </div>
  </div>
</section>

<section class="section section--soft" aria-labelledby="zakres-h">
  <div class="container grid grid--2">
    {img(r, "honda-civic-naprawa-zawieszenia", _("Samochód na stanowisku warsztatowym podczas naprawy – serwis floty firmowej"), "photo")}
    <div>
      <h2 id="zakres-h">{_("Czym zajmiemy się w Waszych autach")}</h2>
      <ul class="checklist">
{scope}
      </ul>
      <a class="btn btn--red" href="{L(r, "uslugi")}">{_("Zobacz wszystkie usługi")}</a>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="wspolpraca-h">
  <div class="container">
    <div class="center"><h2 id="wspolpraca-h">{_("Współpraca krok po kroku")}</h2></div>
    <ol class="steps">
{steps(FIRM_STEPS, "krok")}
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

LEGAL = "Serwis Z Sercem Sp. z o.o., ul. Św. Mikołaja 8 lok. 11/208, 50-125 Wrocław<br>NIP 8971974631 · KRS 0001249107 · REGON 545051886"


def o_nas(r):
    figs = "".join(f'<figure>{img(r, n, _(a), sizes="(max-width: 760px) 50vw, 25vw")}</figure>' for n, a in GALLERY)
    return f'''<section class="hero hero--small">
  {img(r, "remont-bloku-silnika", "", "hero__bg", "100vw", lazy=False)}
  <div class="container">
    <h1>{_("O nas")}<span class="h1-sub">{_("Profesjonaliści, którzy znają się na swojej pracy")}</span></h1>
    <p>{_("Doświadczenie i wiedza to podstawa. Nie szukamy szybkich rozwiązań. Szukamy prawdziwej przyczyny usterki.")}</p>
    {btns(r)}
  </div>
</section>

<section class="section" aria-labelledby="kim-h">
  <div class="container grid grid--2">
    <div>
      <h2 id="kim-h">{_("Naprawiamy tam, gdzie inni się poddali")}</h2>
      <p>{_("Często trafiają do nas auta po kilku nieudanych naprawach w innych warsztatach. Dlatego zawsze zaczynamy od dokładnej diagnozy i szukamy źródła problemu, a nie tylko jego objawów.")}</p>
      <p>{_("Kiedy części są niedostępne, korzystamy z druku 3D: odtwarzamy brakujące elementy lub projektujemy własne.")}</p>
      <p>{_("Każda naprawa to inny przypadek. Zaufaj naszej pracy.")}</p>
      <ul class="checklist">
        <li>{_("Certyfikowane części w rozsądnych cenach")}</li>
        <li>{_("Żadnych zbędnych usług")}</li>
        <li>{_("Zawsze mówimy, co zagraża bezpieczeństwu na drodze")}</li>
      </ul>
    </div>
    {img(r, "silnik-alfa-romeo-v6", _("Mechanik Serwis z Sercem podczas serwisu silnika Alfa Romeo V6"), "photo photo--tall")}
  </div>
</section>

<section class="section section--soft" id="galeria" aria-labelledby="galeria-h">
  <div class="container">
    <div class="center"><h2 id="galeria-h">{_("Zaufaj naszej pracy")}</h2><p class="lead">{_("Kilka napraw, które wykonaliśmy w naszym warsztacie we Wrocławiu.")}</p></div>
    <div class="gallery" style="margin-top:2rem">{figs}</div>
  </div>
</section>

<section class="section" aria-labelledby="dane-h">
  <div class="container">
    <h2 id="dane-h">{_("Dane firmy")}</h2>
    <p class="legal">{LEGAL}</p>
  </div>
</section>

{form_section(r)}'''


# ---------------------------------------------------------------- KONTAKT
def kontakt(r):
    return f'''<section class="hero hero--small">
  {img(r, "bmw-po-naprawie", "", "hero__bg", "100vw", lazy=False)}
  <div class="container">
    <h1>{_("Kontakt")}<span class="h1-sub">{_("Warsztat samochodowy Serwis z Sercem, Wrocław")}</span></h1>
    <p>{_("Jesteśmy zawsze otwarci na kontakt. Zadzwoń, napisz albo przyjedź. Łatwo nas znaleźć.")}</p>
    {btns(r)}
  </div>
</section>

{location_section(r)}
{form_section(r)}

<section class="section" aria-labelledby="dane-h">
  <div class="container">
    <h2 id="dane-h">{_("Dane firmy")}</h2>
    <p class="legal">{LEGAL}</p>
    <div class="btn-row" style="margin-top:1rem">
      <a class="btn btn--ghost" href="{FB}" target="_blank" rel="noopener">{ICONS["facebook"]} Facebook</a>
      <a class="btn btn--ghost" href="{IG}" target="_blank" rel="noopener">{ICONS["instagram"]} Instagram</a>
    </div>
  </div>
</section>'''


def not_found(r):
    return f'''<section class="hero hero--small"><div class="container">
    <h1>Nie znaleziono strony</h1>
    <p>Ta strona nie istnieje albo została przeniesiona.</p>
    <div class="btn-row"><a class="btn btn--red" href="/">Strona główna</a><a class="btn btn--ghost" href="tel:{PHONE_RAW}">{ICONS["phone"]} Zadzwoń</a></div>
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


# Tytuły i opisy stron (po polsku; tłumaczenia w _tools/tlumaczenia)
PAGES = [
    ("index", "Warsztat samochodowy Wrocław – mechanik | Serwis z Sercem",
     "Serwis z Sercem – warsztat samochodowy we Wrocławiu (Fabryczna 10). Serwis okresowy, wymiana oleju, hamulce, zawieszenie, diagnostyka przed zakupem. Wycena przed naprawą. ☎ 500 450 121",
     home, faq_schema),
    ("uslugi", "Usługi i ceny – warsztat samochodowy Wrocław | Serwis z Sercem",
     "Mechanika silnikowa, hamulce, zawieszenie, serwis okresowy, diagnostyka przed zakupem, naprawy pokolizyjne i detailing we Wrocławiu. Certyfikowane części, uczciwe ceny.",
     uslugi, uslugi_schema),
    ("dla-firm", "Serwis aut firmowych i flot Wrocław | Serwis z Sercem",
     "Obsługa samochodów firmowych i flot we Wrocławiu: serwis okresowy, naprawy, diagnostyka, faktura VAT i akceptacja kosztów przed naprawą. Zapytaj o warunki współpracy.",
     dla_firm, None),
    ("o-nas", "O nas – mechanik z doświadczeniem, Wrocław | Serwis z Sercem",
     "Poznaj Serwis z Sercem: doświadczeni mechanicy z Wrocławia, którzy szukają prawdziwej przyczyny usterki. Zobacz galerię naszych napraw.",
     o_nas, None),
    ("kontakt", "Kontakt – warsztat samochodowy Wrocław, Fabryczna 10 | Serwis z Sercem",
     "Serwis z Sercem, Fabryczna 10/B7, 53-609 Wrocław. Tel. +48 500 450 121, pn–pt 8:00–17:00. Umów wizytę telefonicznie, przez WhatsApp lub Telegram.",
     kontakt, None),
]
PRIORITY = {"index": "1.0", "uslugi": "0.9", "dla-firm": "0.8", "kontakt": "0.7", "o-nas": "0.6"}
LASTMOD = "2026-12-21"  # zmień przy większej zmianie treści


def sitemap():
    rows = []
    for lang in LANGS:
        for key, *_x in PAGES:
            alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}/{path_of(l, key)}"/>' for l in LANGS)
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{path_of("pl", key)}"/>'
            prio = PRIORITY[key] if lang == "pl" else f"{float(PRIORITY[key]) - 0.1:.1f}"
            rows.append(f'  <url>\n    <loc>{SITE}/{path_of(lang, key)}</loc>\n    <lastmod>{LASTMOD}</lastmod>\n    <priority>{prio}</priority>{alts}\n  </url>')
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    print("zapisano sitemap.xml")


if __name__ == "__main__":
    load_translations()
    for LANG in LANGS:
        for key, title, desc, body, schema in PAGES:
            page(key, _(title), _(desc), body, schema)
    LANG = "pl"
    page(None, "Nie znaleziono strony | Serwis z Sercem",
         "Strona nie istnieje. Przejdź na stronę główną warsztatu Serwis z Sercem we Wrocławiu.", not_found, path="404.html")
    if not PREVIEW:
        sitemap()
        redirect("uslugi-warsztat-samochowy-wroclaw", "uslugi/")
        redirect("o-nas-warsztat-samochodowy-wroclaw", "o-nas/")
        redirect("kontakt-warsztat-samochodowy-wroclaw", "kontakt/")
    for lang in LANGS[1:]:
        unused = [k for k in TR[lang] if k not in USED.get(lang, set())]
        if unused:
            print(f"\nUwaga ({lang}): nieużywane tłumaczenia: {len(unused)}", file=sys.stderr)
            for s in unused:
                print("  " + json.dumps(s, ensure_ascii=False), file=sys.stderr)
    if MISSING:
        for lang, items in MISSING.items():
            uniq = list(dict.fromkeys(items))
            print(f"\nBRAK TŁUMACZEŃ ({lang}): {len(uniq)}", file=sys.stderr)
            for s in uniq:
                print("  " + json.dumps(s, ensure_ascii=False), file=sys.stderr)
        sys.exit(1)
