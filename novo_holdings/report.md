# Word Count Report: https://www.novoholdings.dk

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,284
- **env_word_count:** 31
- **env_orientation_raw:** 0.59%

## Multi-language alternates declared by site

- `en` → [https://novoholdings.dk/](https://novoholdings.dk/)

## Sources cited (pages crawled)

1. [https://novoholdings.dk/](https://novoholdings.dk/) — `en`, 568 tokens, 2 env hits — keywords: `sustainability`×2
2. [https://novoholdings.dk/about](https://novoholdings.dk/about) — `en`, 765 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
3. [https://novoholdings.dk/responsible-investments](https://novoholdings.dk/responsible-investments) — `en`, 340 tokens, 6 env hits — keywords: `sustainable`×3, `environmental`×2, `sustainability`×1
4. [https://novoholdings.dk/responsible-investments-approach](https://novoholdings.dk/responsible-investments-approach) — `en`, 433 tokens, 3 env hits — keywords: `sustainable`×2, `environmental`×1
5. [https://novoholdings.dk/responsible-tax](https://novoholdings.dk/responsible-tax) — `en`, 748 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://novoholdings.dk/societal-impact](https://novoholdings.dk/societal-impact) — `en`, 199 tokens, 2 env hits — keywords: `sustainable`×2
7. [https://novoholdings.dk/people](https://novoholdings.dk/people) — `en`, 130 tokens, 0 env hits
8. [https://novoholdings.dk/investments/capital-investments](https://novoholdings.dk/investments/capital-investments) — `en`, 321 tokens, 5 env hits — keywords: `energy`×5
9. [https://novoholdings.dk/investments/planetary-health-investments](https://novoholdings.dk/investments/planetary-health-investments) — `en`, 413 tokens, 8 env hits — keywords: `sustainable`×4, `emissions`×1, `climate`×1, `natural`×1, `waste`×1
10. [https://novoholdings.dk/investments/principal-investments](https://novoholdings.dk/investments/principal-investments) — `en`, 354 tokens, 0 env hits
11. [https://novoholdings.dk/investment-regions/asia](https://novoholdings.dk/investment-regions/asia) — `en`, 216 tokens, 0 env hits
12. [https://novoholdings.dk/news](https://novoholdings.dk/news) — `en`, 245 tokens, 1 env hits — keywords: `energy`×1
13. [https://novoholdings.dk/media](https://novoholdings.dk/media) — `en`, 126 tokens, 0 env hits
14. [https://novoholdings.dk/investments/venture-investments](https://novoholdings.dk/investments/venture-investments) — `en`, 347 tokens, 0 env hits
15. [https://novoholdings.dk/investment-regions/northamerica](https://novoholdings.dk/investment-regions/northamerica) — `en`, 79 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 13
- `energy` × 6
- `sustainability` × 5
- `environmental` × 3
- `emissions` × 1
- `climate` × 1
- `natural` × 1
- `waste` × 1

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
