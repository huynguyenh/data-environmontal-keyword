# Word Count Report: https://www.abstract.money

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,110
- **env_word_count:** 11
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://docs.abstract.money/](https://docs.abstract.money/)

## Sources cited (pages crawled)

1. [https://docs.abstract.money/](https://docs.abstract.money/) — `en`, 376 tokens, 0 env hits
2. [https://docs.abstract.money/5_platform/4_account_console.html](https://docs.abstract.money/5_platform/4_account_console.html) — `en`, 396 tokens, 0 env hits
3. [https://docs.abstract.money/5_platform/8_modules.html](https://docs.abstract.money/5_platform/8_modules.html) — `en`, 733 tokens, 0 env hits
4. [https://docs.abstract.money/5_platform/3_account_creation.html](https://docs.abstract.money/5_platform/3_account_creation.html) — `en`, 264 tokens, 0 env hits
5. [https://docs.abstract.money/1_products/index.html](https://docs.abstract.money/1_products/index.html) — `en`, 146 tokens, 0 env hits
6. [https://docs.abstract.money/5_platform/2_registry.html](https://docs.abstract.money/5_platform/2_registry.html) — `en`, 326 tokens, 0 env hits
7. [https://docs.abstract.money/1_products/4_abstract_js.html](https://docs.abstract.money/1_products/4_abstract_js.html) — `en`, 149 tokens, 0 env hits
8. [https://docs.abstract.money/5_platform/6_monetization.html](https://docs.abstract.money/5_platform/6_monetization.html) — `en`, 242 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://docs.abstract.money/5_platform/index.html](https://docs.abstract.money/5_platform/index.html) — `en`, 193 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
10. [https://docs.abstract.money/5_platform/5_module_factory.html](https://docs.abstract.money/5_platform/5_module_factory.html) — `en`, 463 tokens, 0 env hits
11. [https://docs.abstract.money/1_products/2_abstract_app_template.html](https://docs.abstract.money/1_products/2_abstract_app_template.html) — `en`, 150 tokens, 0 env hits
12. [https://docs.abstract.money/1_products/1_cw_orchestrator.html](https://docs.abstract.money/1_products/1_cw_orchestrator.html) — `en`, 281 tokens, 2 env hits — keywords: `environment`×2
13. [https://docs.abstract.money/5_platform/1_ans.html](https://docs.abstract.money/5_platform/1_ans.html) — `en`, 597 tokens, 0 env hits
14. [https://docs.abstract.money/releases/CHANGELOG.html](https://docs.abstract.money/releases/CHANGELOG.html) — `en`, 2,157 tokens, 2 env hits — keywords: `environment`×2
15. [https://docs.abstract.money/4_get_started/2_installation.html](https://docs.abstract.money/4_get_started/2_installation.html) — `en`, 637 tokens, 4 env hits — keywords: `environment`×4

## Env-word breakdown (matched, in original language)

- `environment` × 8
- `sustainability` × 2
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
