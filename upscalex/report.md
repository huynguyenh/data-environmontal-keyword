# Word Count Report: https://upscalex.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,227
- **env_word_count:** 16
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://upscalex.ai/](https://upscalex.ai/)

## Sources cited (pages crawled)

1. [https://upscalex.ai/](https://upscalex.ai/) — `en`, 429 tokens, 0 env hits
2. [https://upscalex.ai/content](https://upscalex.ai/content) — `en`, 146 tokens, 0 env hits
3. [https://upscalex.ai/portfolio](https://upscalex.ai/portfolio) — `en`, 359 tokens, 0 env hits
4. [https://upscalex.ai/program](https://upscalex.ai/program) — `en`, 437 tokens, 0 env hits
5. [https://upscalex.ai/community](https://upscalex.ai/community) — `en`, 149 tokens, 0 env hits
6. [https://upscalex.ai/content/agentic-ai-openclaw-conversational-interfaces](https://upscalex.ai/content/agentic-ai-openclaw-conversational-interfaces) — `en`, 1,395 tokens, 5 env hits — keywords: `natural`×4, `environment`×1
7. [https://upscalex.ai/content/personalized-learning-ai-era](https://upscalex.ai/content/personalized-learning-ai-era) — `en`, 1,674 tokens, 2 env hits — keywords: `environments`×2
8. [https://upscalex.ai/content/reimagining-global-supply-chains-agentic-world](https://upscalex.ai/content/reimagining-global-supply-chains-agentic-world) — `en`, 1,645 tokens, 0 env hits
9. [https://upscalex.ai/content/agentic-commerce-evolution-retail](https://upscalex.ai/content/agentic-commerce-evolution-retail) — `en`, 1,993 tokens, 9 env hits — keywords: `natural`×3, `environment`×2, `erosion`×1, `erode`×1, `eco-friendly`×1, `environments`×1

## Env-word breakdown (matched, in original language)

- `natural` × 7
- `environment` × 3
- `environments` × 3
- `erosion` × 1
- `erode` × 1
- `eco-friendly` × 1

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
