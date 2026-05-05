# Word Count Report: https://www.juraganmaterial.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 14,037
- **env_word_count:** 28
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `id` → [https://juraganmaterial.id:443/](https://juraganmaterial.id:443/)

## Sources cited (pages crawled)

1. [https://juraganmaterial.id:443/](https://juraganmaterial.id:443/) — `id`, 1,594 tokens, 0 env hits
2. [https://juraganmaterial.id:443/kategori/sanitari-and-aksesorisnya](https://juraganmaterial.id:443/kategori/sanitari-and-aksesorisnya) — `id`, 792 tokens, 21 env hits — keywords: `air`×13, `wastafel`×6, `water`×2
3. [https://juraganmaterial.id:443/kategori/lantai/granite-tile](https://juraganmaterial.id:443/kategori/lantai/granite-tile) — `id`, 1,075 tokens, 0 env hits
4. [https://juraganmaterial.id:443/kebijakan-privasi](https://juraganmaterial.id:443/kebijakan-privasi) — `id`, 1,030 tokens, 0 env hits
5. [https://juraganmaterial.id:443/tentang-kami](https://juraganmaterial.id:443/tentang-kami) — `id`, 54 tokens, 0 env hits
6. [https://juraganmaterial.id:443/kategori/sistem-elektro](https://juraganmaterial.id:443/kategori/sistem-elektro) — `id`, 801 tokens, 0 env hits
7. [https://juraganmaterial.id:443/brand/roman](https://juraganmaterial.id:443/brand/roman) — `id`, 1,076 tokens, 3 env hits — keywords: `air`×3
8. [https://juraganmaterial.id:443/kategori/besi-beton-and-wiremesh/besi-beton](https://juraganmaterial.id:443/kategori/besi-beton-and-wiremesh/besi-beton) — `id`, 490 tokens, 0 env hits
9. [https://juraganmaterial.id:443/kemitraan](https://juraganmaterial.id:443/kemitraan) — `id`, 208 tokens, 0 env hits
10. [https://juraganmaterial.id:443/syarat-dan-ketentuan](https://juraganmaterial.id:443/syarat-dan-ketentuan) — `id`, 275 tokens, 0 env hits
11. [https://juraganmaterial.id:443/kategori/dinding/bata-ringan](https://juraganmaterial.id:443/kategori/dinding/bata-ringan) — `id`, 1,826 tokens, 2 env hits — keywords: `waste`×1, `air`×1
12. [https://juraganmaterial.id:443/kategori/cat-dan-pelapis-dinding](https://juraganmaterial.id:443/kategori/cat-dan-pelapis-dinding) — `id`, 863 tokens, 2 env hits — keywords: `water`×1, `water-based`×1
13. [https://juraganmaterial.id:443/kategori/material-alam](https://juraganmaterial.id:443/kategori/material-alam) — `id`, 649 tokens, 0 env hits
14. [https://juraganmaterial.id:443/kategori/bekisting/triplek](https://juraganmaterial.id:443/kategori/bekisting/triplek) — `id`, 1,687 tokens, 0 env hits
15. [https://juraganmaterial.id:443/kategori/besi-beton-and-wiremesh](https://juraganmaterial.id:443/kategori/besi-beton-and-wiremesh) — `id`, 1,617 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 17
- `wastafel` × 6
- `water` × 3
- `waste` × 1
- `water-based` × 1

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
