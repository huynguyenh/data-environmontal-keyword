# Word Count Report: https://www.flokq.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 36,970
- **env_word_count:** 1
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `id` → [https://www.flokq.com](https://www.flokq.com)
- `en` → [https://www.flokq.com/en](https://www.flokq.com/en)

## Sources cited (pages crawled)

1. [https://flokq.com/](https://flokq.com/) — `id`, 2,980 tokens, 0 env hits
2. [https://flokq.com/about](https://flokq.com/about) — `id`, 330 tokens, 0 env hits
3. [https://flokq.com/tanah-dijual-kecamatan-kramat-jati](https://flokq.com/tanah-dijual-kecamatan-kramat-jati) — `id`, 2,470 tokens, 0 env hits
4. [https://flokq.com/apartemen-sewa-kecamatan-pademangan](https://flokq.com/apartemen-sewa-kecamatan-pademangan) — `id`, 3,859 tokens, 0 env hits
5. [https://flokq.com/apartemen-dijual-cikokol](https://flokq.com/apartemen-dijual-cikokol) — `id`, 3,425 tokens, 1 env hits — keywords: `air`×1
6. [https://flokq.com/rumah-dijual-kecamatan-tanjung-priok](https://flokq.com/rumah-dijual-kecamatan-tanjung-priok) — `id`, 4,329 tokens, 0 env hits
7. [https://flokq.com/tanah-kabupaten-bogor-dijual](https://flokq.com/tanah-kabupaten-bogor-dijual) — `id`, 556 tokens, 0 env hits
8. [https://flokq.com/tanah-sewa-cikarang](https://flokq.com/tanah-sewa-cikarang) — `id`, 1,440 tokens, 0 env hits
9. [https://flokq.com/apartemen-sewa-kecamatan-kebon-jeruk](https://flokq.com/apartemen-sewa-kecamatan-kebon-jeruk) — `id`, 4,142 tokens, 0 env hits
10. [https://flokq.com/tanah-sewa-kecamatan-bekasi-utara](https://flokq.com/tanah-sewa-kecamatan-bekasi-utara) — `id`, 2,138 tokens, 0 env hits
11. [https://flokq.com/apartemen-dijual-kecamatan-cikarang-selatan](https://flokq.com/apartemen-dijual-kecamatan-cikarang-selatan) — `id`, 4,015 tokens, 0 env hits
12. [https://flokq.com/rumah-sewa-gading-serpong](https://flokq.com/rumah-sewa-gading-serpong) — `id`, 2,331 tokens, 0 env hits
13. [https://flokq.com/tanah-dijual-kecamatan-tangerang](https://flokq.com/tanah-dijual-kecamatan-tangerang) — `id`, 2,410 tokens, 0 env hits
14. [https://flokq.com/ruko-dijual-kecamatan-cipondoh](https://flokq.com/ruko-dijual-kecamatan-cipondoh) — `?`, 0 tokens, 0 env hits
15. [https://flokq.com/tanah-dijual-kecamatan-pasar-minggu](https://flokq.com/tanah-dijual-kecamatan-pasar-minggu) — `id`, 2,545 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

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
