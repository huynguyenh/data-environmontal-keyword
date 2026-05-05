# Word Count Report: https://www.motion.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,773
- **env_word_count:** 112
- **env_orientation_raw:** 0.95%

## Multi-language alternates declared by site

- `en` → [https://motion.vc/](https://motion.vc/)

## Sources cited (pages crawled)

1. [https://motion.vc/](https://motion.vc/) — `en`, 610 tokens, 4 env hits — keywords: `energy`×4
2. [https://motion.vc/about](https://motion.vc/about) — `fr`, 4 tokens, 0 env hits
3. [https://motion.vc/content-hub/founders-spotlight-series-everimpact](https://motion.vc/content-hub/founders-spotlight-series-everimpact) — `en`, 1,134 tokens, 23 env hits — keywords: `emissions`×7, `carbon`×5, `energy`×3, `emission`×2, `environments`×2, `environmental`×1, `climate`×1, `sustainable`×1, `sustainability`×1
4. [https://motion.vc/ecosystem](https://motion.vc/ecosystem) — `en`, 1,396 tokens, 3 env hits — keywords: `energy`×3
5. [https://motion.vc/newsroom](https://motion.vc/newsroom) — `en`, 679 tokens, 3 env hits — keywords: `energy`×3
6. [https://motion.vc/portfolio](https://motion.vc/portfolio) — `fr`, 4 tokens, 0 env hits
7. [https://motion.vc/content-hub](https://motion.vc/content-hub) — `en`, 320 tokens, 3 env hits — keywords: `energy`×3
8. [https://motion.vc/thesis](https://motion.vc/thesis) — `en`, 83 tokens, 3 env hits — keywords: `energy`×3
9. [https://motion.vc/thesis-dev](https://motion.vc/thesis-dev) — `en`, 29 tokens, 1 env hits — keywords: `energy`×1
10. [https://motion.vc/content-hub/the-wind-propulsion-opportunity-could-suction-sails-dominate-the-retrofit-market](https://motion.vc/content-hub/the-wind-propulsion-opportunity-could-suction-sails-dominate-the-retrofit-market) — `en`, 2,756 tokens, 38 env hits — keywords: `carbon`×19, `energy`×7, `emissions`×4, `air`×4, `emission`×1, `externality`×1, `waterline`×1, `recyclable`×1
11. [https://motion.vc/content-hub/ceto](https://motion.vc/content-hub/ceto) — `en`, 865 tokens, 6 env hits — keywords: `energy`×3, `emissions`×1, `erode`×1, `carbon`×1
12. [https://motion.vc/content-hub/oceanscore](https://motion.vc/content-hub/oceanscore) — `en`, 919 tokens, 16 env hits — keywords: `emissions`×7, `carbon`×4, `energy`×3, `environmental`×2
13. [https://motion.vc/content-hub/moddule](https://motion.vc/content-hub/moddule) — `en`, 826 tokens, 6 env hits — keywords: `energy`×3, `carbon`×2, `eroding`×1
14. [https://motion.vc/content-hub/cargo-owners-are-rebuilding-their-voyage-workflows-from-the-inside-out](https://motion.vc/content-hub/cargo-owners-are-rebuilding-their-voyage-workflows-from-the-inside-out) — `en`, 1,053 tokens, 3 env hits — keywords: `energy`×3
15. [https://motion.vc/content-hub/crew-logistics-is-the-next-cost-line-getting-a-software-overhaul](https://motion.vc/content-hub/crew-logistics-is-the-next-cost-line-getting-a-software-overhaul) — `en`, 1,095 tokens, 3 env hits — keywords: `energy`×3

## Env-word breakdown (matched, in original language)

- `energy` × 42
- `carbon` × 31
- `emissions` × 19
- `air` × 4
- `emission` × 3
- `environmental` × 3
- `environments` × 2
- `climate` × 1
- `sustainable` × 1
- `sustainability` × 1
- `externality` × 1
- `waterline` × 1
- `recyclable` × 1
- `erode` × 1
- `eroding` × 1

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
