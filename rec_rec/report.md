# Word Count Report: https://www.recrec.vn

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 4,763
- **env_word_count:** 16
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `vi` → [https://recrec.vn/](https://recrec.vn/)

## Sources cited (pages crawled)

1. [https://recrec.vn/](https://recrec.vn/) — `vi`, 244 tokens, 1 env hits — keywords: `tự nhiên`×1
2. [https://recrec.vn/blog](https://recrec.vn/blog) — `vi`, 109 tokens, 1 env hits — keywords: `thân thiện với môi trường`×1
3. [https://recrec.vn/banh-phong-de-40g-vi-gochujang](https://recrec.vn/banh-phong-de-40g-vi-gochujang) — `vi`, 907 tokens, 1 env hits — keywords: `bảo vệ`×1
4. [https://recrec.vn/rec-rec-phieu-luu-ky](https://recrec.vn/rec-rec-phieu-luu-ky) — `vi`, 125 tokens, 0 env hits
5. [https://recrec.vn/banh-phong-de](https://recrec.vn/banh-phong-de) — `vi`, 45 tokens, 0 env hits
6. [https://recrec.vn/collections/all](https://recrec.vn/collections/all) — `vi`, 46 tokens, 0 env hits
7. [https://recrec.vn/san-pham-yeu-thich](https://recrec.vn/san-pham-yeu-thich) — `vi`, 43 tokens, 0 env hits
8. [https://recrec.vn/san-pham-da-xem](https://recrec.vn/san-pham-da-xem) — `vi`, 45 tokens, 0 env hits
9. [https://recrec.vn/snack-de-say-nguyen-con-giau-dam-10g-vi-trung-muoi](https://recrec.vn/snack-de-say-nguyen-con-giau-dam-10g-vi-trung-muoi) — `vi`, 915 tokens, 1 env hits — keywords: `bảo vệ`×1
10. [https://recrec.vn/new-mi-dam-de](https://recrec.vn/new-mi-dam-de) — `vi`, 48 tokens, 0 env hits
11. [https://recrec.vn/copy-of-banh-phong-de-40g-vi-mala](https://recrec.vn/copy-of-banh-phong-de-40g-vi-mala) — `vi`, 908 tokens, 1 env hits — keywords: `bảo vệ`×1
12. [https://recrec.vn/account](https://recrec.vn/account) — `vi`, 52 tokens, 0 env hits
13. [https://recrec.vn/search](https://recrec.vn/search) — `vi`, 43 tokens, 0 env hits
14. [https://recrec.vn/de-say](https://recrec.vn/de-say) — `vi`, 45 tokens, 0 env hits
15. [https://recrec.vn/mi-dam-de-rec-rec-vi-sot-ham-tieu-xanh](https://recrec.vn/mi-dam-de-rec-rec-vi-sot-ham-tieu-xanh) — `vi`, 1,188 tokens, 11 env hits — keywords: `nước`×5, `tự nhiên`×4, `bền vững`×1, `bảo vệ`×1

## Env-word breakdown (matched, in original language)

- `tự nhiên` × 5
- `nước` × 5
- `bảo vệ` × 4
- `thân thiện với môi trường` × 1
- `bền vững` × 1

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
