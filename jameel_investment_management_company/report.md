# Word Count Report: https://www.jimco.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 16,742
- **env_word_count:** 110
- **env_orientation_raw:** 0.66%

## Sources cited (pages crawled)

1. [https://jimco.com/en](https://jimco.com/en) — `en`, 2,958 tokens, 20 env hits — keywords: `energy`×11, `sustainable`×6, `air`×2, `sustainability`×1
2. [https://jimco.com/en/who-we-are/our-people](https://jimco.com/en/who-we-are/our-people) — `en`, 710 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://jimco.com/en/media-center/insights-features](https://jimco.com/en/media-center/insights-features) — `en`, 596 tokens, 5 env hits — keywords: `air`×2, `sustainable`×2, `energy`×1
4. [https://jimco.com/en/funds/technology](https://jimco.com/en/funds/technology) — `en`, 1,085 tokens, 6 env hits — keywords: `energy`×2, `water`×2, `air`×1, `emissions`×1
5. [https://jimco.com/en/who-we-are](https://jimco.com/en/who-we-are) — `en`, 655 tokens, 0 env hits
6. [https://jimco.com/en/what-we-do](https://jimco.com/en/what-we-do) — `en`, 929 tokens, 8 env hits — keywords: `sustainable`×3, `environmental`×2, `waterways`×1, `climate`×1, `energy`×1
7. [https://jimco.com/](https://jimco.com/) — `en`, 2,958 tokens, 20 env hits — keywords: `energy`×11, `sustainable`×6, `air`×2, `sustainability`×1
8. [https://jimco.com/en/sitemap](https://jimco.com/en/sitemap) — `en`, 312 tokens, 0 env hits
9. [https://jimco.com/en/strength-in-heritage](https://jimco.com/en/strength-in-heritage) — `en`, 1,027 tokens, 8 env hits — keywords: `sustainable`×2, `energy`×2, `water`×2, `environmental`×1, `climate`×1
10. [https://jimco.com/en/funds/strategic-asset](https://jimco.com/en/funds/strategic-asset) — `en`, 765 tokens, 25 env hits — keywords: `energy`×8, `sustainable`×7, `water`×3, `environmental`×2, `environment`×1, `sustainability`×1, `environmentally`×1, `climate`×1, `solar`×1
11. [https://jimco.com/en/funds/life-sciences](https://jimco.com/en/funds/life-sciences) — `en`, 595 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
12. [https://jimco.com/en/copyright-notice-disclaimer](https://jimco.com/en/copyright-notice-disclaimer) — `en`, 795 tokens, 0 env hits
13. [https://jimco.com/en/portfolio](https://jimco.com/en/portfolio) — `en`, 2,069 tokens, 15 env hits — keywords: `energy`×11, `environments`×1, `climate`×1, `environment`×1, `sustainable`×1
14. [https://jimco.com/en/media-center/in-the-news](https://jimco.com/en/media-center/in-the-news) — `en`, 506 tokens, 0 env hits
15. [https://jimco.com/en/accessibility-policy](https://jimco.com/en/accessibility-policy) — `en`, 782 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 47
- `sustainable` × 29
- `air` × 7
- `water` × 7
- `environmental` × 5
- `climate` × 4
- `sustainability` × 3
- `environment` × 3
- `emissions` × 1
- `waterways` × 1
- `environmentally` × 1
- `solar` × 1
- `environments` × 1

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
