# Word Count Report: https://www.fdcare.vn

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** vi
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,506
- **env_word_count:** 2
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://fdcare.vn/](https://fdcare.vn/)

## Sources cited (pages crawled)

1. [https://fdcare.vn/](https://fdcare.vn/) — `vi`, 1,020 tokens, 1 env hits — keywords: `nước`×1
2. [https://fdcare.vn/cau-hoi-thuong-gap](https://fdcare.vn/cau-hoi-thuong-gap) — `vi`, 83 tokens, 0 env hits
3. [https://fdcare.vn/cdn-cgi/l/email-protection](https://fdcare.vn/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
4. [https://fdcare.vn/nang-luc-chuyen-mon](https://fdcare.vn/nang-luc-chuyen-mon) — `vi`, 378 tokens, 0 env hits
5. [https://fdcare.vn/tin-tuc](https://fdcare.vn/tin-tuc) — `vi`, 207 tokens, 0 env hits
6. [https://fdcare.vn/bac-si?id=30&name=Nguyễn Lê Thành Tân](https://fdcare.vn/bac-si?id=30&name=Nguyễn Lê Thành Tân) — `vi`, 317 tokens, 0 env hits
7. [https://fdcare.vn/bac-si?id=25&name=Vũ Thị Mai Uyên](https://fdcare.vn/bac-si?id=25&name=Vũ Thị Mai Uyên) — `vi`, 322 tokens, 0 env hits
8. [https://fdcare.vn/tin-tuc/mien-phi-tam-soat-mo-noi-tang-so-luong-co-han-dang-ky-ngay](https://fdcare.vn/tin-tuc/mien-phi-tam-soat-mo-noi-tang-so-luong-co-han-dang-ky-ngay) — `vi`, 425 tokens, 0 env hits
9. [https://fdcare.vn/ve-chung-toi](https://fdcare.vn/ve-chung-toi) — `vi`, 621 tokens, 1 env hits — keywords: `hệ sinh thái`×1
10. [https://fdcare.vn/bac-si?id=26&name=Đỗ Đăng Trí](https://fdcare.vn/bac-si?id=26&name=Đỗ Đăng Trí) — `vi`, 320 tokens, 0 env hits
11. [https://fdcare.vn/bac-si?id=15&name=Trần Minh Hoàng](https://fdcare.vn/bac-si?id=15&name=Trần Minh Hoàng) — `vi`, 311 tokens, 0 env hits
12. [https://fdcare.vn/dich-vu-kham-tai-nha](https://fdcare.vn/dich-vu-kham-tai-nha) — `vi`, 564 tokens, 0 env hits
13. [https://fdcare.vn/bac-si?id=18&name=Phạm Đặng Đăng Khoa](https://fdcare.vn/bac-si?id=18&name=Phạm Đặng Đăng Khoa) — `vi`, 313 tokens, 0 env hits
14. [https://fdcare.vn/bac-si?id=28&name=Phạm Đình Oai](https://fdcare.vn/bac-si?id=28&name=Phạm Đình Oai) — `vi`, 315 tokens, 0 env hits
15. [https://fdcare.vn/giai-quyet-khieu-nai-tranh-chap](https://fdcare.vn/giai-quyet-khieu-nai-tranh-chap) — `vi`, 310 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `nước` × 1
- `hệ sinh thái` × 1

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
