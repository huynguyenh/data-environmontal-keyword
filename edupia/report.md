# Word Count Report: https://www.edupia.vn

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 26,295
- **env_word_count:** 27
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `vi` → [https://edupia.vn/](https://edupia.vn/)

## Sources cited (pages crawled)

1. [https://edupia.vn/](https://edupia.vn/) — `vi`, 948 tokens, 4 env hits — keywords: `nước`×3, `hệ sinh thái`×1
2. [https://edupia.vn/about-us](https://edupia.vn/about-us) — `vi`, 1,231 tokens, 1 env hits — keywords: `nước`×1
3. [https://edupia.vn/quy-che-hoat-dong](https://edupia.vn/quy-che-hoat-dong) — `vi`, 3,381 tokens, 5 env hits — keywords: `bảo vệ`×2, `nước`×2, `độc hại`×1
4. [https://edupia.vn/khoa-hoc](https://edupia.vn/khoa-hoc) — `vi`, 823 tokens, 0 env hits
5. [https://edupia.vn/khoa-hoc/tieng-anh-lop-3/1](https://edupia.vn/khoa-hoc/tieng-anh-lop-3/1) — `vi`, 3,434 tokens, 0 env hits
6. [https://edupia.vn/vao-hoc](https://edupia.vn/vao-hoc) — `vi`, 347 tokens, 0 env hits
7. [https://edupia.vn/san-pham/edupia-pro](https://edupia.vn/san-pham/edupia-pro) — `vi`, 1,763 tokens, 3 env hits — keywords: `môi trường`×2, `tự nhiên`×1
8. [https://edupia.vn/chinh-sach-hoan-huy](https://edupia.vn/chinh-sach-hoan-huy) — `vi`, 798 tokens, 1 env hits — keywords: `bảo vệ`×1
9. [https://edupia.vn/chinh-sach-bao-mat](https://edupia.vn/chinh-sach-bao-mat) — `vi`, 1,065 tokens, 1 env hits — keywords: `bảo vệ`×1
10. [https://edupia.vn/news](https://edupia.vn/news) — `vi`, 1,151 tokens, 5 env hits — keywords: `môi trường`×4, `nước`×1
11. [https://edupia.vn/san-pham/edupia-self-learning](https://edupia.vn/san-pham/edupia-self-learning) — `vi`, 1,975 tokens, 3 env hits — keywords: `môi trường`×3
12. [https://edupia.vn/khoa-hoc/tieng-anh-lop-4/2](https://edupia.vn/khoa-hoc/tieng-anh-lop-4/2) — `vi`, 3,635 tokens, 0 env hits
13. [https://edupia.vn/khoa-hoc/tieng-anh-lop-5/3](https://edupia.vn/khoa-hoc/tieng-anh-lop-5/3) — `vi`, 3,986 tokens, 0 env hits
14. [https://edupia.vn/cam-nang](https://edupia.vn/cam-nang) — `vi`, 810 tokens, 0 env hits
15. [https://edupia.vn/home](https://edupia.vn/home) — `vi`, 948 tokens, 4 env hits — keywords: `nước`×3, `hệ sinh thái`×1

## Env-word breakdown (matched, in original language)

- `nước` × 10
- `môi trường` × 9
- `bảo vệ` × 4
- `hệ sinh thái` × 2
- `độc hại` × 1
- `tự nhiên` × 1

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
