# Word Count Report: https://www.5iventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,310
- **env_word_count:** 25
- **env_orientation_raw:** 0.47%

## Multi-language alternates declared by site

- `en` → [https://5iventures.com/](https://5iventures.com/)

## Sources cited (pages crawled)

1. [https://5iventures.com/](https://5iventures.com/) — `en`, 1,032 tokens, 5 env hits — keywords: `sustainable`×5
2. [https://5iventures.com/about-us](https://5iventures.com/about-us) — `en`, 964 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
3. [https://5iventures.com/our-portfolio/rently-sg](https://5iventures.com/our-portfolio/rently-sg) — `en`, 318 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
4. [https://5iventures.com/our-portfolio/finn-app-pte](https://5iventures.com/our-portfolio/finn-app-pte) — `en`, 318 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
5. [https://5iventures.com/our-portfolio/volt-io](https://5iventures.com/our-portfolio/volt-io) — `en`, 174 tokens, 0 env hits
6. [https://5iventures.com/our-portfolio/june](https://5iventures.com/our-portfolio/june) — `en`, 40 tokens, 0 env hits
7. [https://5iventures.com/our-portfolio/fox-i](https://5iventures.com/our-portfolio/fox-i) — `en`, 317 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
8. [https://5iventures.com/portfolio](https://5iventures.com/portfolio) — `en`, 754 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
9. [https://5iventures.com/our-portfolio/hello-health-group](https://5iventures.com/our-portfolio/hello-health-group) — `en`, 319 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
10. [https://5iventures.com/our-portfolio/eye-able](https://5iventures.com/our-portfolio/eye-able) — `en`, 320 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
11. [https://5iventures.com/our-portfolio/kruncher](https://5iventures.com/our-portfolio/kruncher) — `en`, 41 tokens, 0 env hits
12. [https://5iventures.com/our-portfolio/kyberlife](https://5iventures.com/our-portfolio/kyberlife) — `en`, 40 tokens, 0 env hits
13. [https://5iventures.com/our-portfolio/aisentr](https://5iventures.com/our-portfolio/aisentr) — `en`, 41 tokens, 0 env hits
14. [https://5iventures.com/our-portfolio/go-upscale](https://5iventures.com/our-portfolio/go-upscale) — `en`, 314 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
15. [https://5iventures.com/our-portfolio/lucid-pay](https://5iventures.com/our-portfolio/lucid-pay) — `en`, 318 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 15
- `environment` × 7
- `sustainability` × 3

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
