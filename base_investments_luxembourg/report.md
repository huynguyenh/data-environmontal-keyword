# Word Count Report: https://www.basesicav.lu

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** it
- **languages_available:** it, en, fr (primary: `it`)
- **translated:** 0
- **total_word_count:** 3,990
- **env_word_count:** 9
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `it` → [https://www.basesicav.lu/](https://www.basesicav.lu/)
- `en` → [https://www.basesicav.lu/en/](https://www.basesicav.lu/en/)
- `fr` → [https://www.basesicav.lu/fr/](https://www.basesicav.lu/fr/)

## Sources cited (pages crawled)

1. [https://basesicav.lu/](https://basesicav.lu/) — `it`, 387 tokens, 0 env hits
2. [https://basesicav.lu/i-comparti/flexible-low-risk-exposure](https://basesicav.lu/i-comparti/flexible-low-risk-exposure) — `it`, 421 tokens, 2 env hits — keywords: `preservazione`×2
3. [https://basesicav.lu/fr](https://basesicav.lu/fr) — `en`, 326 tokens, 0 env hits
4. [https://basesicav.lu/comparti/bonds-value](https://basesicav.lu/comparti/bonds-value) — `it`, 455 tokens, 1 env hits — keywords: `preservazione`×1
5. [https://basesicav.lu/tipo-pubblicazione/documenti-legali](https://basesicav.lu/tipo-pubblicazione/documenti-legali) — `it`, 54 tokens, 0 env hits
6. [https://basesicav.lu/comparti/flexible-low-risk-exposure](https://basesicav.lu/comparti/flexible-low-risk-exposure) — `it`, 421 tokens, 2 env hits — keywords: `preservazione`×2
7. [https://basesicav.lu/i-gestori](https://basesicav.lu/i-gestori) — `it`, 65 tokens, 0 env hits
8. [https://basesicav.lu/comparti/macro-dynamic](https://basesicav.lu/comparti/macro-dynamic) — `it`, 342 tokens, 1 env hits — keywords: `preservazione`×1
9. [https://basesicav.lu/area-legale](https://basesicav.lu/area-legale) — `it`, 258 tokens, 0 env hits
10. [https://basesicav.lu/i-comparti/multi-asset-capital-appreciation-fof](https://basesicav.lu/i-comparti/multi-asset-capital-appreciation-fof) — `it`, 436 tokens, 1 env hits — keywords: `preservazione`×1
11. [https://basesicav.lu/tipo-pubblicazione/archivio](https://basesicav.lu/tipo-pubblicazione/archivio) — `it`, 53 tokens, 0 env hits
12. [https://basesicav.lu/base-investments-sicav](https://basesicav.lu/base-investments-sicav) — `it`, 217 tokens, 1 env hits — keywords: `preservare`×1
13. [https://basesicav.lu/comparti](https://basesicav.lu/comparti) — `it`, 88 tokens, 0 env hits
14. [https://basesicav.lu/i-comparti/sempione-smart-equity](https://basesicav.lu/i-comparti/sempione-smart-equity) — `it`, 414 tokens, 1 env hits — keywords: `preservazione`×1
15. [https://basesicav.lu/tipo-pubblicazione/altro](https://basesicav.lu/tipo-pubblicazione/altro) — `it`, 53 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preservazione` × 8
- `preservare` × 1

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
