# Word Count Report: https://oss.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,798
- **env_word_count:** 10
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `en` → [https://oss.capital/](https://oss.capital/)

## Sources cited (pages crawled)

1. [https://oss.capital/](https://oss.capital/) — `en`, 253 tokens, 0 env hits
2. [https://oss.capital/permissionless-innovation-with-joseph-jacks](https://oss.capital/permissionless-innovation-with-joseph-jacks) — `en`, 703 tokens, 2 env hits — keywords: `emission`×1, `emissions`×1
3. [https://oss.capital/news](https://oss.capital/news) — `en`, 703 tokens, 2 env hits — keywords: `emission`×1, `emissions`×1
4. [https://oss.capital/testimonial](https://oss.capital/testimonial) — `en`, 425 tokens, 0 env hits
5. [https://oss.capital/team](https://oss.capital/team) — `en`, 77 tokens, 0 env hits
6. [https://oss.capital/portfolio](https://oss.capital/portfolio) — `en`, 212 tokens, 0 env hits
7. [https://oss.capital/nocodb-takes-on-airtable-with-open-source-no-code-platform-that-connects-to-production-databases](https://oss.capital/nocodb-takes-on-airtable-with-open-source-no-code-platform-that-connects-to-production-databases) — `en`, 703 tokens, 2 env hits — keywords: `emission`×1, `emissions`×1
8. [https://oss.capital/oss-capitals-vision-for-open-source-software](https://oss.capital/oss-capitals-vision-for-open-source-software) — `en`, 703 tokens, 2 env hits — keywords: `emission`×1, `emissions`×1
9. [https://oss.capital/ieee-industry-standards-and-technology-organization-elects-heather-meeker-to-board](https://oss.capital/ieee-industry-standards-and-technology-organization-elects-heather-meeker-to-board) — `en`, 703 tokens, 2 env hits — keywords: `emission`×1, `emissions`×1
10. [https://oss.capital/testimonial/michael-jackson-remix](https://oss.capital/testimonial/michael-jackson-remix) — `en`, 49 tokens, 0 env hits
11. [https://oss.capital/testimonial/peer-richelsen-cal-com](https://oss.capital/testimonial/peer-richelsen-cal-com) — `en`, 56 tokens, 0 env hits
12. [https://oss.capital/testimonial/liyas-thomas-hoppscotch](https://oss.capital/testimonial/liyas-thomas-hoppscotch) — `en`, 76 tokens, 0 env hits
13. [https://oss.capital/testimonial/didier-lopes-openbb](https://oss.capital/testimonial/didier-lopes-openbb) — `en`, 40 tokens, 0 env hits
14. [https://oss.capital/testimonial/mayank-chhabra-umbrel](https://oss.capital/testimonial/mayank-chhabra-umbrel) — `en`, 41 tokens, 0 env hits
15. [https://oss.capital/testimonial/sascha-mojtahedi-parallel](https://oss.capital/testimonial/sascha-mojtahedi-parallel) — `en`, 54 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `emission` × 5
- `emissions` × 5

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
