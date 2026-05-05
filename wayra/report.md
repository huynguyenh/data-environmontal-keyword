# Word Count Report: https://www.wayra.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, es, pt (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,020
- **env_word_count:** 136
- **env_orientation_raw:** 0.91%

## Multi-language alternates declared by site

- `en` → [https://wayra.com/](https://wayra.com/)
- `es` → [https://wayra.com/es](https://wayra.com/es)
- `pt` → [https://wayra.com/pt](https://wayra.com/pt)

## Sources cited (pages crawled)

1. [https://wayra.com/](https://wayra.com/) — `en`, 302 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://wayra.com/about-us](https://wayra.com/about-us) — `en`, 180 tokens, 0 env hits
3. [https://wayra.com/es/esg-impact](https://wayra.com/es/esg-impact) — `en`, 2,661 tokens, 43 env hits — keywords: `environmental`×9, `emissions`×9, `sustainable`×8, `environment`×4, `climate`×3, `sustainability`×3, `waste`×2, `energy`×1, `recycling`×1, `natural`×1, `environmentally`×1, `externalities`×1
4. [https://wayra.com/pt/esg-impact](https://wayra.com/pt/esg-impact) — `en`, 2,661 tokens, 43 env hits — keywords: `environmental`×9, `emissions`×9, `sustainable`×8, `environment`×4, `climate`×3, `sustainability`×3, `waste`×2, `energy`×1, `recycling`×1, `natural`×1, `environmentally`×1, `externalities`×1
5. [https://wayra.com/esg-impact](https://wayra.com/esg-impact) — `en`, 2,661 tokens, 43 env hits — keywords: `environmental`×9, `emissions`×9, `sustainable`×8, `environment`×4, `climate`×3, `sustainability`×3, `waste`×2, `energy`×1, `recycling`×1, `natural`×1, `environmentally`×1, `externalities`×1
6. [https://wayra.com/es/about-us](https://wayra.com/es/about-us) — `es`, 194 tokens, 0 env hits
7. [https://wayra.com/pt/about-us](https://wayra.com/pt/about-us) — `pt`, 217 tokens, 0 env hits
8. [https://wayra.com/innovation-services](https://wayra.com/innovation-services) — `en`, 602 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://wayra.com/our-clients](https://wayra.com/our-clients) — `en`, 114 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
10. [https://wayra.com/sector-innovation-services/environment](https://wayra.com/sector-innovation-services/environment) — `?`, 0 tokens, 0 env hits
11. [https://wayra.com/private-policy](https://wayra.com/private-policy) — `en`, 3,954 tokens, 0 env hits
12. [https://wayra.com/reports](https://wayra.com/reports) — `en`, 237 tokens, 2 env hits — keywords: `environment`×1, `energy`×1
13. [https://wayra.com/investment](https://wayra.com/investment) — `en`, 549 tokens, 1 env hits — keywords: `environments`×1
14. [https://wayra.com/pt](https://wayra.com/pt) — `pt`, 360 tokens, 0 env hits
15. [https://wayra.com/es](https://wayra.com/es) — `es`, 328 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 27
- `emissions` × 27
- `sustainable` × 26
- `environment` × 14
- `climate` × 9
- `sustainability` × 9
- `waste` × 6
- `energy` × 5
- `recycling` × 3
- `natural` × 3
- `environmentally` × 3
- `externalities` × 3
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
