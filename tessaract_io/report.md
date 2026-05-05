# Word Count Report: https://www.tessaract.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,304
- **env_word_count:** 6
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://www.tessaract.io/en-sg/pms](https://www.tessaract.io/en-sg/pms)

## Sources cited (pages crawled)

1. [https://tessaract.io/en-gb](https://tessaract.io/en-gb) — `en`, 514 tokens, 1 env hits — keywords: `wasted`×1
2. [https://tessaract.io/about](https://tessaract.io/about) — `en`, 1,356 tokens, 0 env hits
3. [https://tessaract.io/sitemap](https://tessaract.io/sitemap) — `en`, 78 tokens, 0 env hits
4. [https://tessaract.io/about?hsCtaTracking=cf971b3f-a058-4cd0-9bf2-4de44426eda4%7C359d96f9-5f86-44fe-9d7d-ccc1755b70b8&hsLang=en](https://tessaract.io/about?hsCtaTracking=cf971b3f-a058-4cd0-9bf2-4de44426eda4%7C359d96f9-5f86-44fe-9d7d-ccc1755b70b8&hsLang=en) — `en`, 1,356 tokens, 0 env hits
5. [https://tessaract.io/in-the-news](https://tessaract.io/in-the-news) — `en`, 463 tokens, 0 env hits
6. [https://tessaract.io/en-gb/lpm](https://tessaract.io/en-gb/lpm) — `en`, 643 tokens, 0 env hits
7. [https://tessaract.io/?hsLang=en-gb](https://tessaract.io/?hsLang=en-gb) — `en`, 514 tokens, 1 env hits — keywords: `wasted`×1
8. [https://tessaract.io/testimonials](https://tessaract.io/testimonials) — `en`, 339 tokens, 0 env hits
9. [https://tessaract.io/resources?hsLang=en-gb](https://tessaract.io/resources?hsLang=en-gb) — `en`, 297 tokens, 0 env hits
10. [https://tessaract.io/solutions/fund-accounting](https://tessaract.io/solutions/fund-accounting) — `en`, 514 tokens, 1 env hits — keywords: `wasted`×1
11. [https://tessaract.io/solutions/insurance-software](https://tessaract.io/solutions/insurance-software) — `en`, 514 tokens, 1 env hits — keywords: `wasted`×1
12. [https://tessaract.io/platform-functionality-0](https://tessaract.io/platform-functionality-0) — `en`, 1,142 tokens, 0 env hits
13. [https://tessaract.io/solutions/law-practice-management](https://tessaract.io/solutions/law-practice-management) — `en`, 514 tokens, 1 env hits — keywords: `wasted`×1
14. [https://tessaract.io/solutions/accounting-practice-management](https://tessaract.io/solutions/accounting-practice-management) — `en`, 514 tokens, 1 env hits — keywords: `wasted`×1
15. [https://tessaract.io/new-features](https://tessaract.io/new-features) — `en`, 546 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `wasted` × 6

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
