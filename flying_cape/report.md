# Word Count Report: https://www.flyingcapetech.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,285
- **env_word_count:** 7
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://flyingcapetech.com/](https://flyingcapetech.com/)

## Sources cited (pages crawled)

1. [https://flyingcapetech.com/](https://flyingcapetech.com/) — `en`, 585 tokens, 0 env hits
2. [https://flyingcapetech.com/about-us](https://flyingcapetech.com/about-us) — `en`, 199 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://flyingcapetech.com/edsolution](https://flyingcapetech.com/edsolution) — `en`, 638 tokens, 2 env hits — keywords: `environment`×1, `eco-friendly`×1
4. [https://flyingcapetech.com/edtech-consultation](https://flyingcapetech.com/edtech-consultation) — `en`, 262 tokens, 1 env hits — keywords: `natural`×1
5. [https://flyingcapetech.com/our-advisory-board](https://flyingcapetech.com/our-advisory-board) — `en`, 95 tokens, 0 env hits
6. [https://flyingcapetech.com/media](https://flyingcapetech.com/media) — `en`, 99 tokens, 0 env hits
7. [https://flyingcapetech.com/events](https://flyingcapetech.com/events) — `en`, 82 tokens, 0 env hits
8. [https://flyingcapetech.com/smart-marketplace](https://flyingcapetech.com/smart-marketplace) — `en`, 411 tokens, 0 env hits
9. [https://flyingcapetech.com/ams](https://flyingcapetech.com/ams) — `en`, 310 tokens, 0 env hits
10. [https://flyingcapetech.com/our-team](https://flyingcapetech.com/our-team) — `en`, 202 tokens, 0 env hits
11. [https://flyingcapetech.com/flying-cape-academy](https://flyingcapetech.com/flying-cape-academy) — `en`, 363 tokens, 0 env hits
12. [https://flyingcapetech.com/our-partners](https://flyingcapetech.com/our-partners) — `en`, 101 tokens, 0 env hits
13. [https://flyingcapetech.com/flying-cape-receives-the-company-of-good-1-star-recognition](https://flyingcapetech.com/flying-cape-receives-the-company-of-good-1-star-recognition) — `en`, 259 tokens, 0 env hits
14. [https://flyingcapetech.com/%e4%ba%94%e5%90%8d%e6%9c%ac%e5%9c%b0%e5%a5%b3%e5%95%86%e4%ba%ba%e8%8e%b7%e9%a2%81-%e4%ba%9a%e6%b4%b2%e5%a5%b3%e6%9d%b0%e5%87%ba%e5%a5%b3%e4%bc%81%e4%b8%9a%e5%ae%b6%e5%a5%96](https://flyingcapetech.com/%e4%ba%94%e5%90%8d%e6%9c%ac%e5%9c%b0%e5%a5%b3%e5%95%86%e4%ba%ba%e8%8e%b7%e9%a2%81-%e4%ba%9a%e6%b4%b2%e5%a5%b3%e6%9d%b0%e5%87%ba%e5%a5%b3%e4%bc%81%e4%b8%9a%e5%ae%b6%e5%a5%96) — `en`, 17 tokens, 0 env hits
15. [https://flyingcapetech.com/flying-cape-technologies-receives-education-leadership-award-innovation-leadership-awards-2023](https://flyingcapetech.com/flying-cape-technologies-receives-education-leadership-award-innovation-leadership-awards-2023) — `en`, 662 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `environment` × 1
- `eco-friendly` × 1
- `natural` × 1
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
