# Word Count Report: https://www.kiva.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,096
- **env_word_count:** 35
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://kiva.org/](https://kiva.org/)

## Sources cited (pages crawled)

1. [https://kiva.org/](https://kiva.org/) — `en`, 391 tokens, 2 env hits — keywords: `climate`×2
2. [https://kiva.org/about/press-center](https://kiva.org/about/press-center) — `en`, 872 tokens, 2 env hits — keywords: `climate`×1, `environments`×1
3. [https://kiva.org/about/how](https://kiva.org/about/how) — `en`, 1,266 tokens, 3 env hits — keywords: `solar`×2, `climate`×1
4. [https://kiva.org/about/leadership](https://kiva.org/about/leadership) — `en`, 307 tokens, 0 env hits
5. [https://kiva.org/about/due-diligence](https://kiva.org/about/due-diligence) — `en`, 950 tokens, 3 env hits — keywords: `natural`×2, `climate`×1
6. [https://kiva.org/about/where-kiva-works](https://kiva.org/about/where-kiva-works) — `en`, 3,864 tokens, 9 env hits — keywords: `energy`×3, `eco-friendly`×2, `solar`×2, `environment`×1, `water`×1
7. [https://kiva.org/about](https://kiva.org/about) — `en`, 398 tokens, 1 env hits — keywords: `climate`×1
8. [https://kiva.org/about/finances](https://kiva.org/about/finances) — `en`, 953 tokens, 3 env hits — keywords: `sustainability`×3
9. [https://kiva.org/impact](https://kiva.org/impact) — `en`, 548 tokens, 3 env hits — keywords: `water`×2, `climate`×1
10. [https://kiva.org/about/partner-with-us](https://kiva.org/about/partner-with-us) — `en`, 857 tokens, 2 env hits — keywords: `sustainable`×2
11. [https://kiva.org/ui-login?doneUrl=%2Fabout%2Fpress-center](https://kiva.org/ui-login?doneUrl=%2Fabout%2Fpress-center) — `mixed`, 3 tokens, 0 env hits
12. [https://kiva.org/ui-login?doneUrl=%2Fabout%2Fhow](https://kiva.org/ui-login?doneUrl=%2Fabout%2Fhow) — `mixed`, 3 tokens, 0 env hits
13. [https://kiva.org/ui-login?doneUrl=%2Fabout%2Fleadership](https://kiva.org/ui-login?doneUrl=%2Fabout%2Fleadership) — `mixed`, 3 tokens, 0 env hits
14. [https://kiva.org/ui-login?doneUrl=%2Fabout%2Fdue-diligence](https://kiva.org/ui-login?doneUrl=%2Fabout%2Fdue-diligence) — `mixed`, 3 tokens, 0 env hits
15. [https://kiva.org/about/where-kiva-works/partners/201](https://kiva.org/about/where-kiva-works/partners/201) — `en`, 1,678 tokens, 7 env hits — keywords: `eco-friendly`×2, `sustainable`×2, `sustainability`×1, `environmentally-friendly`×1, `conservation`×1

## Env-word breakdown (matched, in original language)

- `climate` × 7
- `solar` × 4
- `eco-friendly` × 4
- `sustainability` × 4
- `sustainable` × 4
- `energy` × 3
- `water` × 3
- `natural` × 2
- `environments` × 1
- `environment` × 1
- `environmentally-friendly` × 1
- `conservation` × 1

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
