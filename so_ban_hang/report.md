# Word Count Report: https://www.sobanhang.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** vi, en (primary: `vi`)
- **translated:** 0
- **total_word_count:** 12,145
- **env_word_count:** 13
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `vi` → [https://sobanhang.com/](https://sobanhang.com/)
- `en` → [https://sobanhang.com/en/](https://sobanhang.com/en/)

## Sources cited (pages crawled)

1. [https://sobanhang.com/](https://sobanhang.com/) — `vi`, 694 tokens, 2 env hits — keywords: `lãng phí`×2
2. [https://sobanhang.com/ban-hang-da-kenh](https://sobanhang.com/ban-hang-da-kenh) — `vi`, 410 tokens, 0 env hits
3. [https://sobanhang.com/dieu-khoan-dich-vu](https://sobanhang.com/dieu-khoan-dich-vu) — `vi`, 5,333 tokens, 10 env hits — keywords: `bảo vệ`×7, `nước`×3
4. [https://sobanhang.com/noi-dung/thue-hddt](https://sobanhang.com/noi-dung/thue-hddt) — `vi`, 603 tokens, 0 env hits
5. [https://sobanhang.com/xuat-hoa-don-dien-tu-tu-may-tinh-tien](https://sobanhang.com/xuat-hoa-don-dien-tu-tu-may-tinh-tien) — `vi`, 567 tokens, 0 env hits
6. [https://sobanhang.com/quan-ly-kinh-doanh-toan-dien](https://sobanhang.com/quan-ly-kinh-doanh-toan-dien) — `vi`, 273 tokens, 0 env hits
7. [https://sobanhang.com/giai-phap-tim-nguon-hang-si-gia-re](https://sobanhang.com/giai-phap-tim-nguon-hang-si-gia-re) — `vi`, 286 tokens, 1 env hits — keywords: `nước`×1
8. [https://sobanhang.com/cua-hang-an-uong](https://sobanhang.com/cua-hang-an-uong) — `vi`, 424 tokens, 0 env hits
9. [https://sobanhang.com/noi-dung/quan-ly-ban-hang](https://sobanhang.com/noi-dung/quan-ly-ban-hang) — `vi`, 731 tokens, 0 env hits
10. [https://sobanhang.com/vay-von-kinh-doanh](https://sobanhang.com/vay-von-kinh-doanh) — `vi`, 472 tokens, 0 env hits
11. [https://sobanhang.com/bat-dau-su-dung](https://sobanhang.com/bat-dau-su-dung) — `vi`, 465 tokens, 0 env hits
12. [https://sobanhang.com/ban-le-hien-dai](https://sobanhang.com/ban-le-hien-dai) — `vi`, 423 tokens, 0 env hits
13. [https://sobanhang.com/cham-soc-khach-hang](https://sobanhang.com/cham-soc-khach-hang) — `vi`, 372 tokens, 0 env hits
14. [https://sobanhang.com/web-ban-hang](https://sobanhang.com/web-ban-hang) — `vi`, 489 tokens, 0 env hits
15. [https://sobanhang.com/noi-dung/kinh-nghiem-kinh-doanh](https://sobanhang.com/noi-dung/kinh-nghiem-kinh-doanh) — `vi`, 603 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `bảo vệ` × 7
- `nước` × 4
- `lãng phí` × 2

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
