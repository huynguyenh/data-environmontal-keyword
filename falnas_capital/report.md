# Word Count Report: https://www.falnascapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,819
- **env_word_count:** 17
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://falnascapital.com/](https://falnascapital.com/)

## Sources cited (pages crawled)

1. [https://falnascapital.com/](https://falnascapital.com/) — `en`, 61 tokens, 2 env hits — keywords: `sustainable`×2
2. [https://falnascapital.com/our-mission](https://falnascapital.com/our-mission) — `en`, 103 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://falnascapital.com/about-us](https://falnascapital.com/about-us) — `en`, 150 tokens, 0 env hits
4. [https://falnascapital.com/falnas-capital-highlights](https://falnascapital.com/falnas-capital-highlights) — `en`, 1,207 tokens, 0 env hits
5. [https://falnascapital.com/philantropy](https://falnascapital.com/philantropy) — `en`, 100 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×2
6. [https://falnascapital.com/falnas-capital-our-team](https://falnascapital.com/falnas-capital-our-team) — `en`, 595 tokens, 2 env hits — keywords: `sustainable`×2
7. [https://falnascapital.com/main](https://falnascapital.com/main) — `en`, 61 tokens, 2 env hits — keywords: `sustainable`×2
8. [https://falnascapital.com/past-investment](https://falnascapital.com/past-investment) — `mixed`, 8 tokens, 0 env hits
9. [https://falnascapital.com/falnas-capital-our-current-investment](https://falnascapital.com/falnas-capital-our-current-investment) — `en`, 1,567 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×1, `natural`×1
10. [https://falnascapital.com/sample-page](https://falnascapital.com/sample-page) — `en`, 166 tokens, 0 env hits
11. [https://falnascapital.com/news](https://falnascapital.com/news) — `en`, 9 tokens, 0 env hits
12. [https://falnascapital.com/falnas-capital-our-current-investment-ver03](https://falnascapital.com/falnas-capital-our-current-investment-ver03) — `en`, 1,284 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
13. [https://falnascapital.com/category/uncategorized](https://falnascapital.com/category/uncategorized) — `en`, 373 tokens, 0 env hits
14. [https://falnascapital.com/eauto-sdn-bhd](https://falnascapital.com/eauto-sdn-bhd) — `en`, 56 tokens, 0 env hits
15. [https://falnascapital.com/naza-communication-sdn-bhd-2](https://falnascapital.com/naza-communication-sdn-bhd-2) — `mixed`, 79 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 12
- `environment` × 4
- `natural` × 1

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
