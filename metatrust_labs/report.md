# Word Count Report: https://www.metatrust.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,833
- **env_word_count:** 17
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://metatrust.io/](https://metatrust.io/)

## Sources cited (pages crawled)

1. [https://metatrust.io/](https://metatrust.io/) — `en`, 813 tokens, 1 env hits — keywords: `environment`×1
2. [https://metatrust.io/about](https://metatrust.io/about) — `de`, 4 tokens, 0 env hits
3. [https://metatrust.io/service/auditing](https://metatrust.io/service/auditing) — `en`, 1,128 tokens, 1 env hits — keywords: `environment`×1
4. [https://metatrust.io/product/metascan](https://metatrust.io/product/metascan) — `en`, 1,308 tokens, 4 env hits — keywords: `environments`×2, `environment`×1, `natural`×1
5. [https://metatrust.io/blogs](https://metatrust.io/blogs) — `en`, 608 tokens, 0 env hits
6. [https://metatrust.io/newsroom](https://metatrust.io/newsroom) — `en`, 245 tokens, 0 env hits
7. [https://metatrust.io/publications](https://metatrust.io/publications) — `en`, 1,666 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
8. [https://metatrust.io/blogs/post/new-progress-in-blockchain-security-indepth-exploration-of-smart-contract-sast-technology](https://metatrust.io/blogs/post/new-progress-in-blockchain-security-indepth-exploration-of-smart-contract-sast-technology) — `en`, 1,577 tokens, 0 env hits
9. [https://metatrust.io/blogs/post/uniswap-v4-mainnet-preview-part-1-uniswap-v4-overview](https://metatrust.io/blogs/post/uniswap-v4-mainnet-preview-part-1-uniswap-v4-overview) — `en`, 992 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
10. [https://metatrust.io/blogs/post/those-solutions-on-scalability-in-btc-ecosystem-1-inscriptions-where-to-go](https://metatrust.io/blogs/post/those-solutions-on-scalability-in-btc-ecosystem-1-inscriptions-where-to-go) — `en`, 4,402 tokens, 4 env hits — keywords: `water`×3, `ecological`×1
11. [https://metatrust.io/newsroom/post/metascore-11-enhanced-features-for-smarter-security-assessment](https://metatrust.io/newsroom/post/metascore-11-enhanced-features-for-smarter-security-assessment) — `en`, 592 tokens, 1 env hits — keywords: `environment`×1
12. [https://metatrust.io/newsroom/post/metascores-exciting-new-features-elevating-crypto-asset-security](https://metatrust.io/newsroom/post/metascores-exciting-new-features-elevating-crypto-asset-security) — `en`, 781 tokens, 1 env hits — keywords: `environment`×1
13. [https://metatrust.io/newsroom/post/metascan-v17-supercharge-web3-security-with-aiboosted-new-features](https://metatrust.io/newsroom/post/metascan-v17-supercharge-web3-security-with-aiboosted-new-features) — `en`, 521 tokens, 1 env hits — keywords: `environment`×1
14. [https://metatrust.io/newsroom/post/metatrust-labs-x-shib-original-vision-drive-inclusion-and-ai-security-in-defi](https://metatrust.io/newsroom/post/metatrust-labs-x-shib-original-vision-drive-inclusion-and-ai-security-in-defi) — `en`, 588 tokens, 0 env hits
15. [https://metatrust.io/blogs/1](https://metatrust.io/blogs/1) — `en`, 608 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `environments` × 3
- `water` × 3
- `natural` × 1
- `sustainability` × 1
- `sustainable` × 1
- `ecological` × 1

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
