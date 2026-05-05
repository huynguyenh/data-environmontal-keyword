# Word Count Report: https://www.ouereit.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 4,363
- **env_word_count:** 52
- **env_orientation_raw:** 1.19%

## Sources cited (pages crawled)

1. [https://ouereit.com/](https://ouereit.com/) — `en`, 80 tokens, 0 env hits
2. [https://ouereit.com/sustainability.html](https://ouereit.com/sustainability.html) — `en`, 307 tokens, 13 env hits — keywords: `sustainability`×8, `environment`×2, `sustainable`×2, `climate`×1
3. [https://ouereit.com/stewarding-the-environment.html](https://ouereit.com/stewarding-the-environment.html) — `en`, 246 tokens, 9 env hits — keywords: `environment`×2, `sustainability`×2, `climate`×2, `preservation`×1, `natural`×1, `environmental`×1
4. [https://ouereit.com/sustainability-governance-structure.html](https://ouereit.com/sustainability-governance-structure.html) — `en`, 74 tokens, 6 env hits — keywords: `sustainability`×6
5. [https://ouereit.com/portfolio-overview.html](https://ouereit.com/portfolio-overview.html) — `en`, 205 tokens, 0 env hits
6. [https://ouereit.com/salesforce-tower.html](https://ouereit.com/salesforce-tower.html) — `en`, 299 tokens, 6 env hits — keywords: `sustainability`×2, `environmental`×1, `environment`×1, `energy`×1, `water`×1
7. [https://ouereit.com/strategy.html](https://ouereit.com/strategy.html) — `en`, 38 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://ouereit.com/green-financing-framework.html](https://ouereit.com/green-financing-framework.html) — `en`, 279 tokens, 11 env hits — keywords: `sustainable`×3, `energy`×2, `sustainability`×1, `environmental`×1, `pollution`×1, `water`×1, `environmentally`×1, `natural`×1
9. [https://ouereit.com/empowering-communities.html](https://ouereit.com/empowering-communities.html) — `en`, 639 tokens, 2 env hits — keywords: `environment`×1, `environmental`×1
10. [https://ouereit.com/crowne-plaza-changi-airport.html](https://ouereit.com/crowne-plaza-changi-airport.html) — `en`, 295 tokens, 0 env hits
11. [https://ouereit.com/building-trust.html](https://ouereit.com/building-trust.html) — `en`, 573 tokens, 3 env hits — keywords: `environmental`×1, `sustainability`×1, `sustainable`×1
12. [https://ouereit.com/hilton-singapore-orchard.html](https://ouereit.com/hilton-singapore-orchard.html) — `en`, 345 tokens, 0 env hits
13. [https://ouereit.com/profile.html](https://ouereit.com/profile.html) — `en`, 401 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://ouereit.com/sponsor.html](https://ouereit.com/sponsor.html) — `en`, 210 tokens, 0 env hits
15. [https://ouereit.com/one-raffles-place.html](https://ouereit.com/one-raffles-place.html) — `en`, 372 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 20
- `sustainable` × 8
- `environment` × 6
- `environmental` × 5
- `climate` × 3
- `energy` × 3
- `natural` × 2
- `water` × 2
- `preservation` × 1
- `pollution` × 1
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
