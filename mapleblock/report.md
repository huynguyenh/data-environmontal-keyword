# Word Count Report: https://www.mapleblock.capital

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,307
- **env_word_count:** 19
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://mapleblock.capital/](https://mapleblock.capital/)

## Sources cited (pages crawled)

1. [https://mapleblock.capital/](https://mapleblock.capital/) — `en`, 63 tokens, 0 env hits
2. [https://mapleblock.capital/index.html](https://mapleblock.capital/index.html) — `en`, 63 tokens, 0 env hits
3. [https://mapleblock.capital/portfolio.html](https://mapleblock.capital/portfolio.html) — `en`, 1,043 tokens, 0 env hits
4. [https://mapleblock.capital/blog](https://mapleblock.capital/blog) — `en`, 656 tokens, 1 env hits — keywords: `environments`×1
5. [https://mapleblock.capital/blog/thesis](https://mapleblock.capital/blog/thesis) — `en`, 6 tokens, 0 env hits
6. [https://mapleblock.capital/blog/fantom-foundation-and-mapleblock-capital-partnership-announcement](https://mapleblock.capital/blog/fantom-foundation-and-mapleblock-capital-partnership-announcement) — `en`, 400 tokens, 0 env hits
7. [https://mapleblock.capital/blog/flash-loans](https://mapleblock.capital/blog/flash-loans) — `en`, 2,133 tokens, 0 env hits
8. [https://mapleblock.capital/blog/gaming-guilds-frontiers-of-the-metaverse](https://mapleblock.capital/blog/gaming-guilds-frontiers-of-the-metaverse) — `en`, 2,998 tokens, 1 env hits — keywords: `watershed`×1
9. [https://mapleblock.capital/category/article](https://mapleblock.capital/category/article) — `?`, 0 tokens, 0 env hits
10. [https://mapleblock.capital/blog/particle-network-unifying-all-chains-through-universal-accounts](https://mapleblock.capital/blog/particle-network-unifying-all-chains-through-universal-accounts) — `en`, 4,839 tokens, 7 env hits — keywords: `environment`×4, `erode`×2, `preservation`×1
11. [https://mapleblock.capital/blog/chaingpt-ai-solutions-for-web3-ecosystem](https://mapleblock.capital/blog/chaingpt-ai-solutions-for-web3-ecosystem) — `en`, 3,193 tokens, 3 env hits — keywords: `natural`×1, `erode`×1, `environments`×1
12. [https://mapleblock.capital/blog/polyhedra-network-bringing-advanced-interoperability-and-scalability](https://mapleblock.capital/blog/polyhedra-network-bringing-advanced-interoperability-and-scalability) — `en`, 2,124 tokens, 3 env hits — keywords: `environment`×3
13. [https://mapleblock.capital/blog/canza-finance-africas-gateway-to-prosperity](https://mapleblock.capital/blog/canza-finance-africas-gateway-to-prosperity) — `en`, 2,231 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
14. [https://mapleblock.capital/blog/taiko-revolutionizing-ethereum-scaling-with-zk-rollups](https://mapleblock.capital/blog/taiko-revolutionizing-ethereum-scaling-with-zk-rollups) — `en`, 1,932 tokens, 2 env hits — keywords: `environment`×1, `preserving`×1
15. [https://mapleblock.capital/blog/liveart-the-next-gen-art-market](https://mapleblock.capital/blog/liveart-the-next-gen-art-market) — `en`, 2,626 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 8
- `erode` × 3
- `environments` × 2
- `natural` × 2
- `watershed` × 1
- `preservation` × 1
- `energy` × 1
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
