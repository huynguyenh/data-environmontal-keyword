# Word Count Report: https://www.questflow.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,385
- **env_word_count:** 18
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `en` → [https://questflow.ai/](https://questflow.ai/)

## Sources cited (pages crawled)

1. [https://questflow.ai/](https://questflow.ai/) — `en`, 10 tokens, 0 env hits
2. [https://questflow.ai/vision?utm_source=website&utm_medium=footer&utm_campaign=questflow](https://questflow.ai/vision?utm_source=website&utm_medium=footer&utm_campaign=questflow) — `en`, 494 tokens, 1 env hits — keywords: `waste`×1
3. [https://questflow.ai/vision?utm_source=website&utm_medium=navBar&utm_campaign=questflow](https://questflow.ai/vision?utm_source=website&utm_medium=navBar&utm_campaign=questflow) — `en`, 494 tokens, 1 env hits — keywords: `waste`×1
4. [https://questflow.ai/customers?utm_source=website&utm_medium=navBar&utm_campaign=questflow](https://questflow.ai/customers?utm_source=website&utm_medium=navBar&utm_campaign=questflow) — `en`, 236 tokens, 0 env hits
5. [https://questflow.ai/pricing?utm_source=website&utm_medium=navBar&utm_campaign=questflow](https://questflow.ai/pricing?utm_source=website&utm_medium=navBar&utm_campaign=questflow) — `en`, 252 tokens, 0 env hits
6. [https://questflow.ai/pricing?utm_source=website&utm_medium=footer&utm_campaign=questflow](https://questflow.ai/pricing?utm_source=website&utm_medium=footer&utm_campaign=questflow) — `en`, 252 tokens, 0 env hits
7. [https://questflow.ai/customers?utm_source=website&utm_medium=footer&utm_campaign=questflow](https://questflow.ai/customers?utm_source=website&utm_medium=footer&utm_campaign=questflow) — `en`, 236 tokens, 0 env hits
8. [https://questflow.ai/qdp?utm_source=website&utm_medium=footer&utm_campaign=questflow](https://questflow.ai/qdp?utm_source=website&utm_medium=footer&utm_campaign=questflow) — `en`, 411 tokens, 0 env hits
9. [https://questflow.ai/qdp?utm_source=website&utm_medium=navBar&utm_campaign=questflow](https://questflow.ai/qdp?utm_source=website&utm_medium=navBar&utm_campaign=questflow) — `en`, 411 tokens, 0 env hits
10. [https://questflow.ai/vision](https://questflow.ai/vision) — `en`, 494 tokens, 1 env hits — keywords: `waste`×1
11. [https://questflow.ai/customers/circle](https://questflow.ai/customers/circle) — `en`, 954 tokens, 1 env hits — keywords: `natural`×1
12. [https://questflow.ai/customers/coinbase](https://questflow.ai/customers/coinbase) — `en`, 1,178 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
13. [https://questflow.ai/customers/coingecko](https://questflow.ai/customers/coingecko) — `en`, 1,166 tokens, 6 env hits — keywords: `natural`×5, `preserving`×1
14. [https://questflow.ai/customers/google](https://questflow.ai/customers/google) — `en`, 942 tokens, 5 env hits — keywords: `natural`×4, `environments`×1
15. [https://questflow.ai/customers/mongodb](https://questflow.ai/customers/mongodb) — `en`, 855 tokens, 1 env hits — keywords: `environments`×1

## Env-word breakdown (matched, in original language)

- `natural` × 11
- `waste` × 3
- `environments` × 2
- `environment` × 1
- `preserving` × 1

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
