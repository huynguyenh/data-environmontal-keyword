# Word Count Report: https://www.zbs.capital

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 8,341
- **env_word_count:** 6
- **env_orientation_raw:** 0.07%

## Sources cited (pages crawled)

1. [https://zbs.capital/](https://zbs.capital/) — `en`, 459 tokens, 0 env hits
2. [https://zbs.capital/about-us](https://zbs.capital/about-us) — `en`, 389 tokens, 0 env hits
3. [https://zbs.capital/updates/crypto-prediction-platform-oriole-insights-raised-1m-pre-seed-round](https://zbs.capital/updates/crypto-prediction-platform-oriole-insights-raised-1m-pre-seed-round) — `en`, 1,071 tokens, 0 env hits
4. [https://zbs.capital/media-kit](https://zbs.capital/media-kit) — `en`, 157 tokens, 0 env hits
5. [https://zbs.capital/updates](https://zbs.capital/updates) — `en`, 403 tokens, 0 env hits
6. [https://zbs.capital/updates/zbs-capital-partner-chainbroker](https://zbs.capital/updates/zbs-capital-partner-chainbroker) — `en`, 644 tokens, 0 env hits
7. [https://zbs.capital/our-network](https://zbs.capital/our-network) — `en`, 1,199 tokens, 3 env hits — keywords: `sustainable`×3
8. [https://zbs.capital/updates/unicrypt-uncx-research](https://zbs.capital/updates/unicrypt-uncx-research) — `en`, 1,965 tokens, 0 env hits
9. [https://zbs.capital/submit-your-project](https://zbs.capital/submit-your-project) — `en`, 123 tokens, 0 env hits
10. [https://zbs.capital/portfolio](https://zbs.capital/portfolio) — `en`, 659 tokens, 2 env hits — keywords: `environment`×2
11. [https://zbs.capital/updates/zbs-capital-partners-with-cryptorank](https://zbs.capital/updates/zbs-capital-partners-with-cryptorank) — `en`, 682 tokens, 0 env hits
12. [https://zbs.capital/project-was-successfully-submitted](https://zbs.capital/project-was-successfully-submitted) — `en`, 39 tokens, 0 env hits
13. [https://zbs.capital/typical-content-page](https://zbs.capital/typical-content-page) — `en`, 551 tokens, 1 env hits — keywords: `environment`×1
14. [https://zbs.capital/zbs-capital-partners-with-chainbroker/chainbroker.io/funds/zbs-capital](https://zbs.capital/zbs-capital-partners-with-chainbroker/chainbroker.io/funds/zbs-capital) — `?`, 0 tokens, 0 env hits
15. [https://zbs.capital/zbs-capital-partners-with-chainbroker/zbs.capital](https://zbs.capital/zbs-capital-partners-with-chainbroker/zbs.capital) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `environment` × 3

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
