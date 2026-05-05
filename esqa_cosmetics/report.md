# Word Count Report: https://www.esqacosmetics.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,226
- **env_word_count:** 14
- **env_orientation_raw:** 0.63%

## Multi-language alternates declared by site

- `en` → [https://esqacosmetics.com/](https://esqacosmetics.com/)

## Sources cited (pages crawled)

1. [https://esqacosmetics.com/](https://esqacosmetics.com/) — `en`, 112 tokens, 0 env hits
2. [https://esqacosmetics.com/pages/about-us](https://esqacosmetics.com/pages/about-us) — `en`, 152 tokens, 1 env hits — keywords: `natural`×1
3. [https://esqacosmetics.com/products/flawless-powder-foundation](https://esqacosmetics.com/products/flawless-powder-foundation) — `en`, 202 tokens, 0 env hits
4. [https://esqacosmetics.com/products/flawless-micro-setting-powder](https://esqacosmetics.com/products/flawless-micro-setting-powder) — `en`, 218 tokens, 1 env hits — keywords: `natural`×1
5. [https://esqacosmetics.com/products/esqa-blush-1](https://esqacosmetics.com/products/esqa-blush-1) — `en`, 142 tokens, 2 env hits — keywords: `natural`×1, `water`×1
6. [https://esqacosmetics.com/products/goddess-eyeshadow-palette](https://esqacosmetics.com/products/goddess-eyeshadow-palette) — `en`, 296 tokens, 1 env hits — keywords: `natural`×1
7. [https://esqacosmetics.com/products/esqa-lip-gloss](https://esqacosmetics.com/products/esqa-lip-gloss) — `en`, 144 tokens, 1 env hits — keywords: `water`×1
8. [https://esqacosmetics.com/products/the-goddess-cheek-palette-1](https://esqacosmetics.com/products/the-goddess-cheek-palette-1) — `en`, 274 tokens, 5 env hits — keywords: `natural`×5
9. [https://esqacosmetics.com/products/brow-pomade-pencil](https://esqacosmetics.com/products/brow-pomade-pencil) — `en`, 124 tokens, 0 env hits
10. [https://esqacosmetics.com/products/esqa-wonder-crush-serum-liquid-blush](https://esqacosmetics.com/products/esqa-wonder-crush-serum-liquid-blush) — `en`, 276 tokens, 3 env hits — keywords: `natural`×1, `water-resistant`×1, `environmental`×1
11. [https://esqacosmetics.com/collections/cushion-serum](https://esqacosmetics.com/collections/cushion-serum) — `en`, 56 tokens, 0 env hits
12. [https://esqacosmetics.com/collections/primer-serum](https://esqacosmetics.com/collections/primer-serum) — `en`, 123 tokens, 0 env hits
13. [https://esqacosmetics.com/collections/concealer](https://esqacosmetics.com/collections/concealer) — `en`, 48 tokens, 0 env hits
14. [https://esqacosmetics.com/pages/official-resellers](https://esqacosmetics.com/pages/official-resellers) — `en`, 8 tokens, 0 env hits
15. [https://esqacosmetics.com/collections/setting-spray](https://esqacosmetics.com/collections/setting-spray) — `en`, 51 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 10
- `water` × 2
- `water-resistant` × 1
- `environmental` × 1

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
