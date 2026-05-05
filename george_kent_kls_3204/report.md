# Word Count Report: https://www.georgekent.net

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,192
- **env_word_count:** 84
- **env_orientation_raw:** 1.62%

## Multi-language alternates declared by site

- `en` → [https://georgekent.net/](https://georgekent.net/)

## Sources cited (pages crawled)

1. [https://georgekent.net/](https://georgekent.net/) — `en`, 238 tokens, 7 env hits — keywords: `water`×7
2. [https://georgekent.net/mission-vision-values](https://georgekent.net/mission-vision-values) — `en`, 310 tokens, 2 env hits — keywords: `water`×2
3. [https://georgekent.net/sustainability-environment](https://georgekent.net/sustainability-environment) — `en`, 65 tokens, 6 env hits — keywords: `environment`×3, `environmental`×3
4. [https://georgekent.net/sustainability](https://georgekent.net/sustainability) — `en`, 311 tokens, 14 env hits — keywords: `sustainability`×8, `environment`×3, `sustainable`×2, `environmental`×1
5. [https://georgekent.net/sustainability-community](https://georgekent.net/sustainability-community) — `en`, 183 tokens, 0 env hits
6. [https://georgekent.net/sustainability-employee](https://georgekent.net/sustainability-employee) — `en`, 119 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://georgekent.net/about-us](https://georgekent.net/about-us) — `ca`, 436 tokens, 0 env hits
8. [https://georgekent.net/code-of-ethics](https://georgekent.net/code-of-ethics) — `en`, 918 tokens, 6 env hits — keywords: `environment`×2, `natural`×2, `environmental`×1, `preserving`×1
9. [https://georgekent.net/cdn-cgi/content?id=8ewMtJEHWr32LN94xKgFSZYHpd97b_YEnq5X.gNPjL0-1778005472.6084461-1.0.1.1-ebtJ5.2J7iMmxvthT5CJieSgX0xClKamZLoOKvj4k7A](https://georgekent.net/cdn-cgi/content?id=8ewMtJEHWr32LN94xKgFSZYHpd97b_YEnq5X.gNPjL0-1778005472.6084461-1.0.1.1-ebtJ5.2J7iMmxvthT5CJieSgX0xClKamZLoOKvj4k7A) — `en`, 625 tokens, 5 env hits — keywords: `toxicology`×5
10. [https://georgekent.net/industrial-product](https://georgekent.net/industrial-product) — `en`, 861 tokens, 20 env hits — keywords: `water`×19, `waterworks`×1
11. [https://georgekent.net/corporate-governance](https://georgekent.net/corporate-governance) — `en`, 150 tokens, 2 env hits — keywords: `sustainability`×1, `environment`×1
12. [https://georgekent.net/our-business](https://georgekent.net/our-business) — `en`, 419 tokens, 12 env hits — keywords: `water`×11, `waterworks`×1
13. [https://georgekent.net/industrial-process-manufacturing](https://georgekent.net/industrial-process-manufacturing) — `en`, 156 tokens, 4 env hits — keywords: `water`×3, `waterworks`×1
14. [https://georgekent.net/investor-relations](https://georgekent.net/investor-relations) — `en`, 112 tokens, 0 env hits
15. [https://georgekent.net/corporate-profile](https://georgekent.net/corporate-profile) — `en`, 289 tokens, 5 env hits — keywords: `water`×4, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `water` × 46
- `sustainability` × 10
- `environment` × 9
- `environmental` × 5
- `toxicology` × 5
- `sustainable` × 3
- `waterworks` × 3
- `natural` × 2
- `preserving` × 1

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
