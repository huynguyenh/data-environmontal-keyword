# Word Count Report: https://www.khariscapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,678
- **env_word_count:** 13
- **env_orientation_raw:** 0.49%

## Multi-language alternates declared by site

- `en` → [https://khariscapital.com/](https://khariscapital.com/)

## Sources cited (pages crawled)

1. [https://khariscapital.com/](https://khariscapital.com/) — `en`, 180 tokens, 0 env hits
2. [https://khariscapital.com/messages/our-values](https://khariscapital.com/messages/our-values) — `en`, 111 tokens, 0 env hits
3. [https://khariscapital.com/our-values](https://khariscapital.com/our-values) — `en`, 109 tokens, 0 env hits
4. [https://khariscapital.com/platforms-funds](https://khariscapital.com/platforms-funds) — `en`, 51 tokens, 0 env hits
5. [https://khariscapital.com/team](https://khariscapital.com/team) — `en`, 136 tokens, 0 env hits
6. [https://khariscapital.com/messages/europes-deal-by-deal-leader](https://khariscapital.com/messages/europes-deal-by-deal-leader) — `en`, 105 tokens, 0 env hits
7. [https://khariscapital.com/messages/creating-market-leaders-through-scalable-growth](https://khariscapital.com/messages/creating-market-leaders-through-scalable-growth) — `en`, 130 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://khariscapital.com/portfolio](https://khariscapital.com/portfolio) — `en`, 82 tokens, 0 env hits
9. [https://khariscapital.com/funds/qsrp](https://khariscapital.com/funds/qsrp) — `en`, 377 tokens, 0 env hits
10. [https://khariscapital.com/funds/foodmaker](https://khariscapital.com/funds/foodmaker) — `en`, 226 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://khariscapital.com/funds/gdg](https://khariscapital.com/funds/gdg) — `en`, 145 tokens, 0 env hits
12. [https://khariscapital.com/funds/valtech](https://khariscapital.com/funds/valtech) — `en`, 131 tokens, 0 env hits
13. [https://khariscapital.com/funds/kharis-foodtech-fund](https://khariscapital.com/funds/kharis-foodtech-fund) — `en`, 543 tokens, 10 env hits — keywords: `environmental`×3, `sustainable`×3, `sustainability`×2, `emissions`×1, `waste`×1
14. [https://khariscapital.com/team/eric-melloul](https://khariscapital.com/team/eric-melloul) — `en`, 167 tokens, 0 env hits
15. [https://khariscapital.com/team/daniel-grossman](https://khariscapital.com/team/daniel-grossman) — `en`, 185 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 5
- `sustainability` × 3
- `environmental` × 3
- `emissions` × 1
- `waste` × 1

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
