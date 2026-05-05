# Word Count Report: https://www.meatiply.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,623
- **env_word_count:** 18
- **env_orientation_raw:** 0.69%

## Multi-language alternates declared by site

- `en` → [https://meatiply.com/](https://meatiply.com/)

## Sources cited (pages crawled)

1. [https://meatiply.com/](https://meatiply.com/) — `en`, 294 tokens, 2 env hits — keywords: `environment`×2
2. [https://meatiply.com/what-we-do](https://meatiply.com/what-we-do) — `en`, 262 tokens, 0 env hits
3. [https://meatiply.com/join-our-team](https://meatiply.com/join-our-team) — `en`, 642 tokens, 4 env hits — keywords: `environmentally-friendly`×1, `carbon`×1, `sustainability`×1, `toxicology`×1
4. [https://meatiply.com/shifting-towards](https://meatiply.com/shifting-towards) — `en`, 535 tokens, 12 env hits — keywords: `water`×1, `environmentally`×1, `pollute`×1, `contaminate`×1, `environment`×1, `waste`×1, `air`×1, `pollution`×1, `carbon`×1, `sustainable`×1, `climate`×1, `energy`×1
5. [https://meatiply.com/our-team](https://meatiply.com/our-team) — `en`, 199 tokens, 0 env hits
6. [https://meatiply.com/tm1](https://meatiply.com/tm1) — `en`, 34 tokens, 0 env hits
7. [https://meatiply.com/tm2](https://meatiply.com/tm2) — `en`, 31 tokens, 0 env hits
8. [https://meatiply.com/tm3](https://meatiply.com/tm3) — `en`, 31 tokens, 0 env hits
9. [https://meatiply.com/tm4](https://meatiply.com/tm4) — `en`, 31 tokens, 0 env hits
10. [https://meatiply.com/duplicated-press-4-1219](https://meatiply.com/duplicated-press-4-1219) — `en`, 29 tokens, 0 env hits
11. [https://meatiply.com/duplicated-press-3-1218](https://meatiply.com/duplicated-press-3-1218) — `en`, 29 tokens, 0 env hits
12. [https://meatiply.com/duplicated-press-2-1217](https://meatiply.com/duplicated-press-2-1217) — `en`, 29 tokens, 0 env hits
13. [https://meatiply.com/duplicated-press-1-1216](https://meatiply.com/duplicated-press-1-1216) — `en`, 29 tokens, 0 env hits
14. [https://meatiply.com/food-technologist](https://meatiply.com/food-technologist) — `mixed`, 324 tokens, 0 env hits
15. [https://meatiply.com/business-development-specialist](https://meatiply.com/business-development-specialist) — `mixed`, 124 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `carbon` × 2
- `environmentally-friendly` × 1
- `sustainability` × 1
- `toxicology` × 1
- `water` × 1
- `environmentally` × 1
- `pollute` × 1
- `contaminate` × 1
- `waste` × 1
- `air` × 1
- `pollution` × 1
- `sustainable` × 1
- `climate` × 1
- `energy` × 1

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
