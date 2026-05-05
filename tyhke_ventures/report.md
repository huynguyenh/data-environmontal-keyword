# Word Count Report: https://www.tykhe.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,550
- **env_word_count:** 2
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://tykhe.ventures/](https://tykhe.ventures/)

## Sources cited (pages crawled)

1. [https://tykhe.ventures/](https://tykhe.ventures/) — `en`, 372 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
2. [https://tykhe.ventures/let-your-audience-know-about-your-brand](https://tykhe.ventures/let-your-audience-know-about-your-brand) — `en`, 420 tokens, 0 env hits
3. [https://tykhe.ventures/team](https://tykhe.ventures/team) — `en`, 154 tokens, 0 env hits
4. [https://tykhe.ventures/portfolio](https://tykhe.ventures/portfolio) — `en`, 23 tokens, 0 env hits
5. [https://tykhe.ventures/hub-it-allows-your-business-and-technology-computers-to-store-transmit-analyze-and-manipulate-big-data-in-the-digital-world](https://tykhe.ventures/hub-it-allows-your-business-and-technology-computers-to-store-transmit-analyze-and-manipulate-big-data-in-the-digital-world) — `en`, 420 tokens, 0 env hits
6. [https://tykhe.ventures/mind-power-the-ultimate-success-formula](https://tykhe.ventures/mind-power-the-ultimate-success-formula) — `en`, 419 tokens, 0 env hits
7. [https://tykhe.ventures/investment-trend-monitor-top-trends-in-2021](https://tykhe.ventures/investment-trend-monitor-top-trends-in-2021) — `en`, 416 tokens, 0 env hits
8. [https://tykhe.ventures/convert-more-visitors-into-potential-customers](https://tykhe.ventures/convert-more-visitors-into-potential-customers) — `en`, 415 tokens, 0 env hits
9. [https://tykhe.ventures/take-your-business-to-the-next-level](https://tykhe.ventures/take-your-business-to-the-next-level) — `en`, 420 tokens, 0 env hits
10. [https://tykhe.ventures/personal-data-protection-for-tech-businesses](https://tykhe.ventures/personal-data-protection-for-tech-businesses) — `en`, 415 tokens, 0 env hits
11. [https://tykhe.ventures/?liquid-header=studio](https://tykhe.ventures/?liquid-header=studio) — `en`, 14 tokens, 0 env hits
12. [https://tykhe.ventures/author/gannu1991](https://tykhe.ventures/author/gannu1991) — `en`, 16 tokens, 0 env hits
13. [https://tykhe.ventures/category/modern](https://tykhe.ventures/category/modern) — `en`, 15 tokens, 0 env hits
14. [https://tykhe.ventures/category/fullscreen](https://tykhe.ventures/category/fullscreen) — `en`, 15 tokens, 0 env hits
15. [https://tykhe.ventures/tag/beauty](https://tykhe.ventures/tag/beauty) — `en`, 16 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 1
- `environment` × 1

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
