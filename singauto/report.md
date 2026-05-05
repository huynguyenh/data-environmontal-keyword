# Word Count Report: https://www.singautotech.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,986
- **env_word_count:** 52
- **env_orientation_raw:** 1.30%

## Multi-language alternates declared by site

- `en` → [https://singautotech.com/](https://singautotech.com/)

## Sources cited (pages crawled)

1. [https://singautotech.com/](https://singautotech.com/) — `en`, 527 tokens, 2 env hits — keywords: `energy`×2
2. [https://singautotech.com/about-us](https://singautotech.com/about-us) — `en`, 240 tokens, 6 env hits — keywords: `environmentally`×1, `environmental`×1, `eco-friendly`×1, `energy`×1, `carbon`×1, `emissions`×1
3. [https://singautotech.com/former-faraday-future-global-ceo-chen-xuefeng-joins-syna-technology-to-be-responsible-for-the-companys-global-business](https://singautotech.com/former-faraday-future-global-ceo-chen-xuefeng-joins-syna-technology-to-be-responsible-for-the-companys-global-business) — `en`, 555 tokens, 11 env hits — keywords: `energy`×8, `environmental`×1, `environmentally`×1, `ecology`×1
4. [https://singautotech.com/charging-technology](https://singautotech.com/charging-technology) — `en`, 52 tokens, 1 env hits — keywords: `energy`×1
5. [https://singautotech.com/technology-comparison](https://singautotech.com/technology-comparison) — `en`, 527 tokens, 19 env hits — keywords: `carbon`×6, `energy`×4, `emissions`×4, `emission`×2, `pollution`×2, `eco-friendly`×1
6. [https://singautotech.com/customer-solutions](https://singautotech.com/customer-solutions) — `en`, 167 tokens, 0 env hits
7. [https://singautotech.com/driving-product-innovation-with-cutting-edge-technology](https://singautotech.com/driving-product-innovation-with-cutting-edge-technology) — `en`, 397 tokens, 4 env hits — keywords: `energy`×2, `preserving`×1, `environmentally-friendlier`×1
8. [https://singautotech.com/singauto-s1](https://singautotech.com/singauto-s1) — `en`, 379 tokens, 2 env hits — keywords: `energy`×2
9. [https://singautotech.com/future-plan](https://singautotech.com/future-plan) — `en`, 144 tokens, 1 env hits — keywords: `energy`×1
10. [https://singautotech.com/singauto-v1](https://singautotech.com/singauto-v1) — `en`, 73 tokens, 0 env hits
11. [https://singautotech.com/patent-achievements-and-technological-innovations](https://singautotech.com/patent-achievements-and-technological-innovations) — `en`, 396 tokens, 5 env hits — keywords: `energy`×2, `environments`×1, `environment`×1, `environmentally-friendly`×1
12. [https://singautotech.com/our-team](https://singautotech.com/our-team) — `en`, 218 tokens, 0 env hits
13. [https://singautotech.com/our-year-in-review](https://singautotech.com/our-year-in-review) — `en`, 104 tokens, 0 env hits
14. [https://singautotech.com/mobile-intelligent-charging-vehicle](https://singautotech.com/mobile-intelligent-charging-vehicle) — `en`, 61 tokens, 1 env hits — keywords: `energy`×1
15. [https://singautotech.com/business-model](https://singautotech.com/business-model) — `en`, 146 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 24
- `carbon` × 7
- `emissions` × 5
- `environmentally` × 2
- `environmental` × 2
- `eco-friendly` × 2
- `emission` × 2
- `pollution` × 2
- `ecology` × 1
- `preserving` × 1
- `environmentally-friendlier` × 1
- `environments` × 1
- `environment` × 1
- `environmentally-friendly` × 1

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
