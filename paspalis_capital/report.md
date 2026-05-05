# Word Count Report: https://www.paspalis.com.au

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,545
- **env_word_count:** 8
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://paspalis.com.au/](https://paspalis.com.au/)

## Sources cited (pages crawled)

1. [https://paspalis.com.au/](https://paspalis.com.au/) — `en`, 28 tokens, 0 env hits
2. [https://paspalis.com.au/about-paspalis/team](https://paspalis.com.au/about-paspalis/team) — `en`, 786 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
3. [https://paspalis.com.au/about-paspalis-property](https://paspalis.com.au/about-paspalis-property) — `en`, 86 tokens, 0 env hits
4. [https://paspalis.com.au/about-paspalis](https://paspalis.com.au/about-paspalis) — `en`, 476 tokens, 1 env hits — keywords: `environment`×1
5. [https://paspalis.com.au/about-paspalis/news](https://paspalis.com.au/about-paspalis/news) — `en`, 799 tokens, 0 env hits
6. [https://paspalis.com.au/about-nt-invest](https://paspalis.com.au/about-nt-invest) — `en`, 240 tokens, 1 env hits — keywords: `environment`×1
7. [https://paspalis.com.au/about-paspalis/discalimer](https://paspalis.com.au/about-paspalis/discalimer) — `en`, 821 tokens, 0 env hits
8. [https://paspalis.com.au/about-paspalis-property/facility-services](https://paspalis.com.au/about-paspalis-property/facility-services) — `en`, 86 tokens, 0 env hits
9. [https://paspalis.com.au/about-paspalis/live-and-work-in-the-nt](https://paspalis.com.au/about-paspalis/live-and-work-in-the-nt) — `en`, 995 tokens, 0 env hits
10. [https://paspalis.com.au/about-nt-invest/paspalis-co-investment-fund](https://paspalis.com.au/about-nt-invest/paspalis-co-investment-fund) — `en`, 543 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×1, `energy`×1
11. [https://paspalis.com.au/about-nt-invest/darwin-innovation-hub](https://paspalis.com.au/about-nt-invest/darwin-innovation-hub) — `en`, 179 tokens, 0 env hits
12. [https://paspalis.com.au/our-mandate](https://paspalis.com.au/our-mandate) — `en`, 125 tokens, 0 env hits
13. [https://paspalis.com.au/darwin-innovation-hub](https://paspalis.com.au/darwin-innovation-hub) — `en`, 191 tokens, 0 env hits
14. [https://paspalis.com.au/paspalis-capital-2](https://paspalis.com.au/paspalis-capital-2) — `en`, 139 tokens, 0 env hits
15. [https://paspalis.com.au/singaporean-telecom-provider-transcelestial-paspalis-to-test-laser-technology-in-the-territory](https://paspalis.com.au/singaporean-telecom-provider-transcelestial-paspalis-to-test-laser-technology-in-the-territory) — `en`, 51 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `environment` × 2
- `environments` × 1
- `sustainability` × 1
- `energy` × 1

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
