# Word Count Report: https://www.r3i.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,829
- **env_word_count:** 40
- **env_orientation_raw:** 1.04%

## Multi-language alternates declared by site

- `en` → [https://r3i.ai/](https://r3i.ai/)

## Sources cited (pages crawled)

1. [https://r3i.ai/](https://r3i.ai/) — `en`, 148 tokens, 0 env hits
2. [https://r3i.ai/esg](https://r3i.ai/esg) — `en`, 680 tokens, 7 env hits — keywords: `environmental`×2, `sustainable`×2, `climate`×2, `environment`×1
3. [https://r3i.ai/r3isyndicate](https://r3i.ai/r3isyndicate) — `en`, 335 tokens, 2 env hits — keywords: `sustainable`×1, `climate`×1
4. [https://r3i.ai/theventurer-institutional](https://r3i.ai/theventurer-institutional) — `en`, 373 tokens, 1 env hits — keywords: `eroding`×1
5. [https://r3i.ai/r3ifoundation](https://r3i.ai/r3ifoundation) — `en`, 260 tokens, 11 env hits — keywords: `sustainable`×5, `climate`×2, `environment`×1, `water`×1, `energy`×1, `recycled`×1
6. [https://r3i.ai/100champions](https://r3i.ai/100champions) — `en`, 303 tokens, 16 env hits — keywords: `water`×12, `sustainable`×2, `sustainability`×2
7. [https://r3i.ai/r3iwomen](https://r3i.ai/r3iwomen) — `en`, 190 tokens, 1 env hits — keywords: `environment`×1
8. [https://r3i.ai/ourteam](https://r3i.ai/ourteam) — `en`, 293 tokens, 0 env hits
9. [https://r3i.ai/r3iboundless](https://r3i.ai/r3iboundless) — `en`, 173 tokens, 0 env hits
10. [https://r3i.ai/r3iventures](https://r3i.ai/r3iventures) — `en`, 56 tokens, 1 env hits — keywords: `climate`×1
11. [https://r3i.ai/compliance](https://r3i.ai/compliance) — `en`, 105 tokens, 0 env hits
12. [https://r3i.ai/product-page/r3i-baby-short-sleeve-one-piece](https://r3i.ai/product-page/r3i-baby-short-sleeve-one-piece) — `en`, 268 tokens, 0 env hits
13. [https://r3i.ai/product-page/r3i-five-panel-cap-1](https://r3i.ai/product-page/r3i-five-panel-cap-1) — `en`, 174 tokens, 0 env hits
14. [https://r3i.ai/product-page/r3i-men-s-premium-heavyweight-tee](https://r3i.ai/product-page/r3i-men-s-premium-heavyweight-tee) — `en`, 254 tokens, 1 env hits — keywords: `carbon`×1
15. [https://r3i.ai/product-page/r3i-unisex-sweatshirt](https://r3i.ai/product-page/r3i-unisex-sweatshirt) — `en`, 217 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 13
- `sustainable` × 10
- `climate` × 6
- `environment` × 3
- `environmental` × 2
- `sustainability` × 2
- `eroding` × 1
- `energy` × 1
- `recycled` × 1
- `carbon` × 1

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
