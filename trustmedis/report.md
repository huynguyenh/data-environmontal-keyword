# Word Count Report: https://trustmedis.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,244
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://trustmedis.com/](https://trustmedis.com/)

## Sources cited (pages crawled)

1. [https://trustmedis.com/](https://trustmedis.com/) — `id`, 1,433 tokens, 0 env hits
2. [https://trustmedis.com/company-profile](https://trustmedis.com/company-profile) — `id`, 142 tokens, 0 env hits
3. [https://trustmedis.com/aplikasi-klinik](https://trustmedis.com/aplikasi-klinik) — `id`, 852 tokens, 0 env hits
4. [https://trustmedis.com/mitra](https://trustmedis.com/mitra) — `id`, 993 tokens, 0 env hits
5. [https://trustmedis.com/press-release](https://trustmedis.com/press-release) — `id`, 170 tokens, 0 env hits
6. [https://trustmedis.com/pelanggan](https://trustmedis.com/pelanggan) — `id`, 568 tokens, 0 env hits
7. [https://trustmedis.com/harga](https://trustmedis.com/harga) — `id`, 2,145 tokens, 0 env hits
8. [https://trustmedis.com/demo?utm_source=Trustmedis_Web&utm_medium=Link_Click&utm_campaign=Web_Organic&utm_id=CTA_Website](https://trustmedis.com/demo?utm_source=Trustmedis_Web&utm_medium=Link_Click&utm_campaign=Web_Organic&utm_id=CTA_Website) — `id`, 349 tokens, 0 env hits
9. [https://trustmedis.com/tentang-trustmedis](https://trustmedis.com/tentang-trustmedis) — `id`, 654 tokens, 0 env hits
10. [https://trustmedis.com/ebook-download-mbg-vol-2](https://trustmedis.com/ebook-download-mbg-vol-2) — `id`, 132 tokens, 0 env hits
11. [https://trustmedis.com/trustmedis-klinik-utama-rawat-inap-simklinik](https://trustmedis.com/trustmedis-klinik-utama-rawat-inap-simklinik) — `id`, 908 tokens, 0 env hits
12. [https://trustmedis.com/simpus](https://trustmedis.com/simpus) — `id`, 1,464 tokens, 0 env hits
13. [https://trustmedis.com/software-salon-trustmedis](https://trustmedis.com/software-salon-trustmedis) — `?`, 0 tokens, 0 env hits
14. [https://trustmedis.com/software-apotek](https://trustmedis.com/software-apotek) — `id`, 1,231 tokens, 0 env hits
15. [https://trustmedis.com/investasi](https://trustmedis.com/investasi) — `id`, 203 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
