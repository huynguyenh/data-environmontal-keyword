# Word Count Report: https://www.diagnos.co.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,304
- **env_word_count:** 10
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://diagnos.co.id/](https://diagnos.co.id/)

## Sources cited (pages crawled)

1. [https://diagnos.co.id/](https://diagnos.co.id/) — `id`, 2,503 tokens, 2 env hits — keywords: `air`×2
2. [https://diagnos.co.id/homecare-service](https://diagnos.co.id/homecare-service) — `id`, 379 tokens, 0 env hits
3. [https://diagnos.co.id/keberlanjutan](https://diagnos.co.id/keberlanjutan) — `id`, 255 tokens, 0 env hits
4. [https://diagnos.co.id/artikel-kesehatan](https://diagnos.co.id/artikel-kesehatan) — `id`, 894 tokens, 0 env hits
5. [https://diagnos.co.id/lokasi-klinik](https://diagnos.co.id/lokasi-klinik) — `id`, 354 tokens, 0 env hits
6. [https://diagnos.co.id/tes-laboratorium](https://diagnos.co.id/tes-laboratorium) — `id`, 284 tokens, 0 env hits
7. [https://diagnos.co.id/id/infeksi-saluran-kemih-penyebab-gejala-diagnosa-dan-pencegahan](https://diagnos.co.id/id/infeksi-saluran-kemih-penyebab-gejala-diagnosa-dan-pencegahan) — `id`, 982 tokens, 7 env hits — keywords: `air`×7
8. [https://diagnos.co.id/manajemen-laboratorium](https://diagnos.co.id/manajemen-laboratorium) — `id`, 478 tokens, 0 env hits
9. [https://diagnos.co.id/layanan-klinik](https://diagnos.co.id/layanan-klinik) — `id`, 413 tokens, 0 env hits
10. [https://diagnos.co.id/id/ekspansi-diagnos-ke-batam-simak-keunggulannya](https://diagnos.co.id/id/ekspansi-diagnos-ke-batam-simak-keunggulannya) — `id`, 644 tokens, 1 env hits — keywords: `air`×1
11. [https://diagnos.co.id/konsultasi-dokter](https://diagnos.co.id/konsultasi-dokter) — `id`, 485 tokens, 0 env hits
12. [https://diagnos.co.id/id/dnaandme-premium-tes-dna-untuk-hidup-lebih-sehat](https://diagnos.co.id/id/dnaandme-premium-tes-dna-untuk-hidup-lebih-sehat) — `id`, 1,029 tokens, 0 env hits
13. [https://diagnos.co.id/tentang-kami](https://diagnos.co.id/tentang-kami) — `id`, 442 tokens, 0 env hits
14. [https://diagnos.co.id/hubungan-investor](https://diagnos.co.id/hubungan-investor) — `id`, 2,974 tokens, 0 env hits
15. [https://diagnos.co.id/id/test-laboratorium-categories/lipid](https://diagnos.co.id/id/test-laboratorium-categories/lipid) — `id`, 188 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 10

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
