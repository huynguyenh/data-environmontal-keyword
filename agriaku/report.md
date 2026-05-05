# Word Count Report: https://www.agriaku.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,092
- **env_word_count:** 9
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://agriaku.com/](https://agriaku.com/)

## Sources cited (pages crawled)

1. [https://agriaku.com/](https://agriaku.com/) — `id`, 102 tokens, 0 env hits
2. [https://agriaku.com/about-us](https://agriaku.com/about-us) — `id`, 154 tokens, 0 env hits
3. [https://agriaku.com/blog](https://agriaku.com/blog) — `id`, 831 tokens, 1 env hits — keywords: `air`×1
4. [https://agriaku.com/mitra](https://agriaku.com/mitra) — `id`, 175 tokens, 0 env hits
5. [https://agriaku.com/aplikasi-agriaku-mitra-terbaru](https://agriaku.com/aplikasi-agriaku-mitra-terbaru) — `id`, 101 tokens, 0 env hits
6. [https://agriaku.com/apa-itu-agriaku-yuk-kenali-lebih-dekat](https://agriaku.com/apa-itu-agriaku-yuk-kenali-lebih-dekat) — `id`, 365 tokens, 0 env hits
7. [https://agriaku.com/inilah-keuntungan-bermitra-dengan-agriaku-omset-meningkat-untung-berlipat](https://agriaku.com/inilah-keuntungan-bermitra-dengan-agriaku-omset-meningkat-untung-berlipat) — `id`, 380 tokens, 1 env hits — keywords: `air`×1
8. [https://agriaku.com/aplikasi-agriaku-solusi-menguntungkan-bagi-mitra](https://agriaku.com/aplikasi-agriaku-solusi-menguntungkan-bagi-mitra) — `id`, 291 tokens, 0 env hits
9. [https://agriaku.com/jadi-pulau-organik-bali-targetkan-45-ribu-hektare-di-akhir-2022](https://agriaku.com/jadi-pulau-organik-bali-targetkan-45-ribu-hektare-di-akhir-2022) — `id`, 383 tokens, 0 env hits
10. [https://agriaku.com/jenis-pupuk-dan-manfaatnya](https://agriaku.com/jenis-pupuk-dan-manfaatnya) — `id`, 904 tokens, 2 env hits — keywords: `air`×1, `natural`×1
11. [https://agriaku.com/tanaman-azolla-dan-segudang-manfaatnya](https://agriaku.com/tanaman-azolla-dan-segudang-manfaatnya) — `id`, 501 tokens, 3 env hits — keywords: `air`×3
12. [https://agriaku.com/cangkang-telur-untuk-tanaman](https://agriaku.com/cangkang-telur-untuk-tanaman) — `id`, 457 tokens, 2 env hits — keywords: `air`×2
13. [https://agriaku.com/mitra-agriaku-kisah-ibu-arti-membangun-usaha-toko-pertaniannya](https://agriaku.com/mitra-agriaku-kisah-ibu-arti-membangun-usaha-toko-pertaniannya) — `id`, 565 tokens, 0 env hits
14. [https://agriaku.com/manfaat-terong-hijau](https://agriaku.com/manfaat-terong-hijau) — `id`, 453 tokens, 0 env hits
15. [https://agriaku.com/penghasil-padi-terbesar-di-indonesia-ada-di-mana](https://agriaku.com/penghasil-padi-terbesar-di-indonesia-ada-di-mana) — `id`, 430 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 8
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
