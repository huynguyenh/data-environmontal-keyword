# Word Count Report: https://www.incrypt.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,986
- **env_word_count:** 2
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://incrypt.co/](https://incrypt.co/)

## Sources cited (pages crawled)

1. [https://incrypt.co/](https://incrypt.co/) — `en`, 277 tokens, 0 env hits
2. [https://incrypt.co/portfolio](https://incrypt.co/portfolio) — `en`, 448 tokens, 0 env hits
3. [https://incrypt.co/incryptblrapril](https://incrypt.co/incryptblrapril) — `en`, 274 tokens, 0 env hits
4. [https://incrypt.co/media-resources](https://incrypt.co/media-resources) — `en`, 138 tokens, 0 env hits
5. [https://incrypt.co/press](https://incrypt.co/press) — `en`, 4,094 tokens, 0 env hits
6. [https://incrypt.co/policy](https://incrypt.co/policy) — `en`, 268 tokens, 0 env hits
7. [https://incrypt.co/blog](https://incrypt.co/blog) — `en`, 143 tokens, 0 env hits
8. [https://incrypt.co/incrypt](https://incrypt.co/incrypt) — `en`, 504 tokens, 0 env hits
9. [https://incrypt.co/post/investments-in-asset-based-products](https://incrypt.co/post/investments-in-asset-based-products) — `en`, 596 tokens, 0 env hits
10. [https://incrypt.co/post/rolling-out-and-staging-features-in-a-blockchain-world-1](https://incrypt.co/post/rolling-out-and-staging-features-in-a-blockchain-world-1) — `en`, 745 tokens, 0 env hits
11. [https://incrypt.co/post/microfinance-loan-recovery-on-the-blockchain-1](https://incrypt.co/post/microfinance-loan-recovery-on-the-blockchain-1) — `en`, 944 tokens, 0 env hits
12. [https://incrypt.co/post/lightning-protocol-the-raiden-network-a-beginner-s-guide-1](https://incrypt.co/post/lightning-protocol-the-raiden-network-a-beginner-s-guide-1) — `en`, 1,940 tokens, 0 env hits
13. [https://incrypt.co/post/the-new-world-of-icos-and-implications-for-vc-1](https://incrypt.co/post/the-new-world-of-icos-and-implications-for-vc-1) — `en`, 3,687 tokens, 2 env hits — keywords: `sustainable`×2
14. [https://incrypt.co/post/springrole-manifesto-the-future-of-hiring](https://incrypt.co/post/springrole-manifesto-the-future-of-hiring) — `en`, 1,317 tokens, 0 env hits
15. [https://incrypt.co/post/why-blockchain-can-stop-property-fraud-1](https://incrypt.co/post/why-blockchain-can-stop-property-fraud-1) — `en`, 1,611 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2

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
