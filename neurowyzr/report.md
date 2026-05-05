# Word Count Report: https://www.neurowyzr.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,922
- **env_word_count:** 9
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://neurowyzr.com/](https://neurowyzr.com/)

## Sources cited (pages crawled)

1. [https://neurowyzr.com/](https://neurowyzr.com/) — `en`, 629 tokens, 0 env hits
2. [https://neurowyzr.com/about](https://neurowyzr.com/about) — `en`, 2,420 tokens, 0 env hits
3. [https://neurowyzr.com/where-to-find-us](https://neurowyzr.com/where-to-find-us) — `en`, 553 tokens, 0 env hits
4. [https://neurowyzr.com/authorized-representative-information](https://neurowyzr.com/authorized-representative-information) — `en`, 161 tokens, 0 env hits
5. [https://neurowyzr.com/news](https://neurowyzr.com/news) — `en`, 784 tokens, 1 env hits — keywords: `natural`×1
6. [https://neurowyzr.com/digital-brain-function-screen](https://neurowyzr.com/digital-brain-function-screen) — `en`, 1,047 tokens, 1 env hits — keywords: `environment`×1
7. [https://neurowyzr.com/Mark.Swanson@Qrxpartners.Com](https://neurowyzr.com/Mark.Swanson@Qrxpartners.Com) — `?`, 0 tokens, 0 env hits
8. [https://neurowyzr.com/why-screen-for-mild-cognitive-impairment-mci](https://neurowyzr.com/why-screen-for-mild-cognitive-impairment-mci) — `en`, 423 tokens, 1 env hits — keywords: `natural`×1
9. [https://neurowyzr.com/what-is-mild-cognitive-impairment-mci](https://neurowyzr.com/what-is-mild-cognitive-impairment-mci) — `en`, 795 tokens, 2 env hits — keywords: `preserve`×1, `natural`×1
10. [https://neurowyzr.com/neuroscience-for-leadership-and-professional-development-essentials-and-significance](https://neurowyzr.com/neuroscience-for-leadership-and-professional-development-essentials-and-significance) — `en`, 976 tokens, 0 env hits
11. [https://neurowyzr.com/a-comprehensive-guide-to-cognitive-testing](https://neurowyzr.com/a-comprehensive-guide-to-cognitive-testing) — `en`, 998 tokens, 1 env hits — keywords: `preservation`×1
12. [https://neurowyzr.com/cognitive-function-screening-early-screening-for-brain-health](https://neurowyzr.com/cognitive-function-screening-early-screening-for-brain-health) — `en`, 960 tokens, 0 env hits
13. [https://neurowyzr.com/mild-cognitive-impairment-vs-dementia-what-is-the-difference](https://neurowyzr.com/mild-cognitive-impairment-vs-dementia-what-is-the-difference) — `en`, 1,246 tokens, 1 env hits — keywords: `natural`×1
14. [https://neurowyzr.com/overcoming-brain-capital-issues-with-neurowyzrs-attayn-for-corporate-organisations](https://neurowyzr.com/overcoming-brain-capital-issues-with-neurowyzrs-attayn-for-corporate-organisations) — `en`, 877 tokens, 2 env hits — keywords: `wasted`×1, `environment`×1
15. [https://neurowyzr.com/cognitive-screening-and-dementia-all-that-you-need-to-know](https://neurowyzr.com/cognitive-screening-and-dementia-all-that-you-need-to-know) — `en`, 1,053 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 4
- `environment` × 2
- `preserve` × 1
- `preservation` × 1
- `wasted` × 1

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
