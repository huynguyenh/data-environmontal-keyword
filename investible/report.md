# Word Count Report: https://www.investible.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 36,550
- **env_word_count:** 301
- **env_orientation_raw:** 0.82%

## Multi-language alternates declared by site

- `en` → [https://investible.com/](https://investible.com/)

## Sources cited (pages crawled)

1. [https://investible.com/](https://investible.com/) — `en`, 1,045 tokens, 5 env hits — keywords: `climate`×5
2. [https://investible.com/team](https://investible.com/team) — `en`, 3,266 tokens, 14 env hits — keywords: `climate`×7, `sustainability`×3, `environmental`×1, `conservation`×1, `water-tech`×1, `sustainable`×1
3. [https://investible.com/get-investment](https://investible.com/get-investment) — `en`, 2,012 tokens, 9 env hits — keywords: `climate`×8, `environment`×1
4. [https://investible.com/club-investible](https://investible.com/club-investible) — `en`, 7,011 tokens, 13 env hits — keywords: `climate`×5, `energy`×3, `waste`×2, `carbon`×1, `sustainable`×1, `recycling`×1
5. [https://investible.com/methodology](https://investible.com/methodology) — `en`, 1,654 tokens, 7 env hits — keywords: `climate`×6, `sustainable`×1
6. [https://investible.com/copyright](https://investible.com/copyright) — `en`, 727 tokens, 3 env hits — keywords: `climate`×3
7. [https://investible.com/early-stage-fund-3](https://investible.com/early-stage-fund-3) — `en`, 1,317 tokens, 3 env hits — keywords: `climate`×3
8. [https://investible.com/portfolio](https://investible.com/portfolio) — `mixed`, 5,635 tokens, 7 env hits — keywords: `climate`×5, `carbon`×2
9. [https://investible.com/blog](https://investible.com/blog) — `en`, 5,401 tokens, 84 env hits — keywords: `climate`×40, `energy`×12, `carbon`×8, `solar`×6, `sustainable`×4, `emission`×2, `waste`×2, `recycling`×2, `environmental`×2, `natural`×2, `recycled`×2, `emissions`×2
10. [https://investible.com/climate-tech](https://investible.com/climate-tech) — `en`, 4,618 tokens, 137 env hits — keywords: `climate`×123, `carbon`×3, `energy`×3, `emissions`×2, `preserve`×1, `environment`×1, `sustainable`×1, `waste`×1, `natural`×1, `solar`×1
11. [https://investible.com/company/airrobe](https://investible.com/company/airrobe) — `en`, 823 tokens, 6 env hits — keywords: `climate`×4, `sustainability`×1, `recycled`×1
12. [https://investible.com/company/akin](https://investible.com/company/akin) — `en`, 725 tokens, 3 env hits — keywords: `climate`×3
13. [https://investible.com/company/apate-ai](https://investible.com/company/apate-ai) — `en`, 767 tokens, 3 env hits — keywords: `climate`×3
14. [https://investible.com/company/applied-ev](https://investible.com/company/applied-ev) — `en`, 792 tokens, 4 env hits — keywords: `climate`×4
15. [https://investible.com/company/baskit](https://investible.com/company/baskit) — `en`, 757 tokens, 3 env hits — keywords: `climate`×3

## Env-word breakdown (matched, in original language)

- `climate` × 222
- `energy` × 18
- `carbon` × 14
- `sustainable` × 8
- `solar` × 7
- `waste` × 5
- `sustainability` × 4
- `emissions` × 4
- `environmental` × 3
- `recycling` × 3
- `natural` × 3
- `recycled` × 3
- `environment` × 2
- `emission` × 2
- `conservation` × 1
- `water-tech` × 1
- `preserve` × 1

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
