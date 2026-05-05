# Word Count Report: https://www.unumgroup.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,687
- **env_word_count:** 38
- **env_orientation_raw:** 0.57%

## Multi-language alternates declared by site

- `en` → [https://unumgroup.com/](https://unumgroup.com/)

## Sources cited (pages crawled)

1. [https://unumgroup.com/](https://unumgroup.com/) — `en`, 545 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://unumgroup.com/values](https://unumgroup.com/values) — `en`, 157 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://unumgroup.com/about](https://unumgroup.com/about) — `en`, 927 tokens, 2 env hits — keywords: `sustainability`×1, `ecology`×1
4. [https://unumgroup.com/impact-sustainability](https://unumgroup.com/impact-sustainability) — `en`, 656 tokens, 20 env hits — keywords: `sustainability`×12, `environmental`×5, `environment`×2, `climate`×1
5. [https://unumgroup.com/newsroom/2026/March/Unum-Group-named-one-of-the-Worlds-Most-Ethical-Companies](https://unumgroup.com/newsroom/2026/March/Unum-Group-named-one-of-the-Worlds-Most-Ethical-Companies) — `en`, 370 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://unumgroup.com/newsroom/archive?tag=Community Impact](https://unumgroup.com/newsroom/archive?tag=Community Impact) — `en`, 244 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://unumgroup.com/search](https://unumgroup.com/search) — `en`, 46 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://unumgroup.com/newsroom/categories/media-coverage](https://unumgroup.com/newsroom/categories/media-coverage) — `en`, 297 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://unumgroup.com/newsroom/2026/April/Unum-Group-Names-Steve-Jones-as-President-of-Colonial-Life](https://unumgroup.com/newsroom/2026/April/Unum-Group-Names-Steve-Jones-as-President-of-Colonial-Life) — `en`, 665 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://unumgroup.com/history](https://unumgroup.com/history) — `en`, 417 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://unumgroup.com/csr](https://unumgroup.com/csr) — `en`, 415 tokens, 3 env hits — keywords: `sustainability`×1, `sustainable`×1, `environment`×1
12. [https://unumgroup.com/newsroom/categories/blog](https://unumgroup.com/newsroom/categories/blog) — `en`, 1,023 tokens, 3 env hits — keywords: `environment`×2, `sustainability`×1
13. [https://unumgroup.com/newsroom/2024/August/Junior-Achievements-mission-supports-the-workforce-of-the-future](https://unumgroup.com/newsroom/2024/August/Junior-Achievements-mission-supports-the-workforce-of-the-future) — `en`, 478 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://unumgroup.com/newsroom/categories/news-releases](https://unumgroup.com/newsroom/categories/news-releases) — `en`, 447 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://unumgroup.com/inclusion-diversity](https://unumgroup.com/inclusion-diversity) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 25
- `environment` × 5
- `environmental` × 5
- `ecology` × 1
- `climate` × 1
- `sustainable` × 1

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
