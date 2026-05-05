# Word Count Report: https://www.zelosvc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,928
- **env_word_count:** 14
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://zelosvc.com/](https://zelosvc.com/)
- `zh` → [https://zelosvc.com/cn/home-cn/](https://zelosvc.com/cn/home-cn/)

## Sources cited (pages crawled)

1. [https://zelosvc.com/](https://zelosvc.com/) — `en`, 757 tokens, 1 env hits — keywords: `air`×1
2. [https://zelosvc.com/about](https://zelosvc.com/about) — `en`, 429 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://zelosvc.com/cn/about-cn](https://zelosvc.com/cn/about-cn) — `mixed`, 193 tokens, 0 env hits
4. [https://zelosvc.com/cn/home-cn](https://zelosvc.com/cn/home-cn) — `zh-cn`, 79 tokens, 0 env hits
5. [https://zelosvc.com/portfolio](https://zelosvc.com/portfolio) — `en`, 652 tokens, 2 env hits — keywords: `energy`×1, `air`×1
6. [https://zelosvc.com/home](https://zelosvc.com/home) — `en`, 757 tokens, 1 env hits — keywords: `air`×1
7. [https://zelosvc.com/funds](https://zelosvc.com/funds) — `en`, 775 tokens, 9 env hits — keywords: `energy`×5, `sustainable`×4
8. [https://zelosvc.com/cn/portfolio-cn](https://zelosvc.com/cn/portfolio-cn) — `zh-cn`, 84 tokens, 0 env hits
9. [https://zelosvc.com/cn/funds-cn](https://zelosvc.com/cn/funds-cn) — `mixed`, 202 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `sustainable` × 5
- `air` × 3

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
