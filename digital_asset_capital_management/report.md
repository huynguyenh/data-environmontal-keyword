# Word Count Report: https://www.dacm.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,114
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://dacm.io/](https://dacm.io/)

## Sources cited (pages crawled)

1. [https://dacm.io/](https://dacm.io/) — `en`, 336 tokens, 0 env hits
2. [https://dacm.io/about-us](https://dacm.io/about-us) — `en`, 486 tokens, 1 env hits — keywords: `environments`×1
3. [https://dacm.io/dacm-insights](https://dacm.io/dacm-insights) — `en`, 331 tokens, 0 env hits
4. [https://dacm.io/insights-1](https://dacm.io/insights-1) — `en`, 331 tokens, 0 env hits
5. [https://dacm.io/crypto-current](https://dacm.io/crypto-current) — `en`, 911 tokens, 0 env hits
6. [https://dacm.io/home](https://dacm.io/home) — `en`, 336 tokens, 0 env hits
7. [https://dacm.io/in-the-media](https://dacm.io/in-the-media) — `en`, 151 tokens, 0 env hits
8. [https://dacm.io/our-funds-1](https://dacm.io/our-funds-1) — `en`, 11 tokens, 0 env hits
9. [https://dacm.io/insights](https://dacm.io/insights) — `en`, 1,465 tokens, 0 env hits
10. [https://dacm.io/insights?offset=1760059500454](https://dacm.io/insights?offset=1760059500454) — `en`, 1,778 tokens, 3 env hits — keywords: `sustainable`×2, `watershed`×1
11. [https://dacm.io/insights?offset=1759283940254&reversePaginate=true](https://dacm.io/insights?offset=1759283940254&reversePaginate=true) — `en`, 1,465 tokens, 0 env hits
12. [https://dacm.io/insights?offset=1737004020279](https://dacm.io/insights?offset=1737004020279) — `en`, 44 tokens, 0 env hits
13. [https://dacm.io/insights?offset=1723096800191&reversePaginate=true](https://dacm.io/insights?offset=1723096800191&reversePaginate=true) — `en`, 1,465 tokens, 0 env hits
14. [https://dacm.io/insights?offset=1771216859489&reversePaginate=true](https://dacm.io/insights?offset=1771216859489&reversePaginate=true) — `en`, 4 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `environments` × 1
- `watershed` × 1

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
