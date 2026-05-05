# Word Count Report: https://www.naptha.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,960
- **env_word_count:** 8
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://naptha.ai/](https://naptha.ai/)

## Sources cited (pages crawled)

1. [https://naptha.ai/](https://naptha.ai/) — `en`, 168 tokens, 1 env hits — keywords: `energy`×1
2. [https://naptha.ai/events](https://naptha.ai/events) — `en`, 35 tokens, 0 env hits
3. [https://naptha.ai/brand-guide](https://naptha.ai/brand-guide) — `en`, 461 tokens, 0 env hits
4. [https://naptha.ai/site-map](https://naptha.ai/site-map) — `en`, 108 tokens, 0 env hits
5. [https://naptha.ai/newsroom](https://naptha.ai/newsroom) — `en`, 2,049 tokens, 0 env hits
6. [https://naptha.ai/pages/ai-platform](https://naptha.ai/pages/ai-platform) — `en`, 41 tokens, 0 env hits
7. [https://naptha.ai/pages/ai-service-providers](https://naptha.ai/pages/ai-service-providers) — `en`, 39 tokens, 0 env hits
8. [https://naptha.ai/pages/ai-services](https://naptha.ai/pages/ai-services) — `en`, 40 tokens, 1 env hits — keywords: `natural`×1
9. [https://naptha.ai/?landing=ai-platform](https://naptha.ai/?landing=ai-platform) — `en`, 168 tokens, 1 env hits — keywords: `energy`×1
10. [https://naptha.ai/?landing=ai-platform&action=footer&ftext=comprehensive platform for AI development and deployment](https://naptha.ai/?landing=ai-platform&action=footer&ftext=comprehensive platform for AI development and deployment) — `en`, 168 tokens, 1 env hits — keywords: `energy`×1
11. [https://naptha.ai/?landing=ai-service-providers](https://naptha.ai/?landing=ai-service-providers) — `en`, 168 tokens, 1 env hits — keywords: `energy`×1
12. [https://naptha.ai/?landing=ai-service-providers&action=footer&ftext=network for connecting with AI service providers](https://naptha.ai/?landing=ai-service-providers&action=footer&ftext=network for connecting with AI service providers) — `en`, 168 tokens, 1 env hits — keywords: `energy`×1
13. [https://naptha.ai/?landing=ai-services](https://naptha.ai/?landing=ai-services) — `en`, 168 tokens, 1 env hits — keywords: `energy`×1
14. [https://naptha.ai/?landing=ai-services&action=footer&ftext=provider of enterprise AI services and solutions](https://naptha.ai/?landing=ai-services&action=footer&ftext=provider of enterprise AI services and solutions) — `en`, 168 tokens, 1 env hits — keywords: `energy`×1
15. [https://naptha.ai/post/launching-the-naptha-stack-v1-beta](https://naptha.ai/post/launching-the-naptha-stack-v1-beta) — `en`, 11 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 7
- `natural` × 1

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
