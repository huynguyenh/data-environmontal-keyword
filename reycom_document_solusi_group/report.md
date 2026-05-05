# Word Count Report: https://www.rds.co.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,238
- **env_word_count:** 8
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://rds.co.id/](https://rds.co.id/)

## Sources cited (pages crawled)

1. [https://rds.co.id/](https://rds.co.id/) — `en`, 500 tokens, 1 env hits — keywords: `preservation`×1
2. [https://rds.co.id/about-us](https://rds.co.id/about-us) — `en`, 718 tokens, 0 env hits
3. [https://rds.co.id/rds-group-csr-program-green-office-for-brighter-tomorrow-building-a-sustainable-workspace-culture](https://rds.co.id/rds-group-csr-program-green-office-for-brighter-tomorrow-building-a-sustainable-workspace-culture) — `id`, 401 tokens, 3 env hits — keywords: `sustainable`×3
4. [https://rds.co.id/printing-creative-services](https://rds.co.id/printing-creative-services) — `en`, 271 tokens, 0 env hits
5. [https://rds.co.id/pentingnya-certificate-lifecycle-management-dalam-keamanan-digital](https://rds.co.id/pentingnya-certificate-lifecycle-management-dalam-keamanan-digital) — `id`, 761 tokens, 0 env hits
6. [https://rds.co.id/syntech-perkuat-transformasi-digital-underwriting-dan-klaim-asuransi-di-forum-peruji-2025](https://rds.co.id/syntech-perkuat-transformasi-digital-underwriting-dan-klaim-asuransi-di-forum-peruji-2025) — `id`, 487 tokens, 0 env hits
7. [https://rds.co.id/rds-sponsorship-2022](https://rds.co.id/rds-sponsorship-2022) — `id`, 895 tokens, 0 env hits
8. [https://rds.co.id/healthcare-management](https://rds.co.id/healthcare-management) — `en`, 997 tokens, 1 env hits — keywords: `air`×1
9. [https://rds.co.id/video](https://rds.co.id/video) — `en`, 208 tokens, 0 env hits
10. [https://rds.co.id/system-integration](https://rds.co.id/system-integration) — `en`, 181 tokens, 0 env hits
11. [https://rds.co.id/transformasi-teknologi-rfid-indonesia](https://rds.co.id/transformasi-teknologi-rfid-indonesia) — `id`, 998 tokens, 0 env hits
12. [https://rds.co.id/business-process-outsourcing](https://rds.co.id/business-process-outsourcing) — `en`, 345 tokens, 2 env hits — keywords: `preservation`×2
13. [https://rds.co.id/line-of-business](https://rds.co.id/line-of-business) — `en`, 150 tokens, 1 env hits — keywords: `preservation`×1
14. [https://rds.co.id/blog](https://rds.co.id/blog) — `en`, 103 tokens, 0 env hits
15. [https://rds.co.id/insight](https://rds.co.id/insight) — `en`, 223 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preservation` × 4
- `sustainable` × 3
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
