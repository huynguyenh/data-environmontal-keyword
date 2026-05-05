# Word Count Report: https://www.wintermute.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,936
- **env_word_count:** 2
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://wintermute.com/](https://wintermute.com/)

## Sources cited (pages crawled)

1. [https://wintermute.com/](https://wintermute.com/) — `en`, 948 tokens, 1 env hits — keywords: `energy`×1
2. [https://wintermute.com/opinions/bitcoin-and-the-fomc-what-past-25-bp-cuts-tell-us-about-tomorrow](https://wintermute.com/opinions/bitcoin-and-the-fomc-what-past-25-bp-cuts-tell-us-about-tomorrow) — `en`, 39 tokens, 0 env hits
3. [https://wintermute.com/company](https://wintermute.com/company) — `en`, 1,653 tokens, 0 env hits
4. [https://wintermute.com/otc/tailored-products](https://wintermute.com/otc/tailored-products) — `en`, 285 tokens, 0 env hits
5. [https://wintermute.com/company/opportunities](https://wintermute.com/company/opportunities) — `en`, 665 tokens, 0 env hits
6. [https://wintermute.com/ventures/portfolio](https://wintermute.com/ventures/portfolio) — `en`, 383 tokens, 0 env hits
7. [https://wintermute.com/insights](https://wintermute.com/insights) — `en`, 2,252 tokens, 0 env hits
8. [https://wintermute.com/algorithmic-trading](https://wintermute.com/algorithmic-trading) — `en`, 294 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://wintermute.com/api](https://wintermute.com/api) — `en`, 149 tokens, 0 env hits
10. [https://wintermute.com/events](https://wintermute.com/events) — `en`, 1,573 tokens, 0 env hits
11. [https://wintermute.com/modern-slavery-statement](https://wintermute.com/modern-slavery-statement) — `en`, 488 tokens, 0 env hits
12. [https://wintermute.com/otc/options](https://wintermute.com/otc/options) — `en`, 376 tokens, 0 env hits
13. [https://wintermute.com/otc](https://wintermute.com/otc) — `en`, 1,218 tokens, 0 env hits
14. [https://wintermute.com/otc/forwards](https://wintermute.com/otc/forwards) — `en`, 236 tokens, 0 env hits
15. [https://wintermute.com/otc/cfds](https://wintermute.com/otc/cfds) — `en`, 1,377 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 1
- `sustainable` × 1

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
