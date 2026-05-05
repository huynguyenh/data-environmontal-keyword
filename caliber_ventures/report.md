# Word Count Report: https://caliber.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,036
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://caliber.vc/](https://caliber.vc/)

## Sources cited (pages crawled)

1. [https://caliber.vc/](https://caliber.vc/) — `en`, 1,205 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
2. [https://caliber.vc/author/user](https://caliber.vc/author/user) — `en`, 725 tokens, 0 env hits
3. [https://caliber.vc/when-is-it-the-right-time-to-sell-your-company](https://caliber.vc/when-is-it-the-right-time-to-sell-your-company) — `en`, 519 tokens, 0 env hits
4. [https://caliber.vc/personal-debt-or-company-debt-we-explore-your-options](https://caliber.vc/personal-debt-or-company-debt-we-explore-your-options) — `mixed`, 484 tokens, 0 env hits
5. [https://caliber.vc/hello-world](https://caliber.vc/hello-world) — `en`, 54 tokens, 0 env hits
6. [https://caliber.vc/an-interview-with-a-so-called-business-angel](https://caliber.vc/an-interview-with-a-so-called-business-angel) — `en`, 510 tokens, 0 env hits
7. [https://caliber.vc/10-ways-to-improve-your-credit-score](https://caliber.vc/10-ways-to-improve-your-credit-score) — `mixed`, 478 tokens, 0 env hits
8. [https://caliber.vc/are-you-working-with-the-right-kind-of-clients](https://caliber.vc/are-you-working-with-the-right-kind-of-clients) — `en`, 516 tokens, 0 env hits
9. [https://caliber.vc/turnover-is-vanity-profit-is-sanity-and-cash-is-king](https://caliber.vc/turnover-is-vanity-profit-is-sanity-and-cash-is-king) — `en`, 519 tokens, 0 env hits
10. [https://caliber.vc/5-cashflow-tips-that-entrepreneurs-wish-they-knew](https://caliber.vc/5-cashflow-tips-that-entrepreneurs-wish-they-knew) — `en`, 513 tokens, 0 env hits
11. [https://caliber.vc/why-most-businesses-fail-in-the-first-year](https://caliber.vc/why-most-businesses-fail-in-the-first-year) — `en`, 513 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1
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
