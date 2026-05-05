# Word Count Report: https://www.salesforceventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,724
- **env_word_count:** 38
- **env_orientation_raw:** 0.49%

## Multi-language alternates declared by site

- `en` → [https://salesforceventures.com/](https://salesforceventures.com/)

## Sources cited (pages crawled)

1. [https://salesforceventures.com/](https://salesforceventures.com/) — `en`, 315 tokens, 0 env hits
2. [https://salesforceventures.com/about](https://salesforceventures.com/about) — `en`, 1,141 tokens, 2 env hits — keywords: `climate`×1, `sustainable`×1
3. [https://salesforceventures.com/impact-fund](https://salesforceventures.com/impact-fund) — `en`, 298 tokens, 7 env hits — keywords: `climate`×3, `environmental`×2, `energy`×2
4. [https://salesforceventures.com/cloud100/the-pledge-1-impact-award-cloud-100-salesforce-ventures](https://salesforceventures.com/cloud100/the-pledge-1-impact-award-cloud-100-salesforce-ventures) — `en`, 1,215 tokens, 0 env hits
5. [https://salesforceventures.com/perspectives/a-year-of-resilience-salesforce-ventures-impact-fund-2023-retrospective](https://salesforceventures.com/perspectives/a-year-of-resilience-salesforce-ventures-impact-fund-2023-retrospective) — `en`, 1,122 tokens, 14 env hits — keywords: `climate`×7, `environmental`×3, `energy`×3, `sustainable`×1
6. [https://salesforceventures.com/perspectives/new-salesforce-ventures-impact-fund](https://salesforceventures.com/perspectives/new-salesforce-ventures-impact-fund) — `en`, 766 tokens, 4 env hits — keywords: `climate`×3, `sustainability`×1
7. [https://salesforceventures.com/perspectives/salesforce-ventures-impact-fund-report-annual-results-and-outlook](https://salesforceventures.com/perspectives/salesforce-ventures-impact-fund-report-annual-results-and-outlook) — `en`, 927 tokens, 11 env hits — keywords: `climate`×8, `environmental`×3
8. [https://salesforceventures.com/perspectives/growing-the-impact-of-the-salesforce-ventures-platform-team](https://salesforceventures.com/perspectives/growing-the-impact-of-the-salesforce-ventures-platform-team) — `en`, 929 tokens, 0 env hits
9. [https://salesforceventures.com/companies/ownbackup](https://salesforceventures.com/companies/ownbackup) — `en`, 79 tokens, 0 env hits
10. [https://salesforceventures.com/perspectives/why-founders-choose-salesforce-ventures-in-their-own-words](https://salesforceventures.com/perspectives/why-founders-choose-salesforce-ventures-in-their-own-words) — `en`, 292 tokens, 0 env hits
11. [https://salesforceventures.com/companies/dbt-labs](https://salesforceventures.com/companies/dbt-labs) — `en`, 153 tokens, 0 env hits
12. [https://salesforceventures.com/companies/together-ai](https://salesforceventures.com/companies/together-ai) — `en`, 153 tokens, 0 env hits
13. [https://salesforceventures.com/companies/anthropic](https://salesforceventures.com/companies/anthropic) — `en`, 120 tokens, 0 env hits
14. [https://salesforceventures.com/companies/snyk](https://salesforceventures.com/companies/snyk) — `en`, 168 tokens, 0 env hits
15. [https://salesforceventures.com/companies/fal](https://salesforceventures.com/companies/fal) — `en`, 46 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 22
- `environmental` × 8
- `energy` × 5
- `sustainable` × 2
- `sustainability` × 1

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
