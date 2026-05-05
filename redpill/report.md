# Word Count Report: https://www.redpill.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,940
- **env_word_count:** 4
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://redpill.ai/](https://redpill.ai/)

## Sources cited (pages crawled)

1. [https://redpill.ai/](https://redpill.ai/) — `en`, 1,451 tokens, 1 env hits — keywords: `preserving`×1
2. [https://redpill.ai/models](https://redpill.ai/models) — `en`, 59 tokens, 0 env hits
3. [https://redpill.ai/pricing](https://redpill.ai/pricing) — `en`, 682 tokens, 0 env hits
4. [https://redpill.ai/models/qwen/qwen3.5-27b](https://redpill.ai/models/qwen/qwen3.5-27b) — `en`, 210 tokens, 0 env hits
5. [https://redpill.ai/models/z-ai/glm-4.7-flash](https://redpill.ai/models/z-ai/glm-4.7-flash) — `en`, 238 tokens, 0 env hits
6. [https://redpill.ai/models/qwen/qwen3-embedding-8b](https://redpill.ai/models/qwen/qwen3-embedding-8b) — `en`, 235 tokens, 0 env hits
7. [https://redpill.ai/models/phala/uncensored-24b](https://redpill.ai/models/phala/uncensored-24b) — `en`, 243 tokens, 1 env hits — keywords: `preserving`×1
8. [https://redpill.ai/models/sentence-transformers/all-minilm-l6-v2](https://redpill.ai/models/sentence-transformers/all-minilm-l6-v2) — `en`, 203 tokens, 0 env hits
9. [https://redpill.ai/models/qwen/qwen3-vl-30b-a3b-instruct](https://redpill.ai/models/qwen/qwen3-vl-30b-a3b-instruct) — `en`, 268 tokens, 0 env hits
10. [https://redpill.ai/dashboard](https://redpill.ai/dashboard) — `en`, 32 tokens, 0 env hits
11. [https://redpill.ai/why-private-ai](https://redpill.ai/why-private-ai) — `en`, 566 tokens, 1 env hits — keywords: `environment`×1
12. [https://redpill.ai/developer](https://redpill.ai/developer) — `en`, 973 tokens, 1 env hits — keywords: `preserving`×1
13. [https://redpill.ai/models/anthropic/claude-sonnet-4.5](https://redpill.ai/models/anthropic/claude-sonnet-4.5) — `en`, 299 tokens, 0 env hits
14. [https://redpill.ai/models/anthropic/claude-opus-4.1](https://redpill.ai/models/anthropic/claude-opus-4.1) — `en`, 241 tokens, 0 env hits
15. [https://redpill.ai/models/anthropic/claude-opus-4](https://redpill.ai/models/anthropic/claude-opus-4) — `en`, 240 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserving` × 3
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
