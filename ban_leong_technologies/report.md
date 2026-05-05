# Word Count Report: https://www.banleong.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,909
- **env_word_count:** 7
- **env_orientation_raw:** 0.37%

## Multi-language alternates declared by site

- `en` → [https://banleong.com/](https://banleong.com/)

## Sources cited (pages crawled)

1. [https://banleong.com/](https://banleong.com/) — `en`, 436 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://banleong.com/sustainability](https://banleong.com/sustainability) — `en`, 95 tokens, 5 env hits — keywords: `sustainability`×5
3. [https://banleong.com/about-us](https://banleong.com/about-us) — `en`, 339 tokens, 0 env hits
4. [https://banleong.com/vision-mission-and-core-values](https://banleong.com/vision-mission-and-core-values) — `en`, 160 tokens, 1 env hits — keywords: `environmentally`×1
5. [https://banleong.com/news-room](https://banleong.com/news-room) — `en`, 291 tokens, 0 env hits
6. [https://banleong.com/our-brands](https://banleong.com/our-brands) — `en`, 9 tokens, 0 env hits
7. [https://banleong.com/key-management](https://banleong.com/key-management) — `en`, 305 tokens, 0 env hits
8. [https://banleong.com/2022/07/26/responses-to-sgx-queries-on-the-companys-annual-report-for-the-financial-year-ended-31-march-2022](https://banleong.com/2022/07/26/responses-to-sgx-queries-on-the-companys-annual-report-for-the-financial-year-ended-31-march-2022) — `en`, 52 tokens, 0 env hits
9. [https://banleong.com/2020/08/19/ban-leong-technologies-agm-2020-proxy-form](https://banleong.com/2020/08/19/ban-leong-technologies-agm-2020-proxy-form) — `en`, 25 tokens, 0 env hits
10. [https://banleong.com/2020/08/20/ban-leong-technologies-notice-of-agm-2020](https://banleong.com/2020/08/20/ban-leong-technologies-notice-of-agm-2020) — `en`, 29 tokens, 0 env hits
11. [https://banleong.com/2020/08/20/ban-leong-technologies-annual-report-2020](https://banleong.com/2020/08/20/ban-leong-technologies-annual-report-2020) — `en`, 28 tokens, 0 env hits
12. [https://banleong.com/2020/08/20/ban-leong-technologies-addendum-to-annual-report-2020](https://banleong.com/2020/08/20/ban-leong-technologies-addendum-to-annual-report-2020) — `en`, 29 tokens, 0 env hits
13. [https://banleong.com/2020/08/28/response-to-the-question-received-for-annual-general-meeting-2020](https://banleong.com/2020/08/28/response-to-the-question-received-for-annual-general-meeting-2020) — `en`, 42 tokens, 0 env hits
14. [https://banleong.com/2020/08/28/results-of-annual-general-meeting-2020](https://banleong.com/2020/08/28/results-of-annual-general-meeting-2020) — `en`, 25 tokens, 0 env hits
15. [https://banleong.com/2020/11/06/half-year-financial-statement-and-dividend-announcement-for-the-period-ended-30-september-2020](https://banleong.com/2020/11/06/half-year-financial-statement-and-dividend-announcement-for-the-period-ended-30-september-2020) — `en`, 44 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 6
- `environmentally` × 1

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
