# Word Count Report: https://wavescantech.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,899
- **env_word_count:** 138
- **env_orientation_raw:** 2.00%

## Multi-language alternates declared by site

- `en` → [https://wavescantech.org/](https://wavescantech.org/)

## Sources cited (pages crawled)

1. [https://wavescantech.org/](https://wavescantech.org/) — `en`, 256 tokens, 7 env hits — keywords: `environment`×3, `energy`×2, `sustainable`×1, `environments`×1
2. [https://wavescantech.org/built-environment-pfi](https://wavescantech.org/built-environment-pfi) — `en`, 736 tokens, 12 env hits — keywords: `environment`×7, `energy`×3, `preserves`×1, `environments`×1
3. [https://wavescantech.org/built-environment](https://wavescantech.org/built-environment) — `en`, 299 tokens, 9 env hits — keywords: `environment`×8, `energy`×1
4. [https://wavescantech.org/built-environment-psi](https://wavescantech.org/built-environment-psi) — `en`, 831 tokens, 20 env hits — keywords: `water`×9, `environment`×7, `energy`×3, `environments`×1
5. [https://wavescantech.org/built-environment-restoration](https://wavescantech.org/built-environment-restoration) — `en`, 456 tokens, 12 env hits — keywords: `environment`×7, `energy`×3, `water`×1, `environments`×1
6. [https://wavescantech.org/about](https://wavescantech.org/about) — `en`, 475 tokens, 5 env hits — keywords: `environment`×4, `energy`×1
7. [https://wavescantech.org/services](https://wavescantech.org/services) — `en`, 220 tokens, 5 env hits — keywords: `environment`×3, `energy`×2
8. [https://wavescantech.org/products](https://wavescantech.org/products) — `en`, 285 tokens, 4 env hits — keywords: `environment`×3, `energy`×1
9. [https://wavescantech.org/scanner-technology](https://wavescantech.org/scanner-technology) — `en`, 499 tokens, 5 env hits — keywords: `environment`×3, `water`×1, `energy`×1
10. [https://wavescantech.org/use-cases](https://wavescantech.org/use-cases) — `en`, 391 tokens, 13 env hits — keywords: `environment`×7, `energy`×5, `environments`×1
11. [https://wavescantech.org/o](https://wavescantech.org/o) — `en`, 354 tokens, 4 env hits — keywords: `environment`×3, `energy`×1
12. [https://wavescantech.org/scanning-systems](https://wavescantech.org/scanning-systems) — `en`, 474 tokens, 4 env hits — keywords: `environment`×3, `energy`×1
13. [https://wavescantech.org/energy-sector](https://wavescantech.org/energy-sector) — `en`, 883 tokens, 30 env hits — keywords: `energy`×12, `water`×8, `environment`×7, `carbon`×2, `environments`×1
14. [https://wavescantech.org/thanks-sabic-for-hosting-our-wavescan-team-and-allowing-us-to-showcase-our-technological-solution-in-saudi-arabia](https://wavescantech.org/thanks-sabic-for-hosting-our-wavescan-team-and-allowing-us-to-showcase-our-technological-solution-in-saudi-arabia) — `en`, 294 tokens, 4 env hits — keywords: `environment`×3, `energy`×1
15. [https://wavescantech.org/product-spec-sheet](https://wavescantech.org/product-spec-sheet) — `en`, 446 tokens, 4 env hits — keywords: `environment`×3, `energy`×1

## Env-word breakdown (matched, in original language)

- `environment` × 71
- `energy` × 38
- `water` × 19
- `environments` × 6
- `carbon` × 2
- `sustainable` × 1
- `preserves` × 1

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
