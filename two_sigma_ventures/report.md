# Word Count Report: https://twosigmaventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,775
- **env_word_count:** 8
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://twosigma.com/ventures](https://twosigma.com/ventures)

## Sources cited (pages crawled)

1. [https://twosigma.com/ventures](https://twosigma.com/ventures) — `en`, 94 tokens, 0 env hits
2. [https://twosigma.com/about-us](https://twosigma.com/about-us) — `en`, 1,822 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
3. [https://twosigma.com/projects/environmental-defense-fund](https://twosigma.com/projects/environmental-defense-fund) — `en`, 244 tokens, 0 env hits
4. [https://twosigma.com/topic/markets-economy](https://twosigma.com/topic/markets-economy) — `en`, 355 tokens, 0 env hits
5. [https://twosigma.com/offices](https://twosigma.com/offices) — `en`, 671 tokens, 0 env hits
6. [https://twosigma.com/insights](https://twosigma.com/insights) — `en`, 1,312 tokens, 3 env hits — keywords: `sustainability`×3
7. [https://twosigma.com/news-and-culture](https://twosigma.com/news-and-culture) — `en`, 983 tokens, 1 env hits — keywords: `environment`×1
8. [https://twosigma.com/topic/data-science](https://twosigma.com/topic/data-science) — `en`, 368 tokens, 0 env hits
9. [https://twosigma.com/topic/engineering](https://twosigma.com/topic/engineering) — `en`, 389 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://twosigma.com/graduate-students](https://twosigma.com/graduate-students) — `en`, 691 tokens, 0 env hits
11. [https://twosigma.com/](https://twosigma.com/) — `en`, 424 tokens, 0 env hits
12. [https://twosigma.com/accessibility-statement](https://twosigma.com/accessibility-statement) — `en`, 254 tokens, 0 env hits
13. [https://twosigma.com/investors](https://twosigma.com/investors) — `en`, 210 tokens, 0 env hits
14. [https://twosigma.com/undergraduate-students](https://twosigma.com/undergraduate-students) — `en`, 671 tokens, 1 env hits — keywords: `energy`×1
15. [https://twosigma.com/businesses](https://twosigma.com/businesses) — `en`, 287 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 4
- `energy` × 2
- `natural` × 1
- `environment` × 1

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
