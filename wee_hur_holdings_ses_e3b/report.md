# Word Count Report: https://www.weehur.com.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,381
- **env_word_count:** 97
- **env_orientation_raw:** 1.16%

## Multi-language alternates declared by site

- `en` → [https://weehur.com.sg/](https://weehur.com.sg/)

## Sources cited (pages crawled)

1. [https://weehur.com.sg/](https://weehur.com.sg/) — `en`, 227 tokens, 3 env hits — keywords: `sustainability`×3
2. [https://weehur.com.sg/csr-sustainability/corporate-social-responsibility](https://weehur.com.sg/csr-sustainability/corporate-social-responsibility) — `en`, 747 tokens, 7 env hits — keywords: `sustainability`×6, `environment`×1
3. [https://weehur.com.sg/csr-sustainability/sustainability](https://weehur.com.sg/csr-sustainability/sustainability) — `en`, 356 tokens, 29 env hits — keywords: `sustainability`×24, `environmental`×4, `environmentally`×1
4. [https://weehur.com.sg/about-us/board-of-directors](https://weehur.com.sg/about-us/board-of-directors) — `en`, 1,037 tokens, 3 env hits — keywords: `sustainability`×3
5. [https://weehur.com.sg/about-us/awards-and-accolades](https://weehur.com.sg/about-us/awards-and-accolades) — `en`, 550 tokens, 8 env hits — keywords: `sustainability`×4, `environmental`×2, `environment-friendly`×1, `environment`×1
6. [https://weehur.com.sg/about-us/group-structure](https://weehur.com.sg/about-us/group-structure) — `en`, 114 tokens, 3 env hits — keywords: `sustainability`×3
7. [https://weehur.com.sg/about-us/senior-management](https://weehur.com.sg/about-us/senior-management) — `en`, 940 tokens, 3 env hits — keywords: `sustainability`×3
8. [https://weehur.com.sg/about-us/vision-and-mission](https://weehur.com.sg/about-us/vision-and-mission) — `en`, 146 tokens, 3 env hits — keywords: `sustainability`×3
9. [https://weehur.com.sg/about-us/about-wee-hur-holdings-ltd](https://weehur.com.sg/about-us/about-wee-hur-holdings-ltd) — `en`, 1,892 tokens, 8 env hits — keywords: `sustainability`×3, `environment`×2, `conservation`×1, `natural`×1, `sustainable`×1
10. [https://weehur.com.sg/about-us](https://weehur.com.sg/about-us) — `en`, 1,366 tokens, 7 env hits — keywords: `sustainability`×3, `waterhub`×2, `environmental`×1, `water`×1
11. [https://weehur.com.sg/csr-sustainability](https://weehur.com.sg/csr-sustainability) — `en`, 119 tokens, 4 env hits — keywords: `sustainability`×4
12. [https://weehur.com.sg/download/fy2018-sustainability-reporting](https://weehur.com.sg/download/fy2018-sustainability-reporting) — `en`, 156 tokens, 6 env hits — keywords: `sustainability`×6
13. [https://weehur.com.sg/download/sustainability-report-fy2020](https://weehur.com.sg/download/sustainability-report-fy2020) — `en`, 156 tokens, 6 env hits — keywords: `sustainability`×6
14. [https://weehur.com.sg/our-business/alternative-investments](https://weehur.com.sg/our-business/alternative-investments) — `en`, 236 tokens, 4 env hits — keywords: `sustainability`×3, `sustainable`×1
15. [https://weehur.com.sg/our-businesses/property-development](https://weehur.com.sg/our-businesses/property-development) — `en`, 339 tokens, 3 env hits — keywords: `sustainability`×3

## Env-word breakdown (matched, in original language)

- `sustainability` × 77
- `environmental` × 7
- `environment` × 4
- `sustainable` × 2
- `waterhub` × 2
- `environmentally` × 1
- `environment-friendly` × 1
- `conservation` × 1
- `natural` × 1
- `water` × 1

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
