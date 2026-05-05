# Word Count Report: https://www.marathon.edu.vn

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 22,580
- **env_word_count:** 7
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `vi` → [https://marathon.edu.vn/](https://marathon.edu.vn/)

## Sources cited (pages crawled)

1. [https://marathon.edu.vn/](https://marathon.edu.vn/) — `vi`, 98 tokens, 0 env hits
2. [https://marathon.edu.vn/about](https://marathon.edu.vn/about) — `vi`, 960 tokens, 6 env hits — keywords: `nước`×6
3. [https://marathon.edu.vn/hoc-online-toan-hoc-7](https://marathon.edu.vn/hoc-online-toan-hoc-7) — `?`, 0 tokens, 0 env hits
4. [https://marathon.edu.vn/cdn-cgi/l/email-protection](https://marathon.edu.vn/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
5. [https://marathon.edu.vn/videos](https://marathon.edu.vn/videos) — `vi`, 384 tokens, 0 env hits
6. [https://marathon.edu.vn/hoi-dap](https://marathon.edu.vn/hoi-dap) — `vi`, 24 tokens, 0 env hits
7. [https://marathon.edu.vn/hoc-online-lop-8](https://marathon.edu.vn/hoc-online-lop-8) — `vi`, 88 tokens, 0 env hits
8. [https://marathon.edu.vn/event-hoc-sinh-tieu-bieu](https://marathon.edu.vn/event-hoc-sinh-tieu-bieu) — `vi`, 547 tokens, 0 env hits
9. [https://marathon.edu.vn/ngan-hang-de-thi](https://marathon.edu.vn/ngan-hang-de-thi) — `vi`, 16 tokens, 0 env hits
10. [https://marathon.edu.vn/tat-ca-khoa-hoc](https://marathon.edu.vn/tat-ca-khoa-hoc) — `vi`, 86 tokens, 0 env hits
11. [https://marathon.edu.vn/hoc-online-toan-hoc-9](https://marathon.edu.vn/hoc-online-toan-hoc-9) — `?`, 0 tokens, 0 env hits
12. [https://marathon.edu.vn/hoc-online-lop-7](https://marathon.edu.vn/hoc-online-lop-7) — `vi`, 88 tokens, 0 env hits
13. [https://marathon.edu.vn/hoc-online-lop-6](https://marathon.edu.vn/hoc-online-lop-6) — `vi`, 88 tokens, 0 env hits
14. [https://marathon.edu.vn/regulations](https://marathon.edu.vn/regulations) — `vi`, 1,532 tokens, 1 env hits — keywords: `nước`×1
15. [https://marathon.edu.vn/gia-su-online](https://marathon.edu.vn/gia-su-online) — `vi`, 18,669 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `nước` × 7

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
