# Word Count Report: https://www.robinhood.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,689
- **env_word_count:** 2
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://robinhood.com/gb/en/](https://robinhood.com/gb/en/)

## Sources cited (pages crawled)

1. [https://robinhood.com/us/en](https://robinhood.com/us/en) — `en`, 330 tokens, 0 env hits
2. [https://robinhood.com/us/en/about/trading](https://robinhood.com/us/en/about/trading) — `en`, 343 tokens, 0 env hits
3. [https://robinhood.com/us/en/about-us](https://robinhood.com/us/en/about-us) — `en`, 639 tokens, 1 env hits — keywords: `energy`×1
4. [https://robinhood.com/us/en/about/options](https://robinhood.com/us/en/about/options) — `en`, 440 tokens, 0 env hits
5. [https://robinhood.com/us/en/about/crypto](https://robinhood.com/us/en/about/crypto) — `en`, 835 tokens, 0 env hits
6. [https://robinhood.com/us/en/about/trading?utm_term=0625_tradinga_9texp](https://robinhood.com/us/en/about/trading?utm_term=0625_tradinga_9texp) — `en`, 343 tokens, 0 env hits
7. [https://robinhood.com/us/en/about/futures](https://robinhood.com/us/en/about/futures) — `en`, 344 tokens, 1 env hits — keywords: `energy`×1
8. [https://robinhood.com/us/en/about/retirement](https://robinhood.com/us/en/about/retirement) — `en`, 3,127 tokens, 0 env hits
9. [https://robinhood.com/eu/en/about/crypto](https://robinhood.com/eu/en/about/crypto) — `en`, 298 tokens, 0 env hits
10. [https://robinhood.com/eu/de/about/crypto](https://robinhood.com/eu/de/about/crypto) — `de`, 334 tokens, 0 env hits
11. [https://robinhood.com/eu/es/about/crypto](https://robinhood.com/eu/es/about/crypto) — `es`, 346 tokens, 0 env hits
12. [https://robinhood.com/eu/fr/about/crypto](https://robinhood.com/eu/fr/about/crypto) — `fr`, 387 tokens, 0 env hits
13. [https://robinhood.com/eu/it/about/crypto](https://robinhood.com/eu/it/about/crypto) — `it`, 319 tokens, 0 env hits
14. [https://robinhood.com/eu/lt/about/crypto](https://robinhood.com/eu/lt/about/crypto) — `lt`, 294 tokens, 0 env hits
15. [https://robinhood.com/eu/nl/about/crypto](https://robinhood.com/eu/nl/about/crypto) — `nl`, 310 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2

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
