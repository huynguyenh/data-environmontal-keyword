# Word Count Report: https://www.ais.th

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** th
- **languages_available:** th (primary: `th`)
- **translated:** 0
- **total_word_count:** 33,407
- **env_word_count:** 74
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `th` → [https://ais.th/consumers](https://ais.th/consumers)

## Sources cited (pages crawled)

1. [https://ais.th/consumers](https://ais.th/consumers) — `th`, 2,045 tokens, 2 env hits — keywords: `air`×2
2. [https://ais.th/about-us](https://ais.th/about-us) — `th`, 1,940 tokens, 2 env hits — keywords: `air`×2
3. [https://ais.th/business/enterprise/sustainability-business](https://ais.th/business/enterprise/sustainability-business) — `th`, 2,046 tokens, 9 env hits — keywords: `sustainable`×3, `air`×2, `energy`×2, `carbon`×1, `solar`×1
4. [https://ais.th/about-us/pr-news](https://ais.th/about-us/pr-news) — `th`, 2,635 tokens, 2 env hits — keywords: `air`×2
5. [https://ais.th/about-us/network-technology](https://ais.th/about-us/network-technology) — `th`, 1,943 tokens, 2 env hits — keywords: `air`×2
6. [https://ais.th/about-us/infinite-smes/knowledge](https://ais.th/about-us/infinite-smes/knowledge) — `th`, 2,040 tokens, 3 env hits — keywords: `air`×2, `waste`×1
7. [https://ais.th/about-us/network-technology/5g-for-consumer/connectivity](https://ais.th/about-us/network-technology/5g-for-consumer/connectivity) — `th`, 2,218 tokens, 3 env hits — keywords: `air`×2, `sustainability`×1
8. [https://ais.th/about-us/aunjai](https://ais.th/about-us/aunjai) — `th`, 1,948 tokens, 2 env hits — keywords: `air`×2
9. [https://ais.th/about-us/infinite-smes](https://ais.th/about-us/infinite-smes) — `th`, 2,190 tokens, 4 env hits — keywords: `air`×2, `sustainability`×2
10. [https://ais.th/about-us/network-technology/5g-for-industry](https://ais.th/about-us/network-technology/5g-for-industry) — `th`, 2,004 tokens, 3 env hits — keywords: `air`×3
11. [https://ais.th/about-us/network-technology/5g-for-consumer/living-network](https://ais.th/about-us/network-technology/5g-for-consumer/living-network) — `th`, 1,941 tokens, 2 env hits — keywords: `air`×2
12. [https://ais.th/about-us/network-technology/5g-for-consumer](https://ais.th/about-us/network-technology/5g-for-consumer) — `th`, 1,943 tokens, 2 env hits — keywords: `air`×2
13. [https://ais.th/en/about-us](https://ais.th/en/about-us) — `en`, 3,160 tokens, 7 env hits — keywords: `sustainability`×5, `air`×2
14. [https://ais.th/about-us/network-technology/5g-for-consumer/coverage](https://ais.th/about-us/network-technology/5g-for-consumer/coverage) — `th`, 1,943 tokens, 2 env hits — keywords: `air`×2
15. [https://ais.th/en/business/enterprise/sustainability-business](https://ais.th/en/business/enterprise/sustainability-business) — `en`, 3,411 tokens, 29 env hits — keywords: `sustainable`×9, `sustainability`×6, `environmental`×3, `energy`×3, `air`×2, `environment`×2, `emissions`×1, `waste`×1, `carbon`×1, `solar`×1

## Env-word breakdown (matched, in original language)

- `air` × 31
- `sustainability` × 14
- `sustainable` × 12
- `energy` × 5
- `environmental` × 3
- `carbon` × 2
- `solar` × 2
- `waste` × 2
- `environment` × 2
- `emissions` × 1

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
