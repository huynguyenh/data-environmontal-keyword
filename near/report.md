# Word Count Report: https://www.near.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,380
- **env_word_count:** 10
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://near.org/](https://near.org/)

## Sources cited (pages crawled)

1. [https://near.org/](https://near.org/) — `en`, 521 tokens, 0 env hits
2. [https://near.org/roadmap-history](https://near.org/roadmap-history) — `en`, 464 tokens, 0 env hits
3. [https://near.org/founder-hub](https://near.org/founder-hub) — `en`, 556 tokens, 2 env hits — keywords: `environment`×1, `energy`×1
4. [https://near.org/blockchain](https://near.org/blockchain) — `en`, 1,047 tokens, 2 env hits — keywords: `preserving`×1, `environments`×1
5. [https://near.org/blog](https://near.org/blog) — `en`, 44 tokens, 0 env hits
6. [https://near.org/developer-hub](https://near.org/developer-hub) — `en`, 248 tokens, 1 env hits — keywords: `environments`×1
7. [https://near.org/chain-abstraction](https://near.org/chain-abstraction) — `en`, 748 tokens, 2 env hits — keywords: `environments`×2
8. [https://near.org/ai](https://near.org/ai) — `en`, 804 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
9. [https://near.org/intents](https://near.org/intents) — `en`, 130 tokens, 0 env hits
10. [https://near.org/funding](https://near.org/funding) — `en`, 493 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://near.org/collection/Blockchain%20for%20AI](https://near.org/collection/Blockchain%20for%20AI) — `en`, 138 tokens, 0 env hits
12. [https://near.org/collection/Blockchain for AI](https://near.org/collection/Blockchain for AI) — `en`, 138 tokens, 0 env hits
13. [https://near.org/blog/nightshade-2-launches-on-near-mainnet-introducing-stateless-validation](https://near.org/blog/nightshade-2-launches-on-near-mainnet-introducing-stateless-validation) — `en`, 19 tokens, 0 env hits
14. [https://near.org/blog/introducing-the-mindshare-index-ai-agent-autonomous-trading-powered-by-shade-agents](https://near.org/blog/introducing-the-mindshare-index-ai-agent-autonomous-trading-powered-by-shade-agents) — `en`, 18 tokens, 0 env hits
15. [https://near.org/blog/unpacking-near-intents-a-deep-dive](https://near.org/blog/unpacking-near-intents-a-deep-dive) — `en`, 12 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 5
- `environment` × 2
- `energy` × 1
- `preserving` × 1
- `sustainable` × 1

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
