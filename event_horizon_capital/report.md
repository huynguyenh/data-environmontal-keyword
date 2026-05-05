# Word Count Report: https://www.eh.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,101
- **env_word_count:** 13
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://eh.capital/](https://eh.capital/)

## Sources cited (pages crawled)

1. [https://eh.capital/](https://eh.capital/) — `en`, 426 tokens, 0 env hits
2. [https://eh.capital/about](https://eh.capital/about) — `en`, 213 tokens, 0 env hits
3. [https://eh.capital/post/newsletter-bitcoin-etfs-a-new-era-for-cryptocurrency-investments-and-its-impact](https://eh.capital/post/newsletter-bitcoin-etfs-a-new-era-for-cryptocurrency-investments-and-its-impact) — `en`, 2,422 tokens, 1 env hits — keywords: `environment`×1
4. [https://eh.capital/post/unlocking-the-potential-understanding-the-impact-of-ethereum-etfs-on-investor-sentiment](https://eh.capital/post/unlocking-the-potential-understanding-the-impact-of-ethereum-etfs-on-investor-sentiment) — `en`, 1,654 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://eh.capital/post/unveiling-the-power-of-proprietary-technology-in-manager-selection](https://eh.capital/post/unveiling-the-power-of-proprietary-technology-in-manager-selection) — `en`, 346 tokens, 0 env hits
6. [https://eh.capital/post/experienced-managers-driving-superior-investment-outcomes](https://eh.capital/post/experienced-managers-driving-superior-investment-outcomes) — `en`, 386 tokens, 1 env hits — keywords: `environment`×1
7. [https://eh.capital/post/real-time-active-management-navigating-the-dynamic-investment-landscape](https://eh.capital/post/real-time-active-management-navigating-the-dynamic-investment-landscape) — `en`, 221 tokens, 0 env hits
8. [https://eh.capital/blog](https://eh.capital/blog) — `en`, 1,237 tokens, 0 env hits
9. [https://eh.capital/events](https://eh.capital/events) — `en`, 215 tokens, 0 env hits
10. [https://eh.capital/team](https://eh.capital/team) — `en`, 114 tokens, 0 env hits
11. [https://eh.capital/post/unlocking-the-path-to-exceptional-funds-your-gateway-to-standout-investments](https://eh.capital/post/unlocking-the-path-to-exceptional-funds-your-gateway-to-standout-investments) — `en`, 477 tokens, 0 env hits
12. [https://eh.capital/accredited-investor-quiz](https://eh.capital/accredited-investor-quiz) — `en`, 47 tokens, 0 env hits
13. [https://eh.capital/fund](https://eh.capital/fund) — `en`, 427 tokens, 0 env hits
14. [https://eh.capital/post/the-nebula-fund-unleashing-the-power-of-blockchain-and-web3-with-active-management](https://eh.capital/post/the-nebula-fund-unleashing-the-power-of-blockchain-and-web3-with-active-management) — `en`, 365 tokens, 0 env hits
15. [https://eh.capital/post/newsletter-april-the-investor-s-guide-to-zero-knowledge-proofs-and-blockchain-scaling-solutions](https://eh.capital/post/newsletter-april-the-investor-s-guide-to-zero-knowledge-proofs-and-blockchain-scaling-solutions) — `en`, 4,551 tokens, 10 env hits — keywords: `environment`×7, `energy`×1, `sustainable`×1, `environments`×1

## Env-word breakdown (matched, in original language)

- `environment` × 9
- `sustainability` × 1
- `energy` × 1
- `sustainable` × 1
- `environments` × 1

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
