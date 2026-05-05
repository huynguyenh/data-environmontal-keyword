# Word Count Report: https://www.optimism.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 21,623
- **env_word_count:** 12
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://optimism.io/](https://optimism.io/)

## Sources cited (pages crawled)

1. [https://optimism.io/](https://optimism.io/) — `en`, 829 tokens, 0 env hits
2. [https://optimism.io/learn-more](https://optimism.io/learn-more) — `en`, 37 tokens, 0 env hits
3. [https://optimism.io/blog](https://optimism.io/blog) — `en`, 14,829 tokens, 3 env hits — keywords: `sustainable`×3
4. [https://optimism.io/brand](https://optimism.io/brand) — `en`, 140 tokens, 0 env hits
5. [https://optimism.io/community-agreement](https://optimism.io/community-agreement) — `en`, 2,387 tokens, 0 env hits
6. [https://optimism.io/collective](https://optimism.io/collective) — `en`, 858 tokens, 3 env hits — keywords: `preserving`×2, `environment`×1
7. [https://optimism.io/actions](https://optimism.io/actions) — `en`, 262 tokens, 4 env hits — keywords: `environments`×4
8. [https://optimism.io/fintech](https://optimism.io/fintech) — `en`, 417 tokens, 0 env hits
9. [https://optimism.io/centralized-exchanges](https://optimism.io/centralized-exchanges) — `en`, 400 tokens, 0 env hits
10. [https://optimism.io/op-enterprise](https://optimism.io/op-enterprise) — `en`, 559 tokens, 1 env hits — keywords: `environments`×1
11. [https://optimism.io/build](https://optimism.io/build) — `en`, 196 tokens, 0 env hits
12. [https://optimism.io/op-stack](https://optimism.io/op-stack) — `en`, 333 tokens, 0 env hits
13. [https://optimism.io/learn-more?utm_source=actions_product_site&utm_medium=actions_site&utm_id=actions&variant=actions](https://optimism.io/learn-more?utm_source=actions_product_site&utm_medium=actions_site&utm_id=actions&variant=actions) — `en`, 37 tokens, 0 env hits
14. [https://optimism.io/scalingsummit](https://optimism.io/scalingsummit) — `en`, 302 tokens, 1 env hits — keywords: `waterloo`×1
15. [https://optimism.io/learn-more?variant=enterprise-2](https://optimism.io/learn-more?variant=enterprise-2) — `en`, 37 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 5
- `sustainable` × 3
- `preserving` × 2
- `environment` × 1
- `waterloo` × 1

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
