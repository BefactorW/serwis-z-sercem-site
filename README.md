# Serwis z Sercem – strona warsztatu

Nowa wersja strony https://www.serwiszsercem.pl (warsztat samochodowy, Wrocław).
Prosta strona statyczna (HTML + CSS + trochę JS) – działa na darmowym hostingu, np. GitHub Pages.

## Struktura

| Plik / folder | Co to jest |
|---|---|
| `index.html` | Strona główna (Home) |
| `uslugi/` | Usługi |
| `dla-firm/` | Dla Firm |
| `o-nas/` | O nas + galeria |
| `kontakt/` | Kontakt + mapa |
| `css/style.css` | Wygląd (kolory marki na górze pliku) |
| `js/main.js` | Menu na telefonie i formularz (wysyła przez WhatsApp / e-mail) |
| `img/` | Logo i zdjęcia (WebP, zmniejszone, bez danych GPS) |
| `sitemap.xml`, `robots.txt` | Dla Google |
| `uslugi-warsztat-samochowy-wroclaw/` itd. | Przekierowania ze starych adresów Webflow |
| `_tools/build.py` | Generator stron – wspólny nagłówek, stopka, teksty |

## Jak zmienić tekst

Teksty są w `_tools/build.py`. Po zmianie uruchom:

```
python3 _tools/build.py
```

## SEO

- Unikalny `title` i `description` na każdej stronie
- Dane strukturalne schema.org: `AutoRepair` (adres, godziny, telefon), `FAQPage`, `BreadcrumbList`, katalog usług
- Opisy `alt` po polsku dla wszystkich zdjęć, nazwy plików ze słowami kluczowymi
- `sitemap.xml`, `robots.txt`, adresy kanoniczne, Open Graph
- Lekkie zdjęcia WebP z wersją dla telefonów, leniwe ładowanie
