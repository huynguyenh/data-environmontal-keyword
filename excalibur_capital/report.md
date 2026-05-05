# Word Count Report: https://www.excaliburcapital.pl

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pl
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 10,051
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Sources cited (pages crawled)

1. [https://excaliburcapital.pl/](https://excaliburcapital.pl/) — `pl`, 1,417 tokens, 1 env hits — keywords: `air`×1
2. [https://excaliburcapital.pl/en/home](https://excaliburcapital.pl/en/home) — `en`, 1,329 tokens, 1 env hits — keywords: `air`×1
3. [https://excaliburcapital.pl/en/about](https://excaliburcapital.pl/en/about) — `en`, 1,628 tokens, 2 env hits — keywords: `environments`×1, `energy`×1
4. [https://excaliburcapital.pl/doswiadczenie](https://excaliburcapital.pl/doswiadczenie) — `pl`, 31 tokens, 0 env hits
5. [https://excaliburcapital.pl/globalny-zasieg](https://excaliburcapital.pl/globalny-zasieg) — `pl`, 559 tokens, 0 env hits
6. [https://excaliburcapital.pl/uslugi](https://excaliburcapital.pl/uslugi) — `pl`, 366 tokens, 0 env hits
7. [https://excaliburcapital.pl/o-nas](https://excaliburcapital.pl/o-nas) — `pl`, 1,767 tokens, 0 env hits
8. [https://excaliburcapital.pl/kariera](https://excaliburcapital.pl/kariera) — `pl`, 322 tokens, 0 env hits
9. [https://excaliburcapital.pl/kontakt](https://excaliburcapital.pl/kontakt) — `mixed`, 15 tokens, 0 env hits
10. [https://excaliburcapital.pl/aktualnosci](https://excaliburcapital.pl/aktualnosci) — `pl`, 636 tokens, 0 env hits
11. [https://excaliburcapital.pl/en/services](https://excaliburcapital.pl/en/services) — `en`, 264 tokens, 0 env hits
12. [https://excaliburcapital.pl/en/services/sell-side-divestitures](https://excaliburcapital.pl/en/services/sell-side-divestitures) — `en`, 459 tokens, 0 env hits
13. [https://excaliburcapital.pl/en/services/buy-side-acquisitions](https://excaliburcapital.pl/en/services/buy-side-acquisitions) — `en`, 455 tokens, 0 env hits
14. [https://excaliburcapital.pl/en/services/demergers-and-spin-offs](https://excaliburcapital.pl/en/services/demergers-and-spin-offs) — `en`, 392 tokens, 0 env hits
15. [https://excaliburcapital.pl/en/services/joint-ventures-and-partnerships](https://excaliburcapital.pl/en/services/joint-ventures-and-partnerships) — `en`, 411 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 2
- `environments` × 1
- `energy` × 1

## Dictionaries used

**English (CATA/LIWC)** — exact terms and stem prefixes (`*` = wildcard):

```
air, carbon, climate, conservation, conserve, conserved, conserves, conserving, eco-friendly, energy, erosion, greenlife, landscaping, natural, sustainability, sustainable,
biofertilizer*, biogas*, contaminat*, eco-activis*, ecolog*, emission*, emit*, energy-efficien*, environment*, erod*, externalit*, fertilis*, fertiliz*, pollut*, preserv*, purifi*, re-charge*, recharge*, recycl*, salvag*, solar*, toxic*, unpollut*, unspoil*, wast*, water*
```

**Vietnamese (mirror)** — phrase-level entries, kept verbatim in original Vietnamese:

```
không khí, phân bón sinh học, phân hữu cơ, khí sinh học, biogas, carbon, các-bon, khí hậu, bảo tồn, bảo vệ, gìn giữ, ô nhiễm, nhiễm bẩn, nhiễm độc, nhà hoạt động môi trường, thân thiện môi trường, thân thiện với môi trường, sinh thái, hệ sinh thái, phát thải, khí thải, lượng khí thải, không phát thải, năng lượng, tiết kiệm năng lượng, hiệu quả năng lượng, môi trường, xói mòn, ăn mòn, ngoại tác, ngoại ứng, phân bón, cuộc sống xanh, sống xanh, lối sống xanh, tăng trưởng xanh, năng lượng xanh, kinh tế xanh, phát triển xanh, công nghệ xanh, chuyển đổi xanh, cảnh quan, tự nhiên, thiên nhiên, giữ gìn, lọc nước, làm sạch, thanh lọc, sạc lại, nạp lại, tái chế, tận thu, mặt trời, năng lượng mặt trời, điện mặt trời, pin mặt trời, bền vững, phát triển bền vững, độc hại, chất độc, không ô nhiễm, hoang sơ, nguyên sơ, chất thải, rác thải, lãng phí, phế thải, rác, rác hữu cơ, nước, nước sạch, nguồn nước
```

## Methodology

- Crawler: requests + BeautifulSoup, default max 15 pages, same-domain internal links only.
- Page selection: try `/sitemap.xml` first; if absent, BFS from homepage. Both prioritize URL hints (about, sustainability, impact, mission, products, etc.).
- Skipped paths: `/privacy`, `/terms`, `/cookie`, `/legal`, `/careers`, `/contact`, paginated `/news/page/N` and `/blog/YYYY/`, plus binary file extensions.
- Text extraction: strip `<script>`, `<style>`, `<nav>`, `<footer>`, `<header>`, `<form>`, then collapse whitespace.
- Tokenization: lowercase, regex `[a-z0-9]+(?:-[a-z0-9]+)*` (preserves hyphenated tokens like `eco-friendly`).
- Language detection: `langdetect` on first 5,000 chars of combined text. `mixed` if top language confidence < 0.7.
- English dictionary: 16 exact terms + 26 stem prefixes (sourced from Master list → Dictionary tab).
- Vietnamese dictionary: ~72 phrase-level entries (mirror of EN dict).
- Per-page language detection (`langdetect`); pages tagged `vi` use VN dict, `en` use EN dict, `mixed` use both.
- VN word segmentation: `underthesea` (proper word boundaries for multi-syllable words like `môi trường`).
- EN env match: token == exact entry, OR token starts with a stem prefix (e.g., `pollut*` matches `pollution`).
- VN env match: phrase substring with Unicode word boundaries; longest-first to avoid double-counting overlaps.
- Soft hyphens (U+00AD) and zero-width spaces stripped from both source text and dictionary.
