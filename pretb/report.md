# Word Count Report: https://www.pretb.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,591
- **env_word_count:** 3
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://pretb.com/](https://pretb.com/)

## Sources cited (pages crawled)

1. [https://pretb.com/](https://pretb.com/) — `en`, 295 tokens, 1 env hits — keywords: `environment`×1
2. [https://pretb.com/investments](https://pretb.com/investments) — `en`, 156 tokens, 1 env hits — keywords: `environments`×1
3. [https://pretb.com/weeklychinese](https://pretb.com/weeklychinese) — `mixed`, 11 tokens, 0 env hits
4. [https://pretb.com/partners](https://pretb.com/partners) — `en`, 342 tokens, 0 env hits
5. [https://pretb.com/strategic-planning-session](https://pretb.com/strategic-planning-session) — `en`, 104 tokens, 0 env hits
6. [https://pretb.com/speeches](https://pretb.com/speeches) — `en`, 199 tokens, 0 env hits
7. [https://pretb.com/introductory-consultation](https://pretb.com/introductory-consultation) — `en`, 90 tokens, 0 env hits
8. [https://pretb.com/paper-trader](https://pretb.com/paper-trader) — `en`, 37 tokens, 0 env hits
9. [https://pretb.com/development-positioning-investments](https://pretb.com/development-positioning-investments) — `en`, 91 tokens, 1 env hits — keywords: `environment`×1
10. [https://pretb.com/research](https://pretb.com/research) — `en`, 151 tokens, 0 env hits
11. [https://pretb.com/bloemendal-consults-bv](https://pretb.com/bloemendal-consults-bv) — `en`, 78 tokens, 0 env hits
12. [https://pretb.com/weeklyreport](https://pretb.com/weeklyreport) — `en`, 37 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `environments` × 1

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
