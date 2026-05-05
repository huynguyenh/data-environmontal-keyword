# Word Count Report: https://www.crowndigital.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,473
- **env_word_count:** 12
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://www.crowndigital.io/](https://www.crowndigital.io/)

## Sources cited (pages crawled)

1. [https://crowndigital.io/](https://crowndigital.io/) — `en`, 240 tokens, 0 env hits
2. [https://crowndigital.io/about](https://crowndigital.io/about) — `en`, 1,151 tokens, 7 env hits — keywords: `environments`×4, `waste`×1, `eco-friendly`×1, `environment`×1
3. [https://crowndigital.io/post/with-ella-crown-coffee-is-transparent-about-its-robot-barista-ambitions](https://crowndigital.io/post/with-ella-crown-coffee-is-transparent-about-its-robot-barista-ambitions) — `en`, 503 tokens, 0 env hits
4. [https://crowndigital.io/copy-of-about-us](https://crowndigital.io/copy-of-about-us) — `en`, 253 tokens, 0 env hits
5. [https://crowndigital.io/ella-franchise](https://crowndigital.io/ella-franchise) — `en`, 441 tokens, 0 env hits
6. [https://crowndigital.io/ella-for-offices](https://crowndigital.io/ella-for-offices) — `en`, 344 tokens, 1 env hits — keywords: `environment`×1
7. [https://crowndigital.io/coffee-machines](https://crowndigital.io/coffee-machines) — `en`, 156 tokens, 0 env hits
8. [https://crowndigital.io/newsroom](https://crowndigital.io/newsroom) — `en`, 733 tokens, 0 env hits
9. [https://crowndigital.io/invest-ella](https://crowndigital.io/invest-ella) — `en`, 539 tokens, 0 env hits
10. [https://crowndigital.io/ella-for-retails](https://crowndigital.io/ella-for-retails) — `en`, 412 tokens, 2 env hits — keywords: `environments`×1, `energy`×1
11. [https://crowndigital.io/ella-for-events](https://crowndigital.io/ella-for-events) — `en`, 519 tokens, 0 env hits
12. [https://crowndigital.io/ella](https://crowndigital.io/ella) — `en`, 347 tokens, 1 env hits — keywords: `environments`×1
13. [https://crowndigital.io/post/ella-global-pioneer-program-partnership](https://crowndigital.io/post/ella-global-pioneer-program-partnership) — `en`, 225 tokens, 0 env hits
14. [https://crowndigital.io/news-and-resources](https://crowndigital.io/news-and-resources) — `en`, 396 tokens, 1 env hits — keywords: `environments`×1
15. [https://crowndigital.io/post/ella-at-gitex-technology-week-2021](https://crowndigital.io/post/ella-at-gitex-technology-week-2021) — `en`, 214 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 7
- `environment` × 2
- `waste` × 1
- `eco-friendly` × 1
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
