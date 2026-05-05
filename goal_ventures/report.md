# Word Count Report: https://www.goalventurepartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,267
- **env_word_count:** 5
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://goalventurepartners.com/](https://goalventurepartners.com/)

## Sources cited (pages crawled)

1. [https://goalventurepartners.com/](https://goalventurepartners.com/) — `en`, 82 tokens, 0 env hits
2. [https://goalventurepartners.com/anzu-secures-patent-for-ad-viewability-in-3d-environments](https://goalventurepartners.com/anzu-secures-patent-for-ad-viewability-in-3d-environments) — `en`, 107 tokens, 2 env hits — keywords: `environments`×2
3. [https://goalventurepartners.com/people](https://goalventurepartners.com/people) — `en`, 232 tokens, 0 env hits
4. [https://goalventurepartners.com/companies](https://goalventurepartners.com/companies) — `en`, 32 tokens, 0 env hits
5. [https://goalventurepartners.com/focus](https://goalventurepartners.com/focus) — `en`, 112 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://goalventurepartners.com/news](https://goalventurepartners.com/news) — `en`, 492 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
7. [https://goalventurepartners.com/congratulations-to-our-portfolio-company](https://goalventurepartners.com/congratulations-to-our-portfolio-company) — `en`, 155 tokens, 0 env hits
8. [https://goalventurepartners.com/goal-ventures-portfolio-company-stray-bombay-announces-anacrusis](https://goalventurepartners.com/goal-ventures-portfolio-company-stray-bombay-announces-anacrusis) — `en`, 128 tokens, 0 env hits
9. [https://goalventurepartners.com/investing-in-the-games-ecosystem](https://goalventurepartners.com/investing-in-the-games-ecosystem) — `en`, 152 tokens, 0 env hits
10. [https://goalventurepartners.com/london-venture-partners-1up-ventures](https://goalventurepartners.com/london-venture-partners-1up-ventures) — `en`, 147 tokens, 0 env hits
11. [https://goalventurepartners.com/test-post](https://goalventurepartners.com/test-post) — `en`, 157 tokens, 0 env hits
12. [https://goalventurepartners.com/audigent-raises-19-1-million-series-b](https://goalventurepartners.com/audigent-raises-19-1-million-series-b) — `en`, 129 tokens, 0 env hits
13. [https://goalventurepartners.com/lucid-sight-raises-2-8-million](https://goalventurepartners.com/lucid-sight-raises-2-8-million) — `en`, 124 tokens, 0 env hits
14. [https://goalventurepartners.com/anzu-announces-milestone-partnership-with-roblox](https://goalventurepartners.com/anzu-announces-milestone-partnership-with-roblox) — `en`, 113 tokens, 0 env hits
15. [https://goalventurepartners.com/4d-factory-acquires-neon-media](https://goalventurepartners.com/4d-factory-acquires-neon-media) — `en`, 105 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 3
- `sustainable` × 1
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
