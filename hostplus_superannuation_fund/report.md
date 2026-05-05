# Word Count Report: https://www.hostplus.com.au

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,300
- **env_word_count:** 7
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://hostplus.com.au/](https://hostplus.com.au/)

## Sources cited (pages crawled)

1. [https://hostplus.com.au/](https://hostplus.com.au/) — `en`, 825 tokens, 2 env hits — keywords: `sustainable`×1, `waterways`×1
2. [https://hostplus.com.au/members/learn-about-super/your-retirement](https://hostplus.com.au/members/learn-about-super/your-retirement) — `en`, 252 tokens, 0 env hits
3. [https://hostplus.com.au/members/learn-about-super](https://hostplus.com.au/members/learn-about-super) — `en`, 128 tokens, 0 env hits
4. [https://hostplus.com.au/about-us/company-overview/first-nations-peoples-and-hostplus](https://hostplus.com.au/about-us/company-overview/first-nations-peoples-and-hostplus) — `en`, 533 tokens, 0 env hits
5. [https://hostplus.com.au/members/learn-about-super/super-101/your-overall-net-benefit-considering-the-whole-super-package](https://hostplus.com.au/members/learn-about-super/super-101/your-overall-net-benefit-considering-the-whole-super-package) — `en`, 834 tokens, 0 env hits
6. [https://hostplus.com.au/employers/your-responsibilities/understanding-your-future--your-super](https://hostplus.com.au/employers/your-responsibilities/understanding-your-future--your-super) — `en`, 839 tokens, 0 env hits
7. [https://hostplus.com.au/members/learn-about-super/educational-videos](https://hostplus.com.au/members/learn-about-super/educational-videos) — `en`, 1,193 tokens, 0 env hits
8. [https://hostplus.com.au/about-us/news](https://hostplus.com.au/about-us/news) — `en`, 299 tokens, 1 env hits — keywords: `emissions`×1
9. [https://hostplus.com.au/members/learn-about-super/know-your-investments/choosing-the-right-investment-options](https://hostplus.com.au/members/learn-about-super/know-your-investments/choosing-the-right-investment-options) — `en`, 940 tokens, 0 env hits
10. [https://hostplus.com.au/about-us](https://hostplus.com.au/about-us) — `en`, 315 tokens, 0 env hits
11. [https://hostplus.com.au/about-us/hostplus-online-security](https://hostplus.com.au/about-us/hostplus-online-security) — `en`, 1,146 tokens, 1 env hits — keywords: `preserved`×1
12. [https://hostplus.com.au/employers/your-responsibilities](https://hostplus.com.au/employers/your-responsibilities) — `en`, 1,392 tokens, 0 env hits
13. [https://hostplus.com.au/members/learn-about-super/investment-case-studies](https://hostplus.com.au/members/learn-about-super/investment-case-studies) — `en`, 132 tokens, 2 env hits — keywords: `energy`×2
14. [https://hostplus.com.au/members/learn-about-super/super-101/superannuation-101](https://hostplus.com.au/members/learn-about-super/super-101/superannuation-101) — `en`, 1,188 tokens, 1 env hits — keywords: `preservation`×1
15. [https://hostplus.com.au/employers/your-responsibilities/payday-super](https://hostplus.com.au/employers/your-responsibilities/payday-super) — `en`, 1,284 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `sustainable` × 1
- `waterways` × 1
- `emissions` × 1
- `preserved` × 1
- `preservation` × 1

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
