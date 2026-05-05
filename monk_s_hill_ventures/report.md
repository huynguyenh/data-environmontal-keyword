# Word Count Report: https://www.monkshill.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 10,731
- **env_word_count:** 16
- **env_orientation_raw:** 0.15%

## Sources cited (pages crawled)

1. [https://monkshill.com/](https://monkshill.com/) — `en`, 354 tokens, 0 env hits
2. [https://monkshill.com/esg](https://monkshill.com/esg) — `en`, 421 tokens, 3 env hits — keywords: `environmental`×1, `climate`×1, `sustainability`×1
3. [https://monkshill.com/values](https://monkshill.com/values) — `en`, 308 tokens, 0 env hits
4. [https://monkshill.com/about-us](https://monkshill.com/about-us) — `en`, 585 tokens, 0 env hits
5. [https://monkshill.com/content](https://monkshill.com/content) — `en`, 1,001 tokens, 0 env hits
6. [https://monkshill.com/content-hub/mhvs-approach-to-investing-its-all-about-first-principles](https://monkshill.com/content-hub/mhvs-approach-to-investing-its-all-about-first-principles) — `en`, 876 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
7. [https://monkshill.com/angsana-council](https://monkshill.com/angsana-council) — `en`, 418 tokens, 0 env hits
8. [https://monkshill.com/portfolio](https://monkshill.com/portfolio) — `en`, 498 tokens, 0 env hits
9. [https://monkshill.com/sea-connect](https://monkshill.com/sea-connect) — `en`, 300 tokens, 0 env hits
10. [https://monkshill.com/southeast-asia-outlook-2024-2034-mhv-bain-dbs](https://monkshill.com/southeast-asia-outlook-2024-2034-mhv-bain-dbs) — `en`, 332 tokens, 1 env hits — keywords: `climate`×1
11. [https://monkshill.com/categories/product](https://monkshill.com/categories/product) — `en`, 1,924 tokens, 1 env hits — keywords: `energy`×1
12. [https://monkshill.com/content-hub/as-glints-cto-this-is-what-i-want-you-to-know-about-building-an-engineering-team-in-southeast-asia](https://monkshill.com/content-hub/as-glints-cto-this-is-what-i-want-you-to-know-about-building-an-engineering-team-in-southeast-asia) — `en`, 1,471 tokens, 1 env hits — keywords: `natural`×1
13. [https://monkshill.com/content-hub/why-entrepreneurs-should-think-about-the-social-impact-of-their-social-media](https://monkshill.com/content-hub/why-entrepreneurs-should-think-about-the-social-impact-of-their-social-media) — `en`, 1,170 tokens, 0 env hits
14. [https://monkshill.com/content-hub/cinch-raises-28-8m-expand-device-as-a-service-platform](https://monkshill.com/content-hub/cinch-raises-28-8m-expand-device-as-a-service-platform) — `en`, 742 tokens, 8 env hits — keywords: `sustainable`×3, `sustainability`×3, `environmental`×2
15. [https://monkshill.com/team-members/susli-lie](https://monkshill.com/team-members/susli-lie) — `en`, 331 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 5
- `sustainable` × 4
- `environmental` × 3
- `climate` × 2
- `energy` × 1
- `natural` × 1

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
