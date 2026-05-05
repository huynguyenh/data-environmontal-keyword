# Word Count Report: https://www.agrosglobal.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,047
- **env_word_count:** 56
- **env_orientation_raw:** 2.74%

## Multi-language alternates declared by site

- `en` → [https://agrosglobal.com/](https://agrosglobal.com/)

## Sources cited (pages crawled)

1. [https://agrosglobal.com/](https://agrosglobal.com/) — `en`, 289 tokens, 17 env hits — keywords: `sustainable`×5, `emissions`×5, `carbon`×2, `sustainability`×2, `climate`×1, `solar`×1, `water`×1
2. [https://agrosglobal.com/company/about](https://agrosglobal.com/company/about) — `en`, 350 tokens, 15 env hits — keywords: `climate`×4, `sustainable`×3, `emissions`×2, `sustainability`×2, `environment`×1, `energy`×1, `water`×1, `environmental`×1
3. [https://agrosglobal.com/impact](https://agrosglobal.com/impact) — `en`, 59 tokens, 0 env hits
4. [https://agrosglobal.com/products/financing](https://agrosglobal.com/products/financing) — `en`, 151 tokens, 1 env hits — keywords: `fertilizers`×1
5. [https://agrosglobal.com/p/products/financing](https://agrosglobal.com/p/products/financing) — `?`, 0 tokens, 0 env hits
6. [https://agrosglobal.com/products/agrosolar](https://agrosglobal.com/products/agrosolar) — `en`, 146 tokens, 5 env hits — keywords: `solar`×2, `water`×2, `wasted`×1
7. [https://agrosglobal.com/company/resources](https://agrosglobal.com/company/resources) — `en`, 166 tokens, 9 env hits — keywords: `sustainable`×3, `energy`×2, `solar`×1, `water`×1, `climate`×1, `sustainability`×1
8. [https://agrosglobal.com/company/team](https://agrosglobal.com/company/team) — `en`, 458 tokens, 9 env hits — keywords: `sustainable`×5, `energy`×2, `solar`×1, `environmental`×1
9. [https://agrosglobal.com/partner/manufacturing](https://agrosglobal.com/partner/manufacturing) — `en`, 123 tokens, 0 env hits
10. [https://agrosglobal.com/partner/distribution](https://agrosglobal.com/partner/distribution) — `en`, 106 tokens, 0 env hits
11. [https://agrosglobal.com/partner/farmer](https://agrosglobal.com/partner/farmer) — `en`, 102 tokens, 0 env hits
12. [https://agrosglobal.com/partner/partner-with-us](https://agrosglobal.com/partner/partner-with-us) — `en`, 97 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 16
- `emissions` × 7
- `climate` × 6
- `sustainability` × 5
- `solar` × 5
- `water` × 5
- `energy` × 5
- `carbon` × 2
- `environmental` × 2
- `environment` × 1
- `fertilizers` × 1
- `wasted` × 1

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
