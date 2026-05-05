# Word Count Report: https://metaversejobjapan.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 11,436
- **env_word_count:** 24
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `vi` → [https://globe-ph-points.it.com/](https://globe-ph-points.it.com/)

## Sources cited (pages crawled)

1. [https://globe-ph-points.it.com/](https://globe-ph-points.it.com/) — `vi`, 1,999 tokens, 6 env hits — keywords: `bảo vệ`×3, `môi trường`×2, `nước`×1
2. [https://globe-ph-points.it.com/khuyen-mai-nap-lan-dau-xn88](https://globe-ph-points.it.com/khuyen-mai-nap-lan-dau-xn88) — `vi`, 943 tokens, 0 env hits
3. [https://globe-ph-points.it.com/khuyen-mai-xn88](https://globe-ph-points.it.com/khuyen-mai-xn88) — `vi`, 1,055 tokens, 1 env hits — keywords: `môi trường`×1
4. [https://globe-ph-points.it.com/chinh-sach-bao-mat](https://globe-ph-points.it.com/chinh-sach-bao-mat) — `vi`, 751 tokens, 4 env hits — keywords: `bảo vệ`×2, `môi trường`×1, `bền vững`×1
5. [https://globe-ph-points.it.com/ty-le-keo-bong-da-la-gi](https://globe-ph-points.it.com/ty-le-keo-bong-da-la-gi) — `vi`, 869 tokens, 1 env hits — keywords: `không khí`×1
6. [https://globe-ph-points.it.com/da-ga-don](https://globe-ph-points.it.com/da-ga-don) — `vi`, 908 tokens, 0 env hits
7. [https://globe-ph-points.it.com/ca-cuoc-dua-cho](https://globe-ph-points.it.com/ca-cuoc-dua-cho) — `vi`, 800 tokens, 0 env hits
8. [https://globe-ph-points.it.com/da-ga](https://globe-ph-points.it.com/da-ga) — `vi`, 215 tokens, 0 env hits
9. [https://globe-ph-points.it.com/casino](https://globe-ph-points.it.com/casino) — `vi`, 197 tokens, 0 env hits
10. [https://globe-ph-points.it.com/luat-ca-cuoc-dua-ngua](https://globe-ph-points.it.com/luat-ca-cuoc-dua-ngua) — `vi`, 896 tokens, 1 env hits — keywords: `không khí`×1
11. [https://globe-ph-points.it.com/the-thao](https://globe-ph-points.it.com/the-thao) — `vi`, 205 tokens, 0 env hits
12. [https://globe-ph-points.it.com/bang-xep-hang-bong-da](https://globe-ph-points.it.com/bang-xep-hang-bong-da) — `vi`, 811 tokens, 0 env hits
13. [https://globe-ph-points.it.com/no-hu](https://globe-ph-points.it.com/no-hu) — `vi`, 189 tokens, 0 env hits
14. [https://globe-ph-points.it.com/the-thao-xn88](https://globe-ph-points.it.com/the-thao-xn88) — `vi`, 853 tokens, 1 env hits — keywords: `không khí`×1
15. [https://globe-ph-points.it.com/choi-co-trach-nhiem](https://globe-ph-points.it.com/choi-co-trach-nhiem) — `vi`, 745 tokens, 10 env hits — keywords: `bảo vệ`×4, `môi trường`×2, `năng lượng`×1, `bền vững`×1, `bảo tồn`×1, `giữ gìn`×1

## Env-word breakdown (matched, in original language)

- `bảo vệ` × 9
- `môi trường` × 6
- `không khí` × 3
- `bền vững` × 2
- `nước` × 1
- `năng lượng` × 1
- `bảo tồn` × 1
- `giữ gìn` × 1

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
