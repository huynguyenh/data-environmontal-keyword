# Word Count Report: https://www.uilicious.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 14,917
- **env_word_count:** 19
- **env_orientation_raw:** 0.13%

## Sources cited (pages crawled)

1. [https://uilicious.com/](https://uilicious.com/) — `en`, 1,030 tokens, 2 env hits — keywords: `environments`×1, `wasting`×1
2. [https://uilicious.com/tami-studio](https://uilicious.com/tami-studio) — `en`, 598 tokens, 1 env hits — keywords: `environments`×1
3. [https://uilicious.com/browserstack-alternative](https://uilicious.com/browserstack-alternative) — `en`, 827 tokens, 1 env hits — keywords: `environments`×1
4. [https://uilicious.com/pricing](https://uilicious.com/pricing) — `en`, 1,055 tokens, 3 env hits — keywords: `environment`×2, `environments`×1
5. [https://uilicious.com/uilicious-cheatsheet](https://uilicious.com/uilicious-cheatsheet) — `en`, 3,406 tokens, 0 env hits
6. [https://uilicious.com/ms-edge-testing](https://uilicious.com/ms-edge-testing) — `en`, 799 tokens, 4 env hits — keywords: `environments`×3, `wasting`×1
7. [https://uilicious.com/customers](https://uilicious.com/customers) — `en`, 471 tokens, 0 env hits
8. [https://uilicious.com/aboutus.html](https://uilicious.com/aboutus.html) — `?`, 0 tokens, 0 env hits
9. [https://uilicious.com/playwright-cheatsheet](https://uilicious.com/playwright-cheatsheet) — `en`, 2,044 tokens, 0 env hits
10. [https://uilicious.com/safari-testing](https://uilicious.com/safari-testing) — `en`, 658 tokens, 2 env hits — keywords: `wasting`×1, `environments`×1
11. [https://uilicious.com/uilicious-test-framework](https://uilicious.com/uilicious-test-framework) — `en`, 1,255 tokens, 0 env hits
12. [https://uilicious.com/saucelabs-alternative](https://uilicious.com/saucelabs-alternative) — `en`, 829 tokens, 1 env hits — keywords: `environments`×1
13. [https://uilicious.com/testingbot-alternative](https://uilicious.com/testingbot-alternative) — `en`, 823 tokens, 1 env hits — keywords: `environments`×1
14. [https://uilicious.com/firefox-testing](https://uilicious.com/firefox-testing) — `en`, 822 tokens, 3 env hits — keywords: `environments`×2, `wasting`×1
15. [https://uilicious.com/blog](https://uilicious.com/blog) — `en`, 300 tokens, 1 env hits — keywords: `waste`×1

## Env-word breakdown (matched, in original language)

- `environments` × 12
- `wasting` × 4
- `environment` × 2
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
