# Word Count Report: https://www.cuscadenpeak.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,225
- **env_word_count:** 15
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://cuscadenpeak.com/](https://cuscadenpeak.com/)

## Sources cited (pages crawled)

1. [https://cuscadenpeak.com/](https://cuscadenpeak.com/) — `en`, 365 tokens, 0 env hits
2. [https://cuscadenpeak.com/about-us/core-values](https://cuscadenpeak.com/about-us/core-values) — `en`, 35 tokens, 0 env hits
3. [https://cuscadenpeak.com/about-us/company-profile](https://cuscadenpeak.com/about-us/company-profile) — `en`, 144 tokens, 0 env hits
4. [https://cuscadenpeak.com/about-us/senior-management](https://cuscadenpeak.com/about-us/senior-management) — `en`, 925 tokens, 5 env hits — keywords: `sustainability`×4, `environment`×1
5. [https://cuscadenpeak.com/data-protection-policy](https://cuscadenpeak.com/data-protection-policy) — `en`, 264 tokens, 0 env hits
6. [https://cuscadenpeak.com/other-investments](https://cuscadenpeak.com/other-investments) — `en`, 77 tokens, 0 env hits
7. [https://cuscadenpeak.com/webagency](https://cuscadenpeak.com/webagency) — `en`, 129 tokens, 0 env hits
8. [https://cuscadenpeak.com/whistleblowing-policy](https://cuscadenpeak.com/whistleblowing-policy) — `en`, 1,574 tokens, 2 env hits — keywords: `environment`×2
9. [https://cuscadenpeak.com/retail-commercial](https://cuscadenpeak.com/retail-commercial) — `en`, 265 tokens, 0 env hits
10. [https://cuscadenpeak.com/announcements](https://cuscadenpeak.com/announcements) — `en`, 627 tokens, 0 env hits
11. [https://cuscadenpeak.com/supplier-code-of-conduct](https://cuscadenpeak.com/supplier-code-of-conduct) — `en`, 703 tokens, 8 env hits — keywords: `environment`×3, `environmental`×1, `waste`×1, `air`×1, `emissions`×1, `pollution`×1
12. [https://cuscadenpeak.com/sitemap.html](https://cuscadenpeak.com/sitemap.html) — `en`, 117 tokens, 0 env hits
13. [https://cuscadenpeak.com/sitemap-misc.html](https://cuscadenpeak.com/sitemap-misc.html) — `?`, 0 tokens, 0 env hits
14. [https://cuscadenpeak.com/page-sitemap.html](https://cuscadenpeak.com/page-sitemap.html) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `sustainability` × 4
- `environmental` × 1
- `waste` × 1
- `air` × 1
- `emissions` × 1
- `pollution` × 1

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
