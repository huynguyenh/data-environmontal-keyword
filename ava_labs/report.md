# Word Count Report: https://www.avalabs.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,258
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://avalabs.org/](https://avalabs.org/)

## Sources cited (pages crawled)

1. [https://avalabs.org/](https://avalabs.org/) — `en`, 244 tokens, 0 env hits
2. [https://avalabs.org/whitepapers](https://avalabs.org/whitepapers) — `en`, 130 tokens, 0 env hits
3. [https://avalabs.org/team](https://avalabs.org/team) — `en`, 331 tokens, 0 env hits
4. [https://avalabs.org/api-and-data-terms-of-service](https://avalabs.org/api-and-data-terms-of-service) — `en`, 2,134 tokens, 0 env hits
5. [https://avalabs.org/beta-version-testing-terms-conditions](https://avalabs.org/beta-version-testing-terms-conditions) — `en`, 1,390 tokens, 1 env hits — keywords: `preserve`×1
6. [https://avalabs.org/important-notice](https://avalabs.org/important-notice) — `en`, 1,039 tokens, 0 env hits
7. [https://avalabs.org/sponsorship-terms](https://avalabs.org/sponsorship-terms) — `en`, 1,499 tokens, 0 env hits
8. [https://avalabs.org/email-subscription-management](https://avalabs.org/email-subscription-management) — `en`, 81 tokens, 0 env hits
9. [https://avalabs.org/subscribe-core](https://avalabs.org/subscribe-core) — `en`, 94 tokens, 0 env hits
10. [https://avalabs.org/subscription-confirmed-core](https://avalabs.org/subscription-confirmed-core) — `en`, 75 tokens, 0 env hits
11. [https://avalabs.org/optout-confirmation-core](https://avalabs.org/optout-confirmation-core) — `en`, 99 tokens, 0 env hits
12. [https://avalabs.org/subscription-confirmation-email](https://avalabs.org/subscription-confirmation-email) — `en`, 68 tokens, 0 env hits
13. [https://avalabs.org/opt-out-core-memecoin-month-notifications](https://avalabs.org/opt-out-core-memecoin-month-notifications) — `en`, 74 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 1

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
