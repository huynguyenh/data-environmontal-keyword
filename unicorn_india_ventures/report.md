# Word Count Report: https://www.unicornivc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,096
- **env_word_count:** 65
- **env_orientation_raw:** 0.71%

## Multi-language alternates declared by site

- `en` → [https://unicornivc.com/](https://unicornivc.com/)

## Sources cited (pages crawled)

1. [https://unicornivc.com/](https://unicornivc.com/) — `en`, 554 tokens, 0 env hits
2. [https://unicornivc.com/ESG-impact-by-us.php](https://unicornivc.com/ESG-impact-by-us.php) — `en`, 956 tokens, 14 env hits — keywords: `environmental`×5, `air`×3, `environments`×2, `sustainable`×1, `environment`×1, `climate`×1, `carbon`×1
3. [https://unicornivc.com/esg-impact-by-us.php](https://unicornivc.com/esg-impact-by-us.php) — `en`, 956 tokens, 14 env hits — keywords: `environmental`×5, `air`×3, `environments`×2, `sustainable`×1, `environment`×1, `climate`×1, `carbon`×1
4. [https://unicornivc.com/who-we-are.php](https://unicornivc.com/who-we-are.php) — `en`, 402 tokens, 0 env hits
5. [https://unicornivc.com/how-we-invest.php](https://unicornivc.com/how-we-invest.php) — `en`, 222 tokens, 0 env hits
6. [https://unicornivc.com/our-value-add.php](https://unicornivc.com/our-value-add.php) — `en`, 240 tokens, 0 env hits
7. [https://unicornivc.com/partners](https://unicornivc.com/partners) — `en`, 13 tokens, 0 env hits
8. [https://unicornivc.com/business.php](https://unicornivc.com/business.php) — `en`, 1,077 tokens, 8 env hits — keywords: `waste-to-organic-fertiliser`×1, `fertiliser`×1, `climate`×1, `sustainability`×1, `toxicity`×1, `sustainable`×1, `environmental`×1, `energy`×1
9. [https://unicornivc.com/index.php](https://unicornivc.com/index.php) — `en`, 554 tokens, 0 env hits
10. [https://unicornivc.com/our-firm.php](https://unicornivc.com/our-firm.php) — `en`, 1,296 tokens, 0 env hits
11. [https://unicornivc.com/our-focus-areas.php](https://unicornivc.com/our-focus-areas.php) — `en`, 67 tokens, 0 env hits
12. [https://unicornivc.com/founders-forge.php](https://unicornivc.com/founders-forge.php) — `en`, 223 tokens, 0 env hits
13. [https://unicornivc.com/Our-Thesis.php](https://unicornivc.com/Our-Thesis.php) — `en`, 665 tokens, 23 env hits — keywords: `carbon`×6, `energy`×5, `emissions`×3, `sustainability`×2, `environmental`×2, `conservation`×2, `emissions-intensity`×1, `sustainable`×1, `climate`×1
14. [https://unicornivc.com/what-interests-us.php](https://unicornivc.com/what-interests-us.php) — `en`, 186 tokens, 0 env hits
15. [https://unicornivc.com/news_views.php](https://unicornivc.com/news_views.php) — `en`, 1,685 tokens, 6 env hits — keywords: `air`×2, `waters`×1, `waste`×1, `emissions`×1, `climate`×1

## Env-word breakdown (matched, in original language)

- `environmental` × 13
- `air` × 8
- `carbon` × 8
- `energy` × 6
- `climate` × 5
- `sustainable` × 4
- `environments` × 4
- `emissions` × 4
- `sustainability` × 3
- `environment` × 2
- `conservation` × 2
- `waste-to-organic-fertiliser` × 1
- `fertiliser` × 1
- `toxicity` × 1
- `emissions-intensity` × 1
- `waters` × 1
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
