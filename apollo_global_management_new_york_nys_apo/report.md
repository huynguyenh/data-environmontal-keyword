# Word Count Report: https://www.apollo.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,320
- **env_word_count:** 222
- **env_orientation_raw:** 1.21%

## Multi-language alternates declared by site

- `en` → [https://apollo.com/](https://apollo.com/)

## Sources cited (pages crawled)

1. [https://apollo.com/](https://apollo.com/) — `en`, 1,265 tokens, 18 env hits — keywords: `sustainability`×10, `energy`×4, `sustainable`×3, `environmental`×1
2. [https://apollo.com/aboutus](https://apollo.com/aboutus) — `en`, 1,297 tokens, 7 env hits — keywords: `sustainability`×6, `energy`×1
3. [https://apollo.com/impact](https://apollo.com/impact) — `en`, 1,725 tokens, 67 env hits — keywords: `sustainability`×35, `sustainable`×14, `energy`×10, `emissions`×4, `climate`×2, `environmental`×1, `waste`×1
4. [https://apollo.com/aboutus/apollo-history](https://apollo.com/aboutus/apollo-history) — `en`, 2,069 tokens, 15 env hits — keywords: `sustainability`×7, `energy`×5, `sustainable`×2, `climate`×1
5. [https://apollo.com/impact/transparency-reporting](https://apollo.com/impact/transparency-reporting) — `en`, 1,289 tokens, 50 env hits — keywords: `sustainability`×23, `sustainable`×11, `energy`×5, `emissions`×4, `climate`×3, `environmental`×2, `environment`×1, `waste`×1
6. [https://apollo.com/aboutus/leadership-and-people](https://apollo.com/aboutus/leadership-and-people) — `en`, 5,860 tokens, 7 env hits — keywords: `sustainability`×7
7. [https://apollo.com/impact/expanding-opportunity](https://apollo.com/impact/expanding-opportunity) — `en`, 894 tokens, 7 env hits — keywords: `sustainability`×6, `environment`×1
8. [https://apollo.com/impact/the-apollo-opportunity-foundation](https://apollo.com/impact/the-apollo-opportunity-foundation) — `en`, 998 tokens, 9 env hits — keywords: `sustainability`×9
9. [https://apollo.com/aboutus/leadership-and-people/marcus-villanueva](https://apollo.com/aboutus/leadership-and-people/marcus-villanueva) — `en`, 324 tokens, 6 env hits — keywords: `sustainability`×6
10. [https://apollo.com/aboutus/leadership-and-people/amit-joshi](https://apollo.com/aboutus/leadership-and-people/amit-joshi) — `en`, 324 tokens, 6 env hits — keywords: `sustainability`×6
11. [https://apollo.com/aboutus/leadership-and-people/cory-calvert](https://apollo.com/aboutus/leadership-and-people/cory-calvert) — `en`, 324 tokens, 6 env hits — keywords: `sustainability`×6
12. [https://apollo.com/aboutus/leadership-and-people/vikram-kavthekar](https://apollo.com/aboutus/leadership-and-people/vikram-kavthekar) — `en`, 486 tokens, 6 env hits — keywords: `sustainability`×6
13. [https://apollo.com/aboutus/leadership-and-people/angelo-lombardo](https://apollo.com/aboutus/leadership-and-people/angelo-lombardo) — `en`, 458 tokens, 6 env hits — keywords: `sustainability`×6
14. [https://apollo.com/aboutus/leadership-and-people/lixian-liu](https://apollo.com/aboutus/leadership-and-people/lixian-liu) — `en`, 464 tokens, 6 env hits — keywords: `sustainability`×6
15. [https://apollo.com/aboutus/leadership-and-people/nancy-de-liban](https://apollo.com/aboutus/leadership-and-people/nancy-de-liban) — `en`, 543 tokens, 6 env hits — keywords: `sustainability`×6

## Env-word breakdown (matched, in original language)

- `sustainability` × 145
- `sustainable` × 30
- `energy` × 25
- `emissions` × 8
- `climate` × 6
- `environmental` × 4
- `waste` × 2
- `environment` × 2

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
