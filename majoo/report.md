# Word Count Report: https://www.majoo.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 26,153
- **env_word_count:** 116
- **env_orientation_raw:** 0.44%

## Multi-language alternates declared by site

- `id` → [https://majoo.id/](https://majoo.id/)

## Sources cited (pages crawled)

1. [https://majoo.id/](https://majoo.id/) — `id`, 2,177 tokens, 0 env hits
2. [https://majoo.id/solusi/detail/10-contoh-mission-statement-inspirasi-misi-perusahaan-yang-menginspirasi-dan-efektif](https://majoo.id/solusi/detail/10-contoh-mission-statement-inspirasi-misi-perusahaan-yang-menginspirasi-dan-efektif) — `id`, 1,213 tokens, 3 env hits — keywords: `sustainable`×1, `energy`×1, `eco-friendly`×1
3. [https://majoo.id/solusi/detail/missionary-selling](https://majoo.id/solusi/detail/missionary-selling) — `id`, 1,769 tokens, 0 env hits
4. [https://majoo.id/solusi/detail/mission-statement-adalah](https://majoo.id/solusi/detail/mission-statement-adalah) — `id`, 1,787 tokens, 0 env hits
5. [https://majoo.id/solusi/detail/sustainability-report](https://majoo.id/solusi/detail/sustainability-report) — `id`, 2,143 tokens, 41 env hits — keywords: `sustainability`×37, `emiten`×2, `sustainable`×1, `air`×1
6. [https://majoo.id/solusi/detail/sustainable-business](https://majoo.id/solusi/detail/sustainable-business) — `id`, 1,949 tokens, 50 env hits — keywords: `sustainable`×37, `sustainability`×7, `energy`×2, `water`×2, `waste`×2
7. [https://majoo.id/solusi/detail/online-single-submission](https://majoo.id/solusi/detail/online-single-submission) — `id`, 2,192 tokens, 0 env hits
8. [https://majoo.id/solusi/detail/sustainability-adalah](https://majoo.id/solusi/detail/sustainability-adalah) — `id`, 2,130 tokens, 22 env hits — keywords: `sustainability`×22
9. [https://majoo.id/solusi-bisnis/enterprise?section=consulting-b2b-services](https://majoo.id/solusi-bisnis/enterprise?section=consulting-b2b-services) — `id`, 1,419 tokens, 0 env hits
10. [https://majoo.id/solusi-bisnis/hospitality-and-service?section=play-public-services](https://majoo.id/solusi-bisnis/hospitality-and-service?section=play-public-services) — `id`, 1,634 tokens, 0 env hits
11. [https://majoo.id/solusi-bisnis/enterprise?section=contracting-project-services](https://majoo.id/solusi-bisnis/enterprise?section=contracting-project-services) — `id`, 1,419 tokens, 0 env hits
12. [https://majoo.id/solusi-bisnis/enterprise?section=production-manufacturing](https://majoo.id/solusi-bisnis/enterprise?section=production-manufacturing) — `id`, 1,419 tokens, 0 env hits
13. [https://majoo.id/solusi-bisnis/hospitality-and-service?section=automotive-services](https://majoo.id/solusi-bisnis/hospitality-and-service?section=automotive-services) — `id`, 1,634 tokens, 0 env hits
14. [https://majoo.id/solusi-bisnis/hospitality-and-service?section=beauty-wellness](https://majoo.id/solusi-bisnis/hospitality-and-service?section=beauty-wellness) — `id`, 1,634 tokens, 0 env hits
15. [https://majoo.id/solusi-bisnis/hospitality-and-service](https://majoo.id/solusi-bisnis/hospitality-and-service) — `id`, 1,634 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 66
- `sustainable` × 39
- `energy` × 3
- `emiten` × 2
- `water` × 2
- `waste` × 2
- `eco-friendly` × 1
- `air` × 1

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
