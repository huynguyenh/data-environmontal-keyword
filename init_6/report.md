# Word Count Report: https://www.init-6.fund

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,160
- **env_word_count:** 9
- **env_orientation_raw:** 0.28%

## Multi-language alternates declared by site

- `en` → [https://init-6.fund/](https://init-6.fund/)

## Sources cited (pages crawled)

1. [https://init-6.fund/](https://init-6.fund/) — `en`, 146 tokens, 0 env hits
2. [https://init-6.fund/about](https://init-6.fund/about) — `en`, 152 tokens, 0 env hits
3. [https://init-6.fund/team](https://init-6.fund/team) — `en`, 33 tokens, 0 env hits
4. [https://init-6.fund/connect](https://init-6.fund/connect) — `en`, 17 tokens, 0 env hits
5. [https://init-6.fund/portfolio](https://init-6.fund/portfolio) — `en`, 631 tokens, 6 env hits — keywords: `natural`×2, `waste`×2, `waste4change`×1, `sustainable`×1
6. [https://init-6.fund/news](https://init-6.fund/news) — `en`, 336 tokens, 1 env hits — keywords: `water`×1
7. [https://init-6.fund/cdn-cgi/l/email-protection](https://init-6.fund/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
8. [https://init-6.fund/portfolio/8](https://init-6.fund/portfolio/8) — `en`, 99 tokens, 0 env hits
9. [https://init-6.fund/portfolio/7](https://init-6.fund/portfolio/7) — `en`, 130 tokens, 0 env hits
10. [https://init-6.fund/portfolio/5](https://init-6.fund/portfolio/5) — `en`, 114 tokens, 2 env hits — keywords: `natural`×1, `preservatives`×1
11. [https://init-6.fund/team/zaky](https://init-6.fund/team/zaky) — `en`, 110 tokens, 0 env hits
12. [https://init-6.fund/team/xinuc](https://init-6.fund/team/xinuc) — `en`, 110 tokens, 0 env hits
13. [https://init-6.fund/portfolio/6](https://init-6.fund/portfolio/6) — `en`, 124 tokens, 0 env hits
14. [https://init-6.fund/news/27](https://init-6.fund/news/27) — `en`, 594 tokens, 0 env hits
15. [https://init-6.fund/news/28](https://init-6.fund/news/28) — `en`, 564 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 3
- `waste` × 2
- `waste4change` × 1
- `sustainable` × 1
- `water` × 1
- `preservatives` × 1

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
