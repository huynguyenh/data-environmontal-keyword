# Word Count Report: https://www.vucar.vn

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 11,460
- **env_word_count:** 11
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `vi` → [https://vucar.vn/](https://vucar.vn/)

## Sources cited (pages crawled)

1. [https://vucar.vn/](https://vucar.vn/) — `vi`, 1,033 tokens, 0 env hits
2. [https://vucar.vn/mua-ban/o-to-cu](https://vucar.vn/mua-ban/o-to-cu) — `vi`, 406 tokens, 0 env hits
3. [https://vucar.vn/ban-xe/thong-tin](https://vucar.vn/ban-xe/thong-tin) — `vi`, 28 tokens, 0 env hits
4. [https://vucar.vn/cdn-cgi/l/email-protection](https://vucar.vn/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
5. [https://vucar.vn/ve-chung-toi](https://vucar.vn/ve-chung-toi) — `vi`, 1,589 tokens, 0 env hits
6. [https://vucar.vn/gioi-thieu-ban-be](https://vucar.vn/gioi-thieu-ban-be) — `vi`, 407 tokens, 0 env hits
7. [https://vucar.vn/phat-nguoi](https://vucar.vn/phat-nguoi) — `vi`, 15 tokens, 0 env hits
8. [https://vucar.vn/thu-mua-o-to-cu](https://vucar.vn/thu-mua-o-to-cu) — `vi`, 1,902 tokens, 0 env hits
9. [https://vucar.vn/ban-xe-xang-len-xe-dien](https://vucar.vn/ban-xe-xang-len-xe-dien) — `vi`, 309 tokens, 0 env hits
10. [https://vucar.vn/gia-xe-o-to-cu](https://vucar.vn/gia-xe-o-to-cu) — `vi`, 915 tokens, 2 env hits — keywords: `bền vững`×1, `nước`×1
11. [https://vucar.vn/phien-dau-gia/tin-xe](https://vucar.vn/phien-dau-gia/tin-xe) — `vi`, 779 tokens, 0 env hits
12. [https://vucar.vn/ban-xe](https://vucar.vn/ban-xe) — `vi`, 1,033 tokens, 0 env hits
13. [https://vucar.vn/blog](https://vucar.vn/blog) — `vi`, 1,701 tokens, 4 env hits — keywords: `nước`×4
14. [https://vucar.vn/cau-hoi-thuong-gap](https://vucar.vn/cau-hoi-thuong-gap) — `vi`, 822 tokens, 5 env hits — keywords: `bảo vệ`×3, `nước`×2
15. [https://vucar.vn/how-it-works](https://vucar.vn/how-it-works) — `vi`, 521 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `nước` × 7
- `bảo vệ` × 3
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
