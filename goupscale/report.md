# Word Count Report: https://www.goupscale.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,468
- **env_word_count:** 48
- **env_orientation_raw:** 0.64%

## Multi-language alternates declared by site

- `en` → [https://goupscale.com/](https://goupscale.com/)

## Sources cited (pages crawled)

1. [https://goupscale.com/](https://goupscale.com/) — `en`, 612 tokens, 0 env hits
2. [https://goupscale.com/about-us](https://goupscale.com/about-us) — `en`, 295 tokens, 1 env hits — keywords: `wasted`×1
3. [https://goupscale.com/resources/going-green-in-finance-embracing-digital-business-cards-for-a-sustainable-future](https://goupscale.com/resources/going-green-in-finance-embracing-digital-business-cards-for-a-sustainable-future) — `en`, 835 tokens, 42 env hits — keywords: `waste`×7, `environmental`×6, `carbon`×6, `sustainable`×4, `emissions`×4, `energy`×3, `sustainability`×2, `preservation`×2, `water`×2, `climate`×1, `emits`×1, `conserves`×1, `emission`×1, `conservation`×1, `environment`×1
4. [https://goupscale.com/solutions/private-banking](https://goupscale.com/solutions/private-banking) — `en`, 391 tokens, 0 env hits
5. [https://goupscale.com/products/smartshare](https://goupscale.com/products/smartshare) — `en`, 445 tokens, 0 env hits
6. [https://goupscale.com/products/smartcards](https://goupscale.com/products/smartcards) — `en`, 601 tokens, 3 env hits — keywords: `environment`×2, `environmentally`×1
7. [https://goupscale.com/solutions/independent-wealth-managers](https://goupscale.com/solutions/independent-wealth-managers) — `en`, 398 tokens, 0 env hits
8. [https://goupscale.com/solutions/affluent-banking](https://goupscale.com/solutions/affluent-banking) — `en`, 399 tokens, 1 env hits — keywords: `wasted`×1
9. [https://goupscale.com/products/smarthub](https://goupscale.com/products/smarthub) — `en`, 469 tokens, 0 env hits
10. [https://goupscale.com/products/smartcontent](https://goupscale.com/products/smartcontent) — `en`, 745 tokens, 0 env hits
11. [https://goupscale.com/news](https://goupscale.com/news) — `en`, 139 tokens, 0 env hits
12. [https://goupscale.com/insights](https://goupscale.com/insights) — `en`, 296 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://goupscale.com/leadership-team](https://goupscale.com/leadership-team) — `en`, 220 tokens, 0 env hits
14. [https://goupscale.com/resources](https://goupscale.com/resources) — `en`, 640 tokens, 0 env hits
15. [https://goupscale.com/resources/investment-insights-changing-markets](https://goupscale.com/resources/investment-insights-changing-markets) — `en`, 983 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 7
- `environmental` × 6
- `carbon` × 6
- `sustainable` × 5
- `emissions` × 4
- `energy` × 3
- `environment` × 3
- `wasted` × 2
- `sustainability` × 2
- `preservation` × 2
- `water` × 2
- `climate` × 1
- `emits` × 1
- `conserves` × 1
- `emission` × 1
- `conservation` × 1
- `environmentally` × 1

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
