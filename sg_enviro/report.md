# Word Count Report: https://www.sg-enviro.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,375
- **env_word_count:** 114
- **env_orientation_raw:** 2.12%

## Multi-language alternates declared by site

- `en` → [https://sg-enviro.com/](https://sg-enviro.com/)

## Sources cited (pages crawled)

1. [https://sg-enviro.com/](https://sg-enviro.com/) — `en`, 431 tokens, 23 env hits — keywords: `waste`×7, `water`×7, `sustainable`×5, `environmental`×1, `air`×1, `wastes`×1, `wastewater`×1
2. [https://sg-enviro.com/about-us](https://sg-enviro.com/about-us) — `en`, 330 tokens, 17 env hits — keywords: `sustainable`×4, `wastewater`×3, `environmental`×2, `ecological`×2, `environment`×2, `climate`×1, `water`×1, `waste`×1, `air`×1
3. [https://sg-enviro.com/product-service](https://sg-enviro.com/product-service) — `en`, 216 tokens, 4 env hits — keywords: `wastewater`×4
4. [https://sg-enviro.com/design-build](https://sg-enviro.com/design-build) — `en`, 253 tokens, 14 env hits — keywords: `water`×7, `waste`×6, `wastewater`×1
5. [https://sg-enviro.com/connect-with-us](https://sg-enviro.com/connect-with-us) — `en`, 138 tokens, 0 env hits
6. [https://sg-enviro.com/system-equipment-supply](https://sg-enviro.com/system-equipment-supply) — `en`, 283 tokens, 6 env hits — keywords: `water`×3, `waste`×2, `pollutant`×1
7. [https://sg-enviro.com/news](https://sg-enviro.com/news) — `en`, 747 tokens, 23 env hits — keywords: `water`×9, `wastewater`×6, `environmental`×4, `sustainability`×3, `climate`×1
8. [https://sg-enviro.com/2021/08/23/cyanide-detoxification](https://sg-enviro.com/2021/08/23/cyanide-detoxification) — `en`, 209 tokens, 2 env hits — keywords: `water`×2
9. [https://sg-enviro.com/2021/08/23/cyanide-detoxification-2](https://sg-enviro.com/2021/08/23/cyanide-detoxification-2) — `en`, 157 tokens, 2 env hits — keywords: `waste`×1, `water`×1
10. [https://sg-enviro.com/personal-data-protection-policy](https://sg-enviro.com/personal-data-protection-policy) — `en`, 1,929 tokens, 0 env hits
11. [https://sg-enviro.com/chemical-supply](https://sg-enviro.com/chemical-supply) — `en`, 209 tokens, 4 env hits — keywords: `wastewater`×2, `waste`×1, `water`×1
12. [https://sg-enviro.com/enquiry@sg-enviro.com](https://sg-enviro.com/enquiry@sg-enviro.com) — `?`, 0 tokens, 0 env hits
13. [https://sg-enviro.com/chemical-and-spare-part-supply](https://sg-enviro.com/chemical-and-spare-part-supply) — `en`, 156 tokens, 3 env hits — keywords: `wastewater`×1, `waste`×1, `water`×1
14. [https://sg-enviro.com/connecting-with-us](https://sg-enviro.com/connecting-with-us) — `?`, 0 tokens, 0 env hits
15. [https://sg-enviro.com/2021/08/23/sour-water-treatment](https://sg-enviro.com/2021/08/23/sour-water-treatment) — `en`, 317 tokens, 16 env hits — keywords: `water`×10, `waste`×6

## Env-word breakdown (matched, in original language)

- `water` × 42
- `waste` × 25
- `wastewater` × 18
- `sustainable` × 9
- `environmental` × 7
- `sustainability` × 3
- `air` × 2
- `ecological` × 2
- `climate` × 2
- `environment` × 2
- `wastes` × 1
- `pollutant` × 1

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
