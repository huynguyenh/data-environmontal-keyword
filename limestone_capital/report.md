# Word Count Report: https://www.limestone-capital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,350
- **env_word_count:** 59
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://limestone-capital.com/](https://limestone-capital.com/)

## Sources cited (pages crawled)

1. [https://limestone-capital.com/](https://limestone-capital.com/) — `en`, 484 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
2. [https://limestone-capital.com/team](https://limestone-capital.com/team) — `en`, 1,202 tokens, 0 env hits
3. [https://limestone-capital.com/news](https://limestone-capital.com/news) — `en`, 3,869 tokens, 16 env hits — keywords: `natural`×2, `energy`×2, `sustainability`×2, `sustainable`×2, `emissions`×2, `water`×1, `preserving`×1, `pollution`×1, `environmental`×1, `solar`×1, `carbon`×1
4. [https://limestone-capital.com/brands](https://limestone-capital.com/brands) — `en`, 776 tokens, 9 env hits — keywords: `sustainable`×2, `unspoiled`×1, `eco-friendly`×1, `solar`×1, `energy`×1, `emissions`×1, `preserving`×1, `environment`×1
5. [https://limestone-capital.com/hospitality](https://limestone-capital.com/hospitality) — `?`, 0 tokens, 0 env hits
6. [https://limestone-capital.com/realestate](https://limestone-capital.com/realestate) — `en`, 801 tokens, 2 env hits — keywords: `unspoiled`×1, `sustainability`×1
7. [https://limestone-capital.com/ericeira](https://limestone-capital.com/ericeira) — `en`, 19 tokens, 0 env hits
8. [https://limestone-capital.com/monsaraz](https://limestone-capital.com/monsaraz) — `it`, 19 tokens, 0 env hits
9. [https://limestone-capital.com/lisbon](https://limestone-capital.com/lisbon) — `en`, 19 tokens, 0 env hits
10. [https://limestone-capital.com/home](https://limestone-capital.com/home) — `en`, 484 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
11. [https://limestone-capital.com/emerald](https://limestone-capital.com/emerald) — `en`, 176 tokens, 1 env hits — keywords: `environment`×1
12. [https://limestone-capital.com/original](https://limestone-capital.com/original) — `en`, 160 tokens, 0 env hits
13. [https://limestone-capital.com/volunteer-project](https://limestone-capital.com/volunteer-project) — `en`, 38 tokens, 0 env hits
14. [https://limestone-capital.com/news?author=69f1d7381322156e8e59885b](https://limestone-capital.com/news?author=69f1d7381322156e8e59885b) — `en`, 1,655 tokens, 10 env hits — keywords: `natural`×4, `water`×2, `energy`×2, `eco-friendly`×1, `sustainable`×1
15. [https://limestone-capital.com/news?author=5addab867d062d55edfc4901](https://limestone-capital.com/news?author=5addab867d062d55edfc4901) — `en`, 6,648 tokens, 17 env hits — keywords: `sustainability`×2, `sustainable`×2, `emissions`×2, `energy`×2, `preserving`×1, `natural`×1, `pollution`×1, `environmental`×1, `solar`×1, `carbon`×1, `environment`×1, `unspoiled`×1, `water`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 9
- `sustainability` × 7
- `natural` × 7
- `energy` × 7
- `emissions` × 5
- `water` × 4
- `preserving` × 3
- `solar` × 3
- `unspoiled` × 3
- `environment` × 3
- `pollution` × 2
- `environmental` × 2
- `carbon` × 2
- `eco-friendly` × 2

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
