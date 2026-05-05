# Word Count Report: https://www.hypotenuse.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, br, it, es (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,756
- **env_word_count:** 11
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://www.hypotenuse.ai/](https://www.hypotenuse.ai/)
- `br` → [https://pt-br.hypotenuse.ai/](https://pt-br.hypotenuse.ai/)
- `it` → [https://it.hypotenuse.ai/](https://it.hypotenuse.ai/)
- `es` → [https://es.hypotenuse.ai/](https://es.hypotenuse.ai/)

## Sources cited (pages crawled)

1. [https://hypotenuse.ai/](https://hypotenuse.ai/) — `en`, 885 tokens, 3 env hits — keywords: `natural`×2, `waste`×1
2. [https://hypotenuse.ai/industries/beauty-personal-care](https://hypotenuse.ai/industries/beauty-personal-care) — `en`, 578 tokens, 0 env hits
3. [https://hypotenuse.ai/features/ai-pim-solution](https://hypotenuse.ai/features/ai-pim-solution) — `en`, 1,461 tokens, 3 env hits — keywords: `natural`×1, `preserving`×1, `environments`×1
4. [https://hypotenuse.ai/features/ai-bulk-translate](https://hypotenuse.ai/features/ai-bulk-translate) — `en`, 1,223 tokens, 3 env hits — keywords: `preserved`×1, `natural`×1, `preserving`×1
5. [https://hypotenuse.ai/features/ai-batch-editor](https://hypotenuse.ai/features/ai-batch-editor) — `en`, 1,311 tokens, 1 env hits — keywords: `natural`×1
6. [https://hypotenuse.ai/features/brand-voice](https://hypotenuse.ai/features/brand-voice) — `en`, 793 tokens, 1 env hits — keywords: `environment`×1
7. [https://hypotenuse.ai/features/automated-product-tagging](https://hypotenuse.ai/features/automated-product-tagging) — `en`, 960 tokens, 0 env hits
8. [https://hypotenuse.ai/tools/product-image-description-generator](https://hypotenuse.ai/tools/product-image-description-generator) — `en`, 1,140 tokens, 0 env hits
9. [https://hypotenuse.ai/industries/automotive](https://hypotenuse.ai/industries/automotive) — `en`, 616 tokens, 0 env hits
10. [https://hypotenuse.ai/features/bulk-generation](https://hypotenuse.ai/features/bulk-generation) — `en`, 1,063 tokens, 0 env hits
11. [https://hypotenuse.ai/industries/industrial-supplies](https://hypotenuse.ai/industries/industrial-supplies) — `en`, 572 tokens, 0 env hits
12. [https://hypotenuse.ai/features/ai-product-photography](https://hypotenuse.ai/features/ai-product-photography) — `en`, 616 tokens, 0 env hits
13. [https://hypotenuse.ai/industries](https://hypotenuse.ai/industries) — `en`, 339 tokens, 0 env hits
14. [https://hypotenuse.ai/industries/fashion](https://hypotenuse.ai/industries/fashion) — `en`, 636 tokens, 0 env hits
15. [https://hypotenuse.ai/industries/furniture](https://hypotenuse.ai/industries/furniture) — `en`, 563 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 5
- `preserving` × 2
- `waste` × 1
- `environments` × 1
- `preserved` × 1
- `environment` × 1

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
