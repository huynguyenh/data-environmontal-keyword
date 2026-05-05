# Word Count Report: https://www.secondswap.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,097
- **env_word_count:** 6
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://secondswap.io/](https://secondswap.io/)

## Sources cited (pages crawled)

1. [https://secondswap.io/](https://secondswap.io/) — `en`, 678 tokens, 0 env hits
2. [https://secondswap.io/blog-secondswap](https://secondswap.io/blog-secondswap) — `en`, 186 tokens, 0 env hits
3. [https://secondswap.io/avalanche-season](https://secondswap.io/avalanche-season) — `en`, 262 tokens, 0 env hits
4. [https://secondswap.io/backups/old-home](https://secondswap.io/backups/old-home) — `?`, 0 tokens, 0 env hits
5. [https://secondswap.io/solana-season](https://secondswap.io/solana-season) — `en`, 232 tokens, 0 env hits
6. [https://secondswap.io/midnight](https://secondswap.io/midnight) — `en`, 214 tokens, 2 env hits — keywords: `environments`×1, `preserve`×1
7. [https://secondswap.io/blog-secondswap?d645dd5d_page=2](https://secondswap.io/blog-secondswap?d645dd5d_page=2) — `en`, 171 tokens, 1 env hits — keywords: `environment`×1
8. [https://secondswap.io/blog-secondswap?d645dd5d_page=1](https://secondswap.io/blog-secondswap?d645dd5d_page=1) — `en`, 186 tokens, 0 env hits
9. [https://secondswap.io/blog-secondswap?d645dd5d_page=3](https://secondswap.io/blog-secondswap?d645dd5d_page=3) — `en`, 71 tokens, 0 env hits
10. [https://secondswap.io/blog/secondswap-and-tokenops-partner-to-extend-token-lifecycle-into-secondary-liquidity](https://secondswap.io/blog/secondswap-and-tokenops-partner-to-extend-token-lifecycle-into-secondary-liquidity) — `en`, 809 tokens, 3 env hits — keywords: `preserving`×2, `emission`×1
11. [https://secondswap.io/blog-category/news](https://secondswap.io/blog-category/news) — `en`, 94 tokens, 0 env hits
12. [https://secondswap.io/blog-category/campaigns](https://secondswap.io/blog-category/campaigns) — `en`, 45 tokens, 0 env hits
13. [https://secondswap.io/blog-category/articles](https://secondswap.io/blog-category/articles) — `en`, 75 tokens, 0 env hits
14. [https://secondswap.io/blog-category/resources](https://secondswap.io/blog-category/resources) — `en`, 34 tokens, 0 env hits
15. [https://secondswap.io/blog-category/news?980efcad_page=2](https://secondswap.io/blog-category/news?980efcad_page=2) — `en`, 40 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserving` × 2
- `environments` × 1
- `preserve` × 1
- `environment` × 1
- `emission` × 1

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
