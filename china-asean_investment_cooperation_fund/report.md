# Word Count Report: https://www.china-asean-fund.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 3,747
- **env_word_count:** 36
- **env_orientation_raw:** 0.96%

## Sources cited (pages crawled)

1. [https://china-asean-fund.com/](https://china-asean-fund.com/) — `en`, 118 tokens, 2 env hits — keywords: `energy`×1, `natural`×1
2. [https://china-asean-fund.com/about-caf.php?slider1=4](https://china-asean-fund.com/about-caf.php?slider1=4) — `en`, 526 tokens, 5 env hits — keywords: `energy`×2, `natural`×2, `sustainable`×1
3. [https://china-asean-fund.com/about-caf.php?slider1=3](https://china-asean-fund.com/about-caf.php?slider1=3) — `en`, 526 tokens, 5 env hits — keywords: `energy`×2, `natural`×2, `sustainable`×1
4. [https://china-asean-fund.com/about-caf.php?slider1=1](https://china-asean-fund.com/about-caf.php?slider1=1) — `en`, 526 tokens, 5 env hits — keywords: `energy`×2, `natural`×2, `sustainable`×1
5. [https://china-asean-fund.com/about-caf.php?slider1=2](https://china-asean-fund.com/about-caf.php?slider1=2) — `en`, 526 tokens, 5 env hits — keywords: `energy`×2, `natural`×2, `sustainable`×1
6. [https://china-asean-fund.com/responsible-investing.php](https://china-asean-fund.com/responsible-investing.php) — `en`, 387 tokens, 5 env hits — keywords: `environmentally`×2, `environmental`×2, `sustainable`×1
7. [https://china-asean-fund.com/sc/about-caf.php?slider1=4](https://china-asean-fund.com/sc/about-caf.php?slider1=4) — `zh-cn`, 25 tokens, 0 env hits
8. [https://china-asean-fund.com/sc/about-caf.php?slider1=3](https://china-asean-fund.com/sc/about-caf.php?slider1=3) — `zh-cn`, 25 tokens, 0 env hits
9. [https://china-asean-fund.com/sc/about-caf.php?slider1=1](https://china-asean-fund.com/sc/about-caf.php?slider1=1) — `zh-cn`, 25 tokens, 0 env hits
10. [https://china-asean-fund.com/sc/about-caf.php?slider1=2](https://china-asean-fund.com/sc/about-caf.php?slider1=2) — `zh-cn`, 25 tokens, 0 env hits
11. [https://china-asean-fund.com/sc/responsible-investing.php](https://china-asean-fund.com/sc/responsible-investing.php) — `zh-cn`, 38 tokens, 0 env hits
12. [https://china-asean-fund.com/news.php?slider1=1](https://china-asean-fund.com/news.php?slider1=1) — `en`, 61 tokens, 0 env hits
13. [https://china-asean-fund.com/investment.php?slider1=1](https://china-asean-fund.com/investment.php?slider1=1) — `en`, 249 tokens, 4 env hits — keywords: `water`×1, `wastewater`×1, `energy`×1, `natural`×1
14. [https://china-asean-fund.com/team.php](https://china-asean-fund.com/team.php) — `en`, 441 tokens, 1 env hits — keywords: `energy`×1
15. [https://china-asean-fund.com/investment.php?slider1=3](https://china-asean-fund.com/investment.php?slider1=3) — `en`, 249 tokens, 4 env hits — keywords: `water`×1, `wastewater`×1, `energy`×1, `natural`×1

## Env-word breakdown (matched, in original language)

- `energy` × 12
- `natural` × 11
- `sustainable` × 5
- `environmentally` × 2
- `environmental` × 2
- `water` × 2
- `wastewater` × 2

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
