# Word Count Report: https://www.i-glocal.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja, en, vi (primary: `ja`)
- **translated:** 0
- **total_word_count:** 10,318
- **env_word_count:** 17
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `ja` → [https://www.i-glocal.com/](https://www.i-glocal.com/)
- `en` → [https://www.i-glocal.com/en/](https://www.i-glocal.com/en/)
- `vi` → [https://www.i-glocal.com/vi/](https://www.i-glocal.com/vi/)

## Sources cited (pages crawled)

1. [https://i-glocal.com/](https://i-glocal.com/) — `ja`, 98 tokens, 0 env hits
2. [https://i-glocal.com/aboutus/member](https://i-glocal.com/aboutus/member) — `ja`, 475 tokens, 0 env hits
3. [https://i-glocal.com/aboutus](https://i-glocal.com/aboutus) — `ja`, 60 tokens, 0 env hits
4. [https://i-glocal.com/aboutus/related-company](https://i-glocal.com/aboutus/related-company) — `ja`, 53 tokens, 0 env hits
5. [https://i-glocal.com/aboutus/office](https://i-glocal.com/aboutus/office) — `ja`, 88 tokens, 0 env hits
6. [https://i-glocal.com/aboutus/mvv](https://i-glocal.com/aboutus/mvv) — `ja`, 70 tokens, 0 env hits
7. [https://i-glocal.com/aboutus/message](https://i-glocal.com/aboutus/message) — `ja`, 54 tokens, 0 env hits
8. [https://i-glocal.com/aboutus/company-profile](https://i-glocal.com/aboutus/company-profile) — `ja`, 129 tokens, 0 env hits
9. [https://i-glocal.com/en/aboutus/member](https://i-glocal.com/en/aboutus/member) — `en`, 4,251 tokens, 3 env hits — keywords: `environment`×3
10. [https://i-glocal.com/vi/aboutus/member](https://i-glocal.com/vi/aboutus/member) — `vi`, 4,082 tokens, 14 env hits — keywords: `nước`×8, `bảo vệ`×4, `môi trường`×2
11. [https://i-glocal.com/en/aboutus](https://i-glocal.com/en/aboutus) — `en`, 195 tokens, 0 env hits
12. [https://i-glocal.com/vi/aboutus](https://i-glocal.com/vi/aboutus) — `vi`, 177 tokens, 0 env hits
13. [https://i-glocal.com/en/aboutus/related-company](https://i-glocal.com/en/aboutus/related-company) — `en`, 200 tokens, 0 env hits
14. [https://i-glocal.com/vi/aboutus/related-company](https://i-glocal.com/vi/aboutus/related-company) — `vi`, 174 tokens, 0 env hits
15. [https://i-glocal.com/en/aboutus/office](https://i-glocal.com/en/aboutus/office) — `en`, 212 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `nước` × 8
- `bảo vệ` × 4
- `environment` × 3
- `môi trường` × 2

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
