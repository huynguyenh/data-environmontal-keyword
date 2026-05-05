# Word Count Report: https://www.ybb.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 22,554
- **env_word_count:** 29
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://ybb.io/](https://ybb.io/)

## Sources cited (pages crawled)

1. [https://ybb.io/](https://ybb.io/) — `en`, 364 tokens, 3 env hits — keywords: `environment`×2, `ecological`×1
2. [https://ybb.io/activity.html](https://ybb.io/activity.html) — `en`, 328 tokens, 0 env hits
3. [https://ybb.io/index.html](https://ybb.io/index.html) — `en`, 364 tokens, 3 env hits — keywords: `environment`×2, `ecological`×1
4. [https://ybb.io/news.html](https://ybb.io/news.html) — `en`, 390 tokens, 0 env hits
5. [https://ybb.io/activityInfo-113.html](https://ybb.io/activityInfo-113.html) — `en`, 2,135 tokens, 1 env hits — keywords: `environment`×1
6. [https://ybb.io/activityInfo-112.html](https://ybb.io/activityInfo-112.html) — `en`, 2,388 tokens, 5 env hits — keywords: `environment`×3, `natural`×1, `preserving`×1
7. [https://ybb.io/activityInfo-111.html](https://ybb.io/activityInfo-111.html) — `en`, 2,069 tokens, 3 env hits — keywords: `air`×1, `sustainable`×1, `environment`×1
8. [https://ybb.io/activityInfo-110.html](https://ybb.io/activityInfo-110.html) — `en`, 2,789 tokens, 5 env hits — keywords: `environments`×5
9. [https://ybb.io/activityInfo-108.html](https://ybb.io/activityInfo-108.html) — `en`, 2,398 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://ybb.io/activityInfo-42.html](https://ybb.io/activityInfo-42.html) — `en`, 2,064 tokens, 0 env hits
11. [https://ybb.io/activityInfo-41.html](https://ybb.io/activityInfo-41.html) — `en`, 2,709 tokens, 4 env hits — keywords: `natural`×1, `environment`×1, `energy`×1, `solar`×1
12. [https://ybb.io/activityInfo-40.html](https://ybb.io/activityInfo-40.html) — `en`, 3,511 tokens, 4 env hits — keywords: `energy`×2, `environments`×1, `environmental`×1
13. [https://ybb.io/activity-0.html](https://ybb.io/activity-0.html) — `en`, 328 tokens, 0 env hits
14. [https://ybb.io/activity-1.html](https://ybb.io/activity-1.html) — `en`, 328 tokens, 0 env hits
15. [https://ybb.io/activity-2.html](https://ybb.io/activity-2.html) — `en`, 389 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 10
- `environments` × 6
- `energy` × 3
- `ecological` × 2
- `natural` × 2
- `preserving` × 1
- `air` × 1
- `sustainable` × 1
- `sustainability` × 1
- `solar` × 1
- `environmental` × 1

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
