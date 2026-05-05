# Word Count Report: https://www.fundingsocieties.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,509
- **env_word_count:** 59
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://fundingsocieties.com/](https://fundingsocieties.com/)

## Sources cited (pages crawled)

1. [https://fundingsocieties.com/](https://fundingsocieties.com/) — `en`, 1,987 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://fundingsocieties.com/sustainability](https://fundingsocieties.com/sustainability) — `en`, 1,609 tokens, 31 env hits — keywords: `sustainability`×23, `sustainable`×5, `environmental`×2, `environment`×1
3. [https://fundingsocieties.com/about-us/fspl](https://fundingsocieties.com/about-us/fspl) — `en`, 988 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://fundingsocieties.com/about-us](https://fundingsocieties.com/about-us) — `en`, 1,066 tokens, 2 env hits — keywords: `energy`×1, `sustainability`×1
5. [https://fundingsocieties.com/about-us-test-page](https://fundingsocieties.com/about-us-test-page) — `en`, 1,207 tokens, 3 env hits — keywords: `sustainability`×2, `energy`×1
6. [https://fundingsocieties.com/economic-impact-survey](https://fundingsocieties.com/economic-impact-survey) — `en`, 1,545 tokens, 9 env hits — keywords: `sustainable`×4, `climate`×2, `environmental`×1, `environment`×1, `sustainability`×1
7. [https://fundingsocieties.com/growyourwealth/sign-up-investor/successful-submission](https://fundingsocieties.com/growyourwealth/sign-up-investor/successful-submission) — `en`, 770 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://fundingsocieties.com/successful-submission](https://fundingsocieties.com/successful-submission) — `en`, 465 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://fundingsocieties.com/startupfinancing](https://fundingsocieties.com/startupfinancing) — `en`, 1,337 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://fundingsocieties.com/revolving-credit-line](https://fundingsocieties.com/revolving-credit-line) — `en`, 789 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://fundingsocieties.com/in-the-news/2025](https://fundingsocieties.com/in-the-news/2025) — `en`, 897 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://fundingsocieties.com/vdp](https://fundingsocieties.com/vdp) — `en`, 1,682 tokens, 4 env hits — keywords: `environment`×2, `environments`×1, `sustainability`×1
13. [https://fundingsocieties.com/term-loans](https://fundingsocieties.com/term-loans) — `en`, 1,280 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://fundingsocieties.com/property-backed-secured-financing](https://fundingsocieties.com/property-backed-secured-financing) — `en`, 1,031 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://fundingsocieties.com/newsletter-library](https://fundingsocieties.com/newsletter-library) — `en`, 856 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 38
- `sustainable` × 9
- `environment` × 4
- `environmental` × 3
- `energy` × 2
- `climate` × 2
- `environments` × 1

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
