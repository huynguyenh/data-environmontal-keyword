# Word Count Report: https://www.cerracap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,453
- **env_word_count:** 11
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://cerracap.com/](https://cerracap.com/)

## Sources cited (pages crawled)

1. [https://cerracap.com/](https://cerracap.com/) — `en`, 333 tokens, 0 env hits
2. [https://cerracap.com/industrialize](https://cerracap.com/industrialize) — `en`, 252 tokens, 1 env hits — keywords: `climate`×1
3. [https://cerracap.com/innovation](https://cerracap.com/innovation) — `en`, 421 tokens, 0 env hits
4. [https://cerracap.com/news-events](https://cerracap.com/news-events) — `en`, 107 tokens, 0 env hits
5. [https://cerracap.com/cerracap-ventures-and-impact-venture-capital-combine-to-launch-cerracap-impact-venture-capital](https://cerracap.com/cerracap-ventures-and-impact-venture-capital-combine-to-launch-cerracap-impact-venture-capital) — `en`, 240 tokens, 0 env hits
6. [https://cerracap.com/our-team](https://cerracap.com/our-team) — `en`, 50 tokens, 0 env hits
7. [https://cerracap.com/cerracap-north](https://cerracap.com/cerracap-north) — `en`, 1,179 tokens, 10 env hits — keywords: `preserving`×5, `energy`×3, `waste`×1, `environmental`×1
8. [https://cerracap.com/gemelli-biotechs-trio-smart-3-gas-breath-test-and-ibs-smart-blood-test-featured-across-multiple-research-presentations-at-ddw-2026](https://cerracap.com/gemelli-biotechs-trio-smart-3-gas-breath-test-and-ibs-smart-blood-test-featured-across-multiple-research-presentations-at-ddw-2026) — `en`, 908 tokens, 0 env hits
9. [https://cerracap.com/events](https://cerracap.com/events) — `en`, 69 tokens, 0 env hits
10. [https://cerracap.com/saurabh-suri-discusses-innovation-the-korea-conference-on-mission-matters-podcast](https://cerracap.com/saurabh-suri-discusses-innovation-the-korea-conference-on-mission-matters-podcast) — `en`, 101 tokens, 0 env hits
11. [https://cerracap.com/cerracap-invests-in-nephronomics-to-advance-ai-driven-kidney-disease-discovery](https://cerracap.com/cerracap-invests-in-nephronomics-to-advance-ai-driven-kidney-disease-discovery) — `en`, 384 tokens, 0 env hits
12. [https://cerracap.com/news-events/page/2](https://cerracap.com/news-events/page/2) — `en`, 107 tokens, 0 env hits
13. [https://cerracap.com/news-events/page/3](https://cerracap.com/news-events/page/3) — `en`, 109 tokens, 0 env hits
14. [https://cerracap.com/news-events/page/4](https://cerracap.com/news-events/page/4) — `en`, 103 tokens, 0 env hits
15. [https://cerracap.com/news-events/page/9](https://cerracap.com/news-events/page/9) — `en`, 90 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserving` × 5
- `energy` × 3
- `climate` × 1
- `waste` × 1
- `environmental` × 1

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
