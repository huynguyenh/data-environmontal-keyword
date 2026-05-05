# Word Count Report: https://www.angelonenetwork.ca

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,116
- **env_word_count:** 16
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://angelonenetwork.ca/](https://angelonenetwork.ca/)

## Sources cited (pages crawled)

1. [https://angelonenetwork.ca/](https://angelonenetwork.ca/) — `en`, 348 tokens, 0 env hits
2. [https://angelonenetwork.ca/about](https://angelonenetwork.ca/about) — `en`, 431 tokens, 0 env hits
3. [https://angelonenetwork.ca/investors](https://angelonenetwork.ca/investors) — `en`, 2,302 tokens, 0 env hits
4. [https://angelonenetwork.ca/entrepreneurs](https://angelonenetwork.ca/entrepreneurs) — `en`, 789 tokens, 0 env hits
5. [https://angelonenetwork.ca/blog](https://angelonenetwork.ca/blog) — `en`, 607 tokens, 5 env hits — keywords: `climate`×3, `sustainable`×2
6. [https://angelonenetwork.ca/partners](https://angelonenetwork.ca/partners) — `en`, 625 tokens, 1 env hits — keywords: `environment`×1
7. [https://angelonenetwork.ca/home](https://angelonenetwork.ca/home) — `en`, 348 tokens, 0 env hits
8. [https://angelonenetwork.ca/apply-for-membership](https://angelonenetwork.ca/apply-for-membership) — `en`, 54 tokens, 0 env hits
9. [https://angelonenetwork.ca/attend-an-event](https://angelonenetwork.ca/attend-an-event) — `en`, 119 tokens, 0 env hits
10. [https://angelonenetwork.ca/blog?offset=1769443050890](https://angelonenetwork.ca/blog?offset=1769443050890) — `en`, 638 tokens, 0 env hits
11. [https://angelonenetwork.ca/blog?offset=1767287400408&reversePaginate=true](https://angelonenetwork.ca/blog?offset=1767287400408&reversePaginate=true) — `en`, 607 tokens, 5 env hits — keywords: `climate`×3, `sustainable`×2
12. [https://angelonenetwork.ca/blog?offset=1529746436344](https://angelonenetwork.ca/blog?offset=1529746436344) — `en`, 495 tokens, 0 env hits
13. [https://angelonenetwork.ca/blog?offset=1524667211402&reversePaginate=true](https://angelonenetwork.ca/blog?offset=1524667211402&reversePaginate=true) — `en`, 607 tokens, 5 env hits — keywords: `climate`×3, `sustainable`×2
14. [https://angelonenetwork.ca/blog?offset=1497626376331](https://angelonenetwork.ca/blog?offset=1497626376331) — `en`, 131 tokens, 0 env hits
15. [https://angelonenetwork.ca/blog?offset=1777318316166&reversePaginate=true](https://angelonenetwork.ca/blog?offset=1777318316166&reversePaginate=true) — `en`, 15 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 9
- `sustainable` × 6
- `environment` × 1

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
