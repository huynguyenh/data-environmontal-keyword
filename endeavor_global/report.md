# Word Count Report: https://www.endeavor.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,448
- **env_word_count:** 32
- **env_orientation_raw:** 0.28%

## Multi-language alternates declared by site

- `en` → [https://endeavor.org/](https://endeavor.org/)

## Sources cited (pages crawled)

1. [https://endeavor.org/](https://endeavor.org/) — `en`, 851 tokens, 2 env hits — keywords: `climate`×1, `sustainable`×1
2. [https://endeavor.org/stories/2025-impact-report](https://endeavor.org/stories/2025-impact-report) — `en`, 936 tokens, 0 env hits
3. [https://endeavor.org/about-us/global-team](https://endeavor.org/about-us/global-team) — `en`, 763 tokens, 0 env hits
4. [https://endeavor.org/about-us/local-offices](https://endeavor.org/about-us/local-offices) — `en`, 1,173 tokens, 0 env hits
5. [https://endeavor.org/about-us/global-board](https://endeavor.org/about-us/global-board) — `en`, 208 tokens, 0 env hits
6. [https://endeavor.org/about-us](https://endeavor.org/about-us) — `en`, 534 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://endeavor.org/stories/2023highimpactparty](https://endeavor.org/stories/2023highimpactparty) — `en`, 626 tokens, 0 env hits
8. [https://endeavor.org/stories/highimpactparty](https://endeavor.org/stories/highimpactparty) — `en`, 627 tokens, 0 env hits
9. [https://endeavor.org/stories/mission-critical-why-the-american-economy-needs-veteran-entrepreneurs](https://endeavor.org/stories/mission-critical-why-the-american-economy-needs-veteran-entrepreneurs) — `en`, 362 tokens, 0 env hits
10. [https://endeavor.org/stories/2019-endeavor-impact-report](https://endeavor.org/stories/2019-endeavor-impact-report) — `en`, 774 tokens, 10 env hits — keywords: `carbon`×4, `emissions`×4, `sustainable`×2
11. [https://endeavor.org/stories/endeavor-catalyst-raises-over-290-million-backed-by-over-100-high-impact-entrepreneurs](https://endeavor.org/stories/endeavor-catalyst-raises-over-290-million-backed-by-over-100-high-impact-entrepreneurs) — `en`, 1,246 tokens, 2 env hits — keywords: `sustainability`×1, `environment`×1
12. [https://endeavor.org/stories/high-impact-founders-gather-virtually-third-endeavor-outliers-program](https://endeavor.org/stories/high-impact-founders-gather-virtually-third-endeavor-outliers-program) — `en`, 819 tokens, 0 env hits
13. [https://endeavor.org/stories/endeavor-launches-new-office-puerto-rico-support-economic-growth-fueled-high-impact-entrepreneurship](https://endeavor.org/stories/endeavor-launches-new-office-puerto-rico-support-economic-growth-fueled-high-impact-entrepreneurship) — `en`, 1,113 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://endeavor.org/stories/2021-endeavor-impact-report](https://endeavor.org/stories/2021-endeavor-impact-report) — `en`, 606 tokens, 8 env hits — keywords: `carbon`×4, `emissions`×4
15. [https://endeavor.org/stories/2020-virtual-endeavor-gala-convenes-worldwide-network-celebrate-power-high-impact-entrepreneurship-amidst-challenging-year](https://endeavor.org/stories/2020-virtual-endeavor-gala-convenes-worldwide-network-celebrate-power-high-impact-entrepreneurship-amidst-challenging-year) — `en`, 810 tokens, 8 env hits — keywords: `carbon`×4, `emissions`×4

## Env-word breakdown (matched, in original language)

- `carbon` × 12
- `emissions` × 12
- `sustainable` × 5
- `climate` × 1
- `sustainability` × 1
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
