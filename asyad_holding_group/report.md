# Word Count Report: https://www.asyadgroup.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,190
- **env_word_count:** 32
- **env_orientation_raw:** 0.76%

## Multi-language alternates declared by site

- `en` → [https://asyadgroup.com/](https://asyadgroup.com/)

## Sources cited (pages crawled)

1. [https://asyadgroup.com/](https://asyadgroup.com/) — `en`, 362 tokens, 3 env hits — keywords: `energy`×2, `environment`×1
2. [https://asyadgroup.com/about-us/our-people](https://asyadgroup.com/about-us/our-people) — `en`, 65 tokens, 0 env hits
3. [https://asyadgroup.com/about-us](https://asyadgroup.com/about-us) — `en`, 605 tokens, 13 env hits — keywords: `sustainability`×4, `sustainable`×3, `environment`×2, `environmental`×2, `eco-friendly`×1, `preserves`×1
4. [https://asyadgroup.com/about-us/our-approach](https://asyadgroup.com/about-us/our-approach) — `en`, 330 tokens, 3 env hits — keywords: `energy`×2, `sustainable`×1
5. [https://asyadgroup.com/about](https://asyadgroup.com/about) — `en`, 261 tokens, 0 env hits
6. [https://asyadgroup.com/about-us/our-people/sh-osama-h-alsayed-chairman](https://asyadgroup.com/about-us/our-people/sh-osama-h-alsayed-chairman) — `en`, 341 tokens, 1 env hits — keywords: `energy`×1
7. [https://asyadgroup.com/about-us/our-people/mr-faisal-alsayed](https://asyadgroup.com/about-us/our-people/mr-faisal-alsayed) — `en`, 222 tokens, 0 env hits
8. [https://asyadgroup.com/about-us/our-people/mr-ghassan-al-amoudi](https://asyadgroup.com/about-us/our-people/mr-ghassan-al-amoudi) — `en`, 287 tokens, 0 env hits
9. [https://asyadgroup.com/about-us/our-people/javaid-akhtar](https://asyadgroup.com/about-us/our-people/javaid-akhtar) — `en`, 159 tokens, 0 env hits
10. [https://asyadgroup.com/about-us/our-people-2/sh-osama-h-alsayed-chairman](https://asyadgroup.com/about-us/our-people-2/sh-osama-h-alsayed-chairman) — `en`, 341 tokens, 1 env hits — keywords: `energy`×1
11. [https://asyadgroup.com/2025/03/10/asyad-holding-company-hosts-its-annual-ramadan-iftar](https://asyadgroup.com/2025/03/10/asyad-holding-company-hosts-its-annual-ramadan-iftar) — `en`, 97 tokens, 1 env hits — keywords: `environment`×1
12. [https://asyadgroup.com/our-business/public-private-partnerships](https://asyadgroup.com/our-business/public-private-partnerships) — `en`, 673 tokens, 3 env hits — keywords: `wastewater`×1, `water`×1, `energy`×1
13. [https://asyadgroup.com/our-business/european-medical-center](https://asyadgroup.com/our-business/european-medical-center) — `?`, 0 tokens, 0 env hits
14. [https://asyadgroup.com/our-business/energy-wafi-shell](https://asyadgroup.com/our-business/energy-wafi-shell) — `en`, 214 tokens, 6 env hits — keywords: `energy`×6
15. [https://asyadgroup.com/aviation](https://asyadgroup.com/aviation) — `en`, 233 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `energy` × 14
- `environment` × 4
- `sustainable` × 4
- `sustainability` × 4
- `environmental` × 2
- `eco-friendly` × 1
- `preserves` × 1
- `wastewater` × 1
- `water` × 1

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
