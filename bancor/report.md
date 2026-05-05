# Word Count Report: https://www.bancor.network

## Summary

- **crawl_status:** partial
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,300
- **env_word_count:** 87
- **env_orientation_raw:** 2.02%

## Multi-language alternates declared by site

- `en` → [https://bancor.network/](https://bancor.network/)

## Sources cited (pages crawled)

1. [https://bancor.network/](https://bancor.network/) — `en`, 670 tokens, 4 env hits — keywords: `carbon`×4
2. [https://bancor.network/about](https://bancor.network/about) — `en`, 345 tokens, 5 env hits — keywords: `carbon`×5
3. [https://bancor.network/use-cases/token-projects](https://bancor.network/use-cases/token-projects) — `en`, 253 tokens, 3 env hits — keywords: `carbon`×2, `environment`×1
4. [https://bancor.network/use-cases/market-makers](https://bancor.network/use-cases/market-makers) — `en`, 270 tokens, 3 env hits — keywords: `carbon`×2, `recycle`×1
5. [https://bancor.network/use-cases/blockchains](https://bancor.network/use-cases/blockchains) — `en`, 249 tokens, 3 env hits — keywords: `carbon`×3
6. [https://bancor.network/arbfastlane-archive](https://bancor.network/arbfastlane-archive) — `en`, 563 tokens, 15 env hits — keywords: `carbon`×15
7. [https://bancor.network/brand](https://bancor.network/brand) — `en`, 306 tokens, 5 env hits — keywords: `carbon`×5
8. [https://bancor.network/powered-by-bancor](https://bancor.network/powered-by-bancor) — `en`, 290 tokens, 5 env hits — keywords: `carbon`×5
9. [https://bancor.network/arbfastlane](https://bancor.network/arbfastlane) — `en`, 1,354 tokens, 44 env hits — keywords: `carbon`×44
10. [https://bancor.network/whitepaper](https://bancor.network/whitepaper) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 85
- `environment` × 1
- `recycle` × 1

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
