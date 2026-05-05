# Word Count Report: https://www.astronauts.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 8,060
- **env_word_count:** 18
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `id` → [https://astronauts.id/](https://astronauts.id/)

## Sources cited (pages crawled)

1. [https://astronauts.id/](https://astronauts.id/) — `id`, 177 tokens, 1 env hits — keywords: `air`×1
2. [https://astronauts.id/c/cokelat-3567](https://astronauts.id/c/cokelat-3567) — `id`, 410 tokens, 1 env hits — keywords: `air`×1
3. [https://astronauts.id/promo/daily-protein-af](https://astronauts.id/promo/daily-protein-af) — `mixed`, 1,386 tokens, 1 env hits — keywords: `natural`×1
4. [https://astronauts.id/sites/jaminan-segar](https://astronauts.id/sites/jaminan-segar) — `id`, 293 tokens, 0 env hits
5. [https://astronauts.id/c/vitamin-2906](https://astronauts.id/c/vitamin-2906) — `id`, 428 tokens, 2 env hits — keywords: `air`×1, `natural`×1
6. [https://astronauts.id/sites/area](https://astronauts.id/sites/area) — `id`, 41 tokens, 0 env hits
7. [https://astronauts.id/c/perawatan-hewan-2810](https://astronauts.id/c/perawatan-hewan-2810) — `id`, 445 tokens, 1 env hits — keywords: `air`×1
8. [https://astronauts.id/c/skincare-5894](https://astronauts.id/c/skincare-5894) — `id`, 179 tokens, 1 env hits — keywords: `air`×1
9. [https://astronauts.id/c/flavours-of-korea-14695](https://astronauts.id/c/flavours-of-korea-14695) — `id`, 408 tokens, 1 env hits — keywords: `air`×1
10. [https://astronauts.id/promo/pengguna-baru](https://astronauts.id/promo/pengguna-baru) — `en`, 1,254 tokens, 3 env hits — keywords: `air`×3
11. [https://astronauts.id/c/perlengkapan-pesta-6654](https://astronauts.id/c/perlengkapan-pesta-6654) — `id`, 372 tokens, 1 env hits — keywords: `air`×1
12. [https://astronauts.id/c/sarapan-2871](https://astronauts.id/c/sarapan-2871) — `id`, 468 tokens, 1 env hits — keywords: `air`×1
13. [https://astronauts.id/promo/electronics](https://astronauts.id/promo/electronics) — `en`, 1,134 tokens, 2 env hits — keywords: `recharge`×2
14. [https://astronauts.id/c/kebutuhan-ibu-bayi-2748](https://astronauts.id/c/kebutuhan-ibu-bayi-2748) — `id`, 382 tokens, 1 env hits — keywords: `air`×1
15. [https://astronauts.id/c/perawatan-mulut-3583](https://astronauts.id/c/perawatan-mulut-3583) — `en`, 683 tokens, 2 env hits — keywords: `air`×1, `natural`×1

## Env-word breakdown (matched, in original language)

- `air` × 13
- `natural` × 3
- `recharge` × 2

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
