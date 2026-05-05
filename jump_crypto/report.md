# Word Count Report: https://jumpcrypto.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,451
- **env_word_count:** 44
- **env_orientation_raw:** 0.30%

## Multi-language alternates declared by site

- `en` → [https://jumpcrypto.com/](https://jumpcrypto.com/)

## Sources cited (pages crawled)

1. [https://jumpcrypto.com/](https://jumpcrypto.com/) — `en`, 152 tokens, 0 env hits
2. [https://jumpcrypto.com/resources/propamms-and-the-next-chapter-of-permissionless-market-structure](https://jumpcrypto.com/resources/propamms-and-the-next-chapter-of-permissionless-market-structure) — `en`, 4,070 tokens, 12 env hits — keywords: `natural`×4, `environment`×4, `preserving`×2, `toxic`×1, `toxicity`×1
3. [https://jumpcrypto.com/company-pages/pricing](https://jumpcrypto.com/company-pages/pricing) — `?`, 0 tokens, 0 env hits
4. [https://jumpcrypto.com/trade](https://jumpcrypto.com/trade) — `en`, 37 tokens, 0 env hits
5. [https://jumpcrypto.com/connect](https://jumpcrypto.com/connect) — `en`, 72 tokens, 0 env hits
6. [https://jumpcrypto.com/resource-category/blogs](https://jumpcrypto.com/resource-category/blogs) — `en`, 202 tokens, 0 env hits
7. [https://jumpcrypto.com/build/firedancer](https://jumpcrypto.com/build/firedancer) — `en`, 369 tokens, 0 env hits
8. [https://jumpcrypto.com/resources/dual-flow-batch-auction](https://jumpcrypto.com/resources/dual-flow-batch-auction) — `en`, 5,085 tokens, 27 env hits — keywords: `natural`×17, `toxic`×4, `toxicity`×3, `preserving`×2, `preserve`×1
9. [https://jumpcrypto.com/resource-category/newsroom](https://jumpcrypto.com/resource-category/newsroom) — `en`, 223 tokens, 0 env hits
10. [https://jumpcrypto.com/invest](https://jumpcrypto.com/invest) — `en`, 203 tokens, 0 env hits
11. [https://jumpcrypto.com/building](https://jumpcrypto.com/building) — `en`, 782 tokens, 0 env hits
12. [https://jumpcrypto.com/insights](https://jumpcrypto.com/insights) — `en`, 1,036 tokens, 2 env hits — keywords: `preserving`×2
13. [https://jumpcrypto.com/resources/quantum-migration-paths-for-solana](https://jumpcrypto.com/resources/quantum-migration-paths-for-solana) — `en`, 1,896 tokens, 1 env hits — keywords: `preserving`×1
14. [https://jumpcrypto.com/elephant-graveyard/old-home](https://jumpcrypto.com/elephant-graveyard/old-home) — `?`, 0 tokens, 0 env hits
15. [https://jumpcrypto.com/resources/strategic-liquidity-provision-in-uniswap-v3](https://jumpcrypto.com/resources/strategic-liquidity-provision-in-uniswap-v3) — `en`, 324 tokens, 2 env hits — keywords: `preserving`×2

## Env-word breakdown (matched, in original language)

- `natural` × 21
- `preserving` × 9
- `toxic` × 5
- `environment` × 4
- `toxicity` × 4
- `preserve` × 1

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
