# Word Count Report: https://www.theboringsyndicate.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,182
- **env_word_count:** 10
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://theboringsyndicate.com/](https://theboringsyndicate.com/)

## Sources cited (pages crawled)

1. [https://theboringsyndicate.com/](https://theboringsyndicate.com/) — `en`, 240 tokens, 0 env hits
2. [https://theboringsyndicate.com/team](https://theboringsyndicate.com/team) — `en`, 322 tokens, 1 env hits — keywords: `environments`×1
3. [https://theboringsyndicate.com/blog](https://theboringsyndicate.com/blog) — `en`, 385 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://theboringsyndicate.com/earlystageinvestments](https://theboringsyndicate.com/earlystageinvestments) — `en`, 471 tokens, 0 env hits
5. [https://theboringsyndicate.com/studio](https://theboringsyndicate.com/studio) — `en`, 642 tokens, 0 env hits
6. [https://theboringsyndicate.com/portfolio](https://theboringsyndicate.com/portfolio) — `en`, 344 tokens, 0 env hits
7. [https://theboringsyndicate.com/blank-5](https://theboringsyndicate.com/blank-5) — `en`, 203 tokens, 0 env hits
8. [https://theboringsyndicate.com/post/a-capital-efficient-approach-to-building-tech-services-businesses](https://theboringsyndicate.com/post/a-capital-efficient-approach-to-building-tech-services-businesses) — `en`, 667 tokens, 5 env hits — keywords: `sustainability`×2, `preserves`×1, `environment`×1, `sustainable`×1
9. [https://theboringsyndicate.com/post/defining-the-start-up-legal-foundations-features-and-growth-trajectories](https://theboringsyndicate.com/post/defining-the-start-up-legal-foundations-features-and-growth-trajectories) — `en`, 678 tokens, 1 env hits — keywords: `environment`×1
10. [https://theboringsyndicate.com/post/why-first-time-founders-should-build-a-services-company](https://theboringsyndicate.com/post/why-first-time-founders-should-build-a-services-company) — `en`, 632 tokens, 0 env hits
11. [https://theboringsyndicate.com/post/product-vs-service-companies-the-strategic-differences-founders-must-understand](https://theboringsyndicate.com/post/product-vs-service-companies-the-strategic-differences-founders-must-understand) — `en`, 1,026 tokens, 2 env hits — keywords: `environments`×1, `wasted`×1
12. [https://theboringsyndicate.com/blank-6](https://theboringsyndicate.com/blank-6) — `en`, 572 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 3
- `environments` × 2
- `environment` × 2
- `preserves` × 1
- `sustainable` × 1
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
