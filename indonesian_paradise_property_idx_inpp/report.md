# Word Count Report: https://www.paradiseindonesia.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,619
- **env_word_count:** 31
- **env_orientation_raw:** 0.47%

## Multi-language alternates declared by site

- `en` → [https://paradiseindonesia.com/](https://paradiseindonesia.com/)
- `id` → [https://paradiseindonesia.com/id/](https://paradiseindonesia.com/id/)

## Sources cited (pages crawled)

1. [https://paradiseindonesia.com/](https://paradiseindonesia.com/) — `en`, 476 tokens, 4 env hits — keywords: `emiten`×2, `environmental`×1, `environment`×1
2. [https://paradiseindonesia.com/corporate/press-release](https://paradiseindonesia.com/corporate/press-release) — `en`, 79 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://paradiseindonesia.com/corporate/corporate-document](https://paradiseindonesia.com/corporate/corporate-document) — `en`, 52 tokens, 0 env hits
4. [https://paradiseindonesia.com/corporate/management-team](https://paradiseindonesia.com/corporate/management-team) — `en`, 2,289 tokens, 3 env hits — keywords: `air`×1, `sustainability`×1, `energy`×1
5. [https://paradiseindonesia.com/corporate/events](https://paradiseindonesia.com/corporate/events) — `en`, 69 tokens, 0 env hits
6. [https://paradiseindonesia.com/portfolio](https://paradiseindonesia.com/portfolio) — `en`, 260 tokens, 2 env hits — keywords: `waterfront`×2
7. [https://paradiseindonesia.com/corporate](https://paradiseindonesia.com/corporate) — `en`, 41 tokens, 0 env hits
8. [https://paradiseindonesia.com/corporate/investor-relations](https://paradiseindonesia.com/corporate/investor-relations) — `en`, 139 tokens, 6 env hits — keywords: `sustainability`×6
9. [https://paradiseindonesia.com/corporate/general-meeting-of-shareholders](https://paradiseindonesia.com/corporate/general-meeting-of-shareholders) — `en`, 142 tokens, 0 env hits
10. [https://paradiseindonesia.com/id](https://paradiseindonesia.com/id) — `id`, 489 tokens, 2 env hits — keywords: `emiten`×2
11. [https://paradiseindonesia.com/corporate/news](https://paradiseindonesia.com/corporate/news) — `id`, 140 tokens, 2 env hits — keywords: `emiten`×2
12. [https://paradiseindonesia.com/corporate/csr](https://paradiseindonesia.com/corporate/csr) — `en`, 190 tokens, 8 env hits — keywords: `sustainability`×3, `environment`×2, `sustainable`×2, `natural`×1
13. [https://paradiseindonesia.com/id/korporasi/press-release](https://paradiseindonesia.com/id/korporasi/press-release) — `id`, 75 tokens, 0 env hits
14. [https://paradiseindonesia.com/id/korporasi/dokumen-korporasi](https://paradiseindonesia.com/id/korporasi/dokumen-korporasi) — `id`, 50 tokens, 0 env hits
15. [https://paradiseindonesia.com/id/korporasi/tim-manajemen](https://paradiseindonesia.com/id/korporasi/tim-manajemen) — `id`, 2,128 tokens, 2 env hits — keywords: `air`×1, `energy`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 10
- `emiten` × 6
- `sustainable` × 4
- `environment` × 3
- `air` × 2
- `energy` × 2
- `waterfront` × 2
- `environmental` × 1
- `natural` × 1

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
