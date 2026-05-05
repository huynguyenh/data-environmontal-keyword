# Word Count Report: https://www.lbanklabs.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,402
- **env_word_count:** 11
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://lbanklabs.com/](https://lbanklabs.com/)

## Sources cited (pages crawled)

1. [https://lbanklabs.com/](https://lbanklabs.com/) — `en`, 477 tokens, 0 env hits
2. [https://lbanklabs.com/portfolio](https://lbanklabs.com/portfolio) — `en`, 507 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://lbanklabs.com/submit](https://lbanklabs.com/submit) — `en`, 83 tokens, 0 env hits
4. [https://lbanklabs.com/fof](https://lbanklabs.com/fof) — `en`, 103 tokens, 0 env hits
5. [https://lbanklabs.com/media](https://lbanklabs.com/media) — `en`, 388 tokens, 0 env hits
6. [https://lbanklabs.com/talent](https://lbanklabs.com/talent) — `en`, 157 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://lbanklabs.com/research](https://lbanklabs.com/research) — `en`, 124 tokens, 0 env hits
8. [https://lbanklabs.com/blogs/renaissance-of-bitcoin-scaling-v-runes-protocol](https://lbanklabs.com/blogs/renaissance-of-bitcoin-scaling-v-runes-protocol) — `en`, 4,786 tokens, 3 env hits — keywords: `sustainable`×1, `sustainability`×1, `preserve`×1
9. [https://lbanklabs.com/blogs/top-10-trending-memecoins-of-2024](https://lbanklabs.com/blogs/top-10-trending-memecoins-of-2024) — `en`, 3,777 tokens, 6 env hits — keywords: `ecological`×1, `water`×1, `environments`×1, `environmental`×1, `conservation`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `sustainability` × 1
- `preserve` × 1
- `ecological` × 1
- `water` × 1
- `environments` × 1
- `environmental` × 1
- `conservation` × 1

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
