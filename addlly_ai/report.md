# Word Count Report: https://www.addlly.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 26,441
- **env_word_count:** 8
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://addlly.ai/](https://addlly.ai/)

## Sources cited (pages crawled)

1. [https://addlly.ai/](https://addlly.ai/) — `en`, 2,416 tokens, 0 env hits
2. [https://addlly.ai/about-us](https://addlly.ai/about-us) — `en`, 1,317 tokens, 1 env hits — keywords: `environment`×1
3. [https://addlly.ai/use-cases](https://addlly.ai/use-cases) — `en`, 595 tokens, 0 env hits
4. [https://addlly.ai/generative-ai-development-company](https://addlly.ai/generative-ai-development-company) — `en`, 1,050 tokens, 2 env hits — keywords: `environments`×1, `wasting`×1
5. [https://addlly.ai/product-detail-page-pdp-ai-agent](https://addlly.ai/product-detail-page-pdp-ai-agent) — `en`, 2,486 tokens, 1 env hits — keywords: `environments`×1
6. [https://addlly.ai/ai-search-visibility-checker-tool](https://addlly.ai/ai-search-visibility-checker-tool) — `en`, 1,977 tokens, 0 env hits
7. [https://addlly.ai/social-media-ai-agent](https://addlly.ai/social-media-ai-agent) — `en`, 1,659 tokens, 0 env hits
8. [https://addlly.ai/psg-digital-marketing-grant](https://addlly.ai/psg-digital-marketing-grant) — `en`, 2,261 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://addlly.ai/ai-blog-writer](https://addlly.ai/ai-blog-writer) — `en`, 1,728 tokens, 1 env hits — keywords: `natural`×1
10. [https://addlly.ai/geo-audit](https://addlly.ai/geo-audit) — `en`, 2,094 tokens, 1 env hits — keywords: `environment`×1
11. [https://addlly.ai/seo-ai-agent](https://addlly.ai/seo-ai-agent) — `en`, 2,431 tokens, 0 env hits
12. [https://addlly.ai/social-listening-ai-agent](https://addlly.ai/social-listening-ai-agent) — `en`, 1,780 tokens, 1 env hits — keywords: `waste`×1
13. [https://addlly.ai/ai-schema-markup-generator](https://addlly.ai/ai-schema-markup-generator) — `en`, 1,731 tokens, 0 env hits
14. [https://addlly.ai/free-demo](https://addlly.ai/free-demo) — `en`, 640 tokens, 0 env hits
15. [https://addlly.ai/ai-writer](https://addlly.ai/ai-writer) — `en`, 2,276 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `environments` × 2
- `wasting` × 1
- `sustainable` × 1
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
