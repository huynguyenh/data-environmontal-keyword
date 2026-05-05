# Word Count Report: https://www.eme.asia

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 22,335
- **env_word_count:** 25
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://eme.asia/](https://eme.asia/)

## Sources cited (pages crawled)

1. [https://eme.asia/](https://eme.asia/) — `en`, 169 tokens, 0 env hits
2. [https://eme.asia/about.html](https://eme.asia/about.html) — `en`, 180 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://eme.asia/partners.html](https://eme.asia/partners.html) — `en`, 295 tokens, 1 env hits — keywords: `energy`×1
4. [https://eme.asia/portfolio.html](https://eme.asia/portfolio.html) — `en`, 139 tokens, 0 env hits
5. [https://eme.asia/philosophy.html](https://eme.asia/philosophy.html) — `en`, 432 tokens, 3 env hits — keywords: `sustainable`×3
6. [https://eme.asia/investors.html](https://eme.asia/investors.html) — `en`, 274 tokens, 2 env hits — keywords: `sustainable`×2
7. [https://eme.asia/mentoring.html](https://eme.asia/mentoring.html) — `en`, 176 tokens, 0 env hits
8. [https://eme.asia/investor-login.html](https://eme.asia/investor-login.html) — `tl`, 4 tokens, 0 env hits
9. [https://eme.asia/sitemap.html](https://eme.asia/sitemap.html) — `en`, 34 tokens, 0 env hits
10. [https://eme.asia/cdn-cgi/l/email-protection](https://eme.asia/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
11. [https://eme.asia/claire-lim.html](https://eme.asia/claire-lim.html) — `en`, 314 tokens, 0 env hits
12. [https://eme.asia/insights.html](https://eme.asia/insights.html) — `en`, 19,805 tokens, 17 env hits — keywords: `natural`×7, `sustainable`×5, `solar`×3, `sustainability`×1, `energy`×1
13. [https://eme.asia/nang-oh-ngwe.html](https://eme.asia/nang-oh-ngwe.html) — `en`, 138 tokens, 0 env hits
14. [https://eme.asia/index.html](https://eme.asia/index.html) — `en`, 169 tokens, 0 env hits
15. [https://eme.asia/nikkie.html](https://eme.asia/nikkie.html) — `en`, 206 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 12
- `natural` × 7
- `solar` × 3
- `energy` × 2
- `sustainability` × 1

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
