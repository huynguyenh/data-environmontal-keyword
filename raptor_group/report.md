# Word Count Report: https://www.raptorgroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,693
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://raptorgroup.com/](https://raptorgroup.com/)

## Sources cited (pages crawled)

1. [https://raptorgroup.com/](https://raptorgroup.com/) — `en`, 167 tokens, 0 env hits
2. [https://raptorgroup.com/about](https://raptorgroup.com/about) — `en`, 351 tokens, 0 env hits
3. [https://raptorgroup.com/portfolio_sector/technology](https://raptorgroup.com/portfolio_sector/technology) — `en`, 265 tokens, 0 env hits
4. [https://raptorgroup.com/portfolio_sector/resources](https://raptorgroup.com/portfolio_sector/resources) — `en`, 22 tokens, 0 env hits
5. [https://raptorgroup.com/sectors](https://raptorgroup.com/sectors) — `en`, 359 tokens, 0 env hits
6. [https://raptorgroup.com/portfolio_sector/fintech-digital-assets-finance](https://raptorgroup.com/portfolio_sector/fintech-digital-assets-finance) — `en`, 182 tokens, 0 env hits
7. [https://raptorgroup.com/portfolio_sector/sports](https://raptorgroup.com/portfolio_sector/sports) — `en`, 71 tokens, 0 env hits
8. [https://raptorgroup.com/portfolio_sector/media-gaming](https://raptorgroup.com/portfolio_sector/media-gaming) — `en`, 117 tokens, 0 env hits
9. [https://raptorgroup.com/portfolio_sector/consumer](https://raptorgroup.com/portfolio_sector/consumer) — `en`, 141 tokens, 0 env hits
10. [https://raptorgroup.com/news](https://raptorgroup.com/news) — `en`, 151 tokens, 0 env hits
11. [https://raptorgroup.com/portfolio_sector/health-care](https://raptorgroup.com/portfolio_sector/health-care) — `en`, 98 tokens, 0 env hits
12. [https://raptorgroup.com/portfolio](https://raptorgroup.com/portfolio) — `en`, 182 tokens, 0 env hits
13. [https://raptorgroup.com/ledn-secures-70-million-in-series-b-funding-announces-worlds-first-bitcoin-backed-mortgage-product](https://raptorgroup.com/ledn-secures-70-million-in-series-b-funding-announces-worlds-first-bitcoin-backed-mortgage-product) — `en`, 909 tokens, 1 env hits — keywords: `preserve`×1
14. [https://raptorgroup.com/bolttech-and-max-solution-to-offer-insurance-on-the-max-me-application](https://raptorgroup.com/bolttech-and-max-solution-to-offer-insurance-on-the-max-me-application) — `en`, 306 tokens, 0 env hits
15. [https://raptorgroup.com/crexi-presents-top-commercial-real-estate-trends-in-2022](https://raptorgroup.com/crexi-presents-top-commercial-real-estate-trends-in-2022) — `en`, 1,372 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 1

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
