# Word Count Report: https://www.pfrventures.pl

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pl
- **languages_available:** pl, en (primary: `pl`)
- **translated:** 0
- **total_word_count:** 15,360
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `pl` → [https://pfrventures.pl/](https://pfrventures.pl/)
- `en` → [https://pfrventures.pl/en](https://pfrventures.pl/en)

## Sources cited (pages crawled)

1. [https://pfrventures.pl/](https://pfrventures.pl/) — `pl`, 907 tokens, 0 env hits
2. [https://pfrventures.pl/artykul/transakcje-na-polskim-rynku-vc-w-q2-2025](https://pfrventures.pl/artykul/transakcje-na-polskim-rynku-vc-w-q2-2025) — `pl`, 565 tokens, 0 env hits
3. [https://pfrventures.pl/artykul/pfr-ventures-inwestuje-w-movens-capital](https://pfrventures.pl/artykul/pfr-ventures-inwestuje-w-movens-capital) — `pl`, 641 tokens, 1 env hits — keywords: `climate`×1
4. [https://pfrventures.pl/artykul/transakcje-na-polskim-rynku-vc-w-2025](https://pfrventures.pl/artykul/transakcje-na-polskim-rynku-vc-w-2025) — `pl`, 772 tokens, 0 env hits
5. [https://pfrventures.pl/ochrona-sygnalistow](https://pfrventures.pl/ochrona-sygnalistow) — `pl`, 523 tokens, 0 env hits
6. [https://pfrventures.pl/program-dla-vc/pfr-otwarte-innowacje](https://pfrventures.pl/program-dla-vc/pfr-otwarte-innowacje) — `pl`, 4,656 tokens, 0 env hits
7. [https://pfrventures.pl/aktualnosci](https://pfrventures.pl/aktualnosci) — `pl`, 260 tokens, 0 env hits
8. [https://pfrventures.pl/artykul/pfr-deep-tech-600-mln-pln-na-inwestycje-w-zaawansowane-technologie](https://pfrventures.pl/artykul/pfr-deep-tech-600-mln-pln-na-inwestycje-w-zaawansowane-technologie) — `pl`, 700 tokens, 0 env hits
9. [https://pfrventures.pl/artykul/rada-nadzorcza-pfr-ventures-powolala-nowy-zarzad-spolki](https://pfrventures.pl/artykul/rada-nadzorcza-pfr-ventures-powolala-nowy-zarzad-spolki) — `pl`, 348 tokens, 0 env hits
10. [https://pfrventures.pl/program-dla-vc/pfr-biznest](https://pfrventures.pl/program-dla-vc/pfr-biznest) — `pl`, 2,585 tokens, 0 env hits
11. [https://pfrventures.pl/artykul/transakcje-na-polskim-rynku-vc-w-q1-2022](https://pfrventures.pl/artykul/transakcje-na-polskim-rynku-vc-w-q1-2022) — `pl`, 527 tokens, 0 env hits
12. [https://pfrventures.pl/zrodla-finansowania](https://pfrventures.pl/zrodla-finansowania) — `pl`, 1,037 tokens, 0 env hits
13. [https://pfrventures.pl/en](https://pfrventures.pl/en) — `en`, 780 tokens, 0 env hits
14. [https://pfrventures.pl/artykul/transakcje-na-polskim-rynku-vc-w-q2-2022](https://pfrventures.pl/artykul/transakcje-na-polskim-rynku-vc-w-q2-2022) — `pl`, 565 tokens, 0 env hits
15. [https://pfrventures.pl/kariera](https://pfrventures.pl/kariera) — `pl`, 494 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 1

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
