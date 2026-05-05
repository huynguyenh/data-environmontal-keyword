# Word Count Report: https://www.smentertainment.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** ko, en, zh, ja (primary: `ko`)
- **translated:** 0
- **total_word_count:** 13,113
- **env_word_count:** 79
- **env_orientation_raw:** 0.60%

## Multi-language alternates declared by site

- `ko` → [https://www.smentertainment.com/](https://www.smentertainment.com/)
- `en` → [https://www.smentertainment.com/en/](https://www.smentertainment.com/en/)
- `zh` → [https://www.smentertainment.com/zh-hans/](https://www.smentertainment.com/zh-hans/)
- `ja` → [https://www.smentertainment.com/ja/](https://www.smentertainment.com/ja/)

## Sources cited (pages crawled)

1. [https://smentertainment.com/](https://smentertainment.com/) — `ko`, 109 tokens, 0 env hits
2. [https://smentertainment.com/sustainability/environment](https://smentertainment.com/sustainability/environment) — `et`, 146 tokens, 3 env hits — keywords: `environmental`×3
3. [https://smentertainment.com/sustainability/governance](https://smentertainment.com/sustainability/governance) — `ko`, 913 tokens, 0 env hits
4. [https://smentertainment.com/sustainability/society](https://smentertainment.com/sustainability/society) — `ko`, 96 tokens, 0 env hits
5. [https://smentertainment.com/sustainability/esg](https://smentertainment.com/sustainability/esg) — `ko`, 125 tokens, 7 env hits — keywords: `sustainable`×7
6. [https://smentertainment.com/sustainability](https://smentertainment.com/sustainability) — `de`, 5 tokens, 3 env hits — keywords: `sustainability`×3
7. [https://smentertainment.com/en/sustainability/environment](https://smentertainment.com/en/sustainability/environment) — `en`, 269 tokens, 29 env hits — keywords: `environmental`×19, `environment`×2, `sustainable`×1, `waste`×1, `emissions`×1, `pollution`×1, `climate`×1, `natural`×1, `preserve`×1, `conserving`×1
8. [https://smentertainment.com/zh-hans/sustainability/environment](https://smentertainment.com/zh-hans/sustainability/environment) — `zh-cn`, 34 tokens, 5 env hits — keywords: `environmental`×5
9. [https://smentertainment.com/ja/sustainability/environment](https://smentertainment.com/ja/sustainability/environment) — `ja`, 34 tokens, 4 env hits — keywords: `environmental`×4
10. [https://smentertainment.com/en/sustainability/governance](https://smentertainment.com/en/sustainability/governance) — `en`, 3,725 tokens, 8 env hits — keywords: `sustainability`×4, `sustainable`×2, `environment`×1, `environmental`×1
11. [https://smentertainment.com/zh-hans/sustainability/governance](https://smentertainment.com/zh-hans/sustainability/governance) — `en`, 3,273 tokens, 7 env hits — keywords: `sustainability`×4, `sustainable`×2, `environment`×1
12. [https://smentertainment.com/ja/sustainability/governance](https://smentertainment.com/ja/sustainability/governance) — `en`, 3,273 tokens, 7 env hits — keywords: `sustainability`×4, `sustainable`×2, `environment`×1
13. [https://smentertainment.com/en/sustainability/society](https://smentertainment.com/en/sustainability/society) — `en`, 926 tokens, 6 env hits — keywords: `sustainable`×2, `environmental`×2, `environment`×2
14. [https://smentertainment.com/zh-hans/sustainability/society](https://smentertainment.com/zh-hans/sustainability/society) — `zh-cn`, 92 tokens, 0 env hits
15. [https://smentertainment.com/ja/sustainability/society](https://smentertainment.com/ja/sustainability/society) — `ja`, 93 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 34
- `sustainable` × 16
- `sustainability` × 15
- `environment` × 7
- `waste` × 1
- `emissions` × 1
- `pollution` × 1
- `climate` × 1
- `natural` × 1
- `preserve` × 1
- `conserving` × 1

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
