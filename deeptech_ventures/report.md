# Word Count Report: https://www.deeptechventures.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 14,276
- **env_word_count:** 3
- **env_orientation_raw:** 0.02%

## Sources cited (pages crawled)

1. [https://deeptechventures.io/](https://deeptechventures.io/) — `en`, 426 tokens, 0 env hits
2. [https://deeptechventures.io/manifesto](https://deeptechventures.io/manifesto) — `en`, 441 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://deeptechventures.io/blog](https://deeptechventures.io/blog) — `en`, 464 tokens, 0 env hits
4. [https://deeptechventures.io/portfolio](https://deeptechventures.io/portfolio) — `en`, 188 tokens, 0 env hits
5. [https://deeptechventures.io/blog/nft-gaming](https://deeptechventures.io/blog/nft-gaming) — `en`, 1,333 tokens, 1 env hits — keywords: `environment`×1
6. [https://deeptechventures.io/blog/crypto-regulation](https://deeptechventures.io/blog/crypto-regulation) — `en`, 1,401 tokens, 0 env hits
7. [https://deeptechventures.io/blog/decentralized-storage-protocols-filecoin-and-arweave](https://deeptechventures.io/blog/decentralized-storage-protocols-filecoin-and-arweave) — `en`, 1,194 tokens, 0 env hits
8. [https://deeptechventures.io/blog/blockchain-interoperability-layer-zero](https://deeptechventures.io/blog/blockchain-interoperability-layer-zero) — `en`, 1,513 tokens, 1 env hits — keywords: `preserves`×1
9. [https://deeptechventures.io/blog/an-optimistic-outlook-ethereum-layer-2-scaling](https://deeptechventures.io/blog/an-optimistic-outlook-ethereum-layer-2-scaling) — `en`, 1,141 tokens, 0 env hits
10. [https://deeptechventures.io/blog/dao](https://deeptechventures.io/blog/dao) — `en`, 1,089 tokens, 0 env hits
11. [https://deeptechventures.io/blog/review-2022-and-why-web-3-0-is-here-to-stay](https://deeptechventures.io/blog/review-2022-and-why-web-3-0-is-here-to-stay) — `en`, 686 tokens, 0 env hits
12. [https://deeptechventures.io/blog/focus-topic-music-nf-ts](https://deeptechventures.io/blog/focus-topic-music-nf-ts) — `en`, 1,149 tokens, 0 env hits
13. [https://deeptechventures.io/blog/focus-topic-enterprise-blockchain](https://deeptechventures.io/blog/focus-topic-enterprise-blockchain) — `en`, 1,466 tokens, 0 env hits
14. [https://deeptechventures.io/blog/nft-collectibles-and-generative-art](https://deeptechventures.io/blog/nft-collectibles-and-generative-art) — `en`, 1,350 tokens, 0 env hits
15. [https://deeptechventures.io/blog/2](https://deeptechventures.io/blog/2) — `en`, 435 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `environment` × 1
- `preserves` × 1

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
