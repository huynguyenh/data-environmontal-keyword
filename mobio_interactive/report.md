# Word Count Report: https://www.mobiointeractive.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,789
- **env_word_count:** 4
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://mobiointeractive.com/](https://mobiointeractive.com/)

## Sources cited (pages crawled)

1. [https://mobiointeractive.com/](https://mobiointeractive.com/) — `en`, 348 tokens, 0 env hits
2. [https://mobiointeractive.com/impact](https://mobiointeractive.com/impact) — `en`, 315 tokens, 0 env hits
3. [https://mobiointeractive.com/overview](https://mobiointeractive.com/overview) — `en`, 422 tokens, 0 env hits
4. [https://mobiointeractive.com/full-team](https://mobiointeractive.com/full-team) — `en`, 319 tokens, 0 env hits
5. [https://mobiointeractive.com/population-health-management](https://mobiointeractive.com/population-health-management) — `en`, 568 tokens, 0 env hits
6. [https://mobiointeractive.com/payors](https://mobiointeractive.com/payors) — `en`, 487 tokens, 0 env hits
7. [https://mobiointeractive.com/amdtx](https://mobiointeractive.com/amdtx) — `en`, 351 tokens, 0 env hits
8. [https://mobiointeractive.com/age-suitability](https://mobiointeractive.com/age-suitability) — `en`, 445 tokens, 1 env hits — keywords: `environments`×1
9. [https://mobiointeractive.com/precision-psychiatry](https://mobiointeractive.com/precision-psychiatry) — `en`, 698 tokens, 2 env hits — keywords: `ecological`×2
10. [https://mobiointeractive.com/science](https://mobiointeractive.com/science) — `en`, 428 tokens, 0 env hits
11. [https://mobiointeractive.com/publications](https://mobiointeractive.com/publications) — `en`, 948 tokens, 1 env hits — keywords: `environments`×1
12. [https://mobiointeractive.com/backing](https://mobiointeractive.com/backing) — `en`, 230 tokens, 0 env hits
13. [https://mobiointeractive.com/health-systems](https://mobiointeractive.com/health-systems) — `en`, 536 tokens, 0 env hits
14. [https://mobiointeractive.com/news](https://mobiointeractive.com/news) — `en`, 279 tokens, 0 env hits
15. [https://mobiointeractive.com/pharma](https://mobiointeractive.com/pharma) — `en`, 415 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 2
- `ecological` × 2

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
