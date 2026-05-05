# Word Count Report: https://www.hpitx.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,366
- **env_word_count:** 37
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://hpitx.com/](https://hpitx.com/)

## Sources cited (pages crawled)

1. [https://hpitx.com/](https://hpitx.com/) — `en`, 1,279 tokens, 1 env hits — keywords: `waters`×1
2. [https://hpitx.com/about](https://hpitx.com/about) — `en`, 1,687 tokens, 3 env hits — keywords: `energy`×1, `waterford`×1, `environment`×1
3. [https://hpitx.com/leasing-and-management/the-rise-of-amenitized-office-spaces-adapting-to-the-changing-work-environment-in-dallas](https://hpitx.com/leasing-and-management/the-rise-of-amenitized-office-spaces-adapting-to-the-changing-work-environment-in-dallas) — `en`, 865 tokens, 9 env hits — keywords: `environment`×7, `environmental`×1, `environments`×1
4. [https://hpitx.com/services/leasing](https://hpitx.com/services/leasing) — `en`, 2,305 tokens, 1 env hits — keywords: `watermark`×1
5. [https://hpitx.com/services/strategic-investments](https://hpitx.com/services/strategic-investments) — `en`, 1,124 tokens, 0 env hits
6. [https://hpitx.com/services/tenant-advisory](https://hpitx.com/services/tenant-advisory) — `en`, 3,024 tokens, 4 env hits — keywords: `waters`×2, `waterloo`×1, `environment`×1
7. [https://hpitx.com/services/asset-property-management](https://hpitx.com/services/asset-property-management) — `en`, 2,196 tokens, 3 env hits — keywords: `energy`×1, `watermark`×1, `waters`×1
8. [https://hpitx.com/services/commercial-development](https://hpitx.com/services/commercial-development) — `en`, 1,361 tokens, 6 env hits — keywords: `sustainable`×4, `environmentally-challenged`×1, `environmentally`×1
9. [https://hpitx.com/services/multifamily-development](https://hpitx.com/services/multifamily-development) — `en`, 987 tokens, 6 env hits — keywords: `sustainable`×3, `environmentally-challenged`×2, `environments`×1
10. [https://hpitx.com/properties/old-parkland-expansion](https://hpitx.com/properties/old-parkland-expansion) — `en`, 677 tokens, 1 env hits — keywords: `watermark`×1
11. [https://hpitx.com/properties/8343-douglas](https://hpitx.com/properties/8343-douglas) — `en`, 666 tokens, 1 env hits — keywords: `watermark`×1
12. [https://hpitx.com/properties/lone-star-logistics-center](https://hpitx.com/properties/lone-star-logistics-center) — `en`, 556 tokens, 0 env hits
13. [https://hpitx.com/team](https://hpitx.com/team) — `en`, 55 tokens, 0 env hits
14. [https://hpitx.com/properties/crossroads-logistics-center](https://hpitx.com/properties/crossroads-logistics-center) — `en`, 883 tokens, 0 env hits
15. [https://hpitx.com/properties/3400-carlisle](https://hpitx.com/properties/3400-carlisle) — `en`, 701 tokens, 2 env hits — keywords: `environments`×1, `watermark`×1

## Env-word breakdown (matched, in original language)

- `environment` × 9
- `sustainable` × 7
- `watermark` × 5
- `waters` × 4
- `environments` × 3
- `environmentally-challenged` × 3
- `energy` × 2
- `waterford` × 1
- `environmental` × 1
- `waterloo` × 1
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
