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
| `en/`, `de/`, `ru/`, `ua/` | Wersje angielska, niemiecka, rosyjska i ukraińska (generowane automatycznie) |
| `css/style.css` | Wygląd (kolory marki na górze pliku) |
| `js/main.js` | Menu na telefonie i formularz (wysyła przez WhatsApp / e-mail) |
| `img/` | Logo i zdjęcia (WebP, zmniejszone, bez danych GPS) |
| `sitemap.xml`, `robots.txt` | Dla Google |
| `uslugi-warsztat-samochowy-wroclaw/` itd. | Przekierowania ze starych adresów Webflow |
| `_tools/build.py` | Generator stron – wspólny nagłówek, stopka, teksty po polsku |
| `_tools/tlumaczenia/` | Tłumaczenia: `en.py`, `ru.py`, `uk.py` (słownik „tekst po polsku” → tłumaczenie) |

## Jak zmienić tekst

Teksty są w `_tools/build.py`. Po zmianie uruchom:

```
python3 _tools/build.py
```

## Języki

Polski jest głównym językiem (adresy bez prefiksu). Angielski jest pod `/en/`,
niemiecki pod `/de/`, rosyjski pod `/ru/`, ukraiński pod `/ua/`. Przełącznik języka jest w nagłówku
i prowadzi do tej samej strony w innym języku.

Gdy zmienisz tekst po polsku w `build.py`, dopisz to samo zdanie z tłumaczeniem
w plikach `_tools/tlumaczenia/*.py`. Jeśli czegoś brakuje, `build.py` wypisze
listę brakujących tłumaczeń i zakończy się błędem. Opinie klientów zostają
w oryginale (po polsku) we wszystkich wersjach.

## SEO

- Unikalny `title` i `description` na każdej stronie
- Dane strukturalne schema.org: `AutoRepair` (adres, godziny, telefon), `FAQPage`, `BreadcrumbList`, katalog usług
- Opisy `alt` po polsku dla wszystkich zdjęć, nazwy plików ze słowami kluczowymi
- `sitemap.xml` (generowany, ze wszystkimi językami), `robots.txt`, adresy kanoniczne, Open Graph
- `hreflang` na każdej stronie, żeby Google pokazywał właściwą wersję językową
- Lekkie zdjęcia WebP z wersją dla telefonów, leniwe ładowanie
