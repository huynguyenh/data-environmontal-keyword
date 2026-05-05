# Word Count Report: https://www.citigroup.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,167
- **env_word_count:** 3
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://citigroup.com/global](https://citigroup.com/global)

## Sources cited (pages crawled)

1. [https://citigroup.com/global](https://citigroup.com/global) — `en`, 254 tokens, 1 env hits — keywords: `water`×1
2. [https://citigroup.com/global/about-us](https://citigroup.com/global/about-us) — `en`, 476 tokens, 0 env hits
3. [https://citigroup.com/global/about-us/strategy](https://citigroup.com/global/about-us/strategy) — `en`, 346 tokens, 0 env hits
4. [https://citigroup.com/global/about-us/leadership](https://citigroup.com/global/about-us/leadership) — `en`, 344 tokens, 0 env hits
5. [https://citigroup.com/global/about-us/global-presence](https://citigroup.com/global/about-us/global-presence) — `en`, 115 tokens, 0 env hits
6. [https://citigroup.com/global/about-us/heritage](https://citigroup.com/global/about-us/heritage) — `en`, 67 tokens, 0 env hits
7. [https://citigroup.com/global/about-us/strategy/delivering-our-full-potential](https://citigroup.com/global/about-us/strategy/delivering-our-full-potential) — `en`, 245 tokens, 0 env hits
8. [https://citigroup.com/global/investors/events-and-presentations/services-investor-day](https://citigroup.com/global/investors/events-and-presentations/services-investor-day) — `en`, 685 tokens, 0 env hits
9. [https://citigroup.com/global/businesses/services](https://citigroup.com/global/businesses/services) — `en`, 449 tokens, 1 env hits — keywords: `energy`×1
10. [https://citigroup.com/global/news](https://citigroup.com/global/news) — `en`, 80 tokens, 0 env hits
11. [https://citigroup.com/global/businesses](https://citigroup.com/global/businesses) — `en`, 455 tokens, 0 env hits
12. [https://citigroup.com/global/investors/corporate-governance](https://citigroup.com/global/investors/corporate-governance) — `en`, 137 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://citigroup.com/rcs/citigpa/storage/public/Earnings/Q12026/2026fsqtr1rslt.xlsx](https://citigroup.com/rcs/citigpa/storage/public/Earnings/Q12026/2026fsqtr1rslt.xlsx) — `?`, 0 tokens, 0 env hits
14. [https://citigroup.com/global/businesses/wealth](https://citigroup.com/global/businesses/wealth) — `en`, 261 tokens, 0 env hits
15. [https://citigroup.com/global/businesses/banking-and-international](https://citigroup.com/global/businesses/banking-and-international) — `en`, 253 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 1
- `energy` × 1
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
