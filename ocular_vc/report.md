# Word Count Report: https://www.ocular.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 28,795
- **env_word_count:** 20
- **env_orientation_raw:** 0.07%

## Sources cited (pages crawled)

1. [https://ocular.vc/](https://ocular.vc/) — `en`, 1,880 tokens, 0 env hits
2. [https://ocular.vc/focal-point/zkapps-101-an-overview-and-outlook-of-the-zkapps-landscape](https://ocular.vc/focal-point/zkapps-101-an-overview-and-outlook-of-the-zkapps-landscape) — `en`, 154 tokens, 0 env hits
3. [https://ocular.vc/focal-point/challenges-facing-web3-cybersecurity](https://ocular.vc/focal-point/challenges-facing-web3-cybersecurity) — `en`, 550 tokens, 0 env hits
4. [https://ocular.vc/focal-point/a-dive-into-the-world-of-nfts-part-1](https://ocular.vc/focal-point/a-dive-into-the-world-of-nfts-part-1) — `en`, 2,841 tokens, 0 env hits
5. [https://ocular.vc/focal-point/the-convergence-of-artificial-intelligence-and-web3](https://ocular.vc/focal-point/the-convergence-of-artificial-intelligence-and-web3) — `en`, 160 tokens, 0 env hits
6. [https://ocular.vc/focal-point/crypto-options-challenges-and-opportunities-for-startups](https://ocular.vc/focal-point/crypto-options-challenges-and-opportunities-for-startups) — `en`, 671 tokens, 0 env hits
7. [https://ocular.vc/focal-point/techcrunch-in-southeast-asia-a-booming-crypto-scene](https://ocular.vc/focal-point/techcrunch-in-southeast-asia-a-booming-crypto-scene) — `en`, 937 tokens, 0 env hits
8. [https://ocular.vc/focal-point/understanding-solana](https://ocular.vc/focal-point/understanding-solana) — `en`, 2,348 tokens, 4 env hits — keywords: `solarians`×2, `energy`×1, `solarian`×1
9. [https://ocular.vc/focal-point/blockchain-data-foundation-and-frontiers](https://ocular.vc/focal-point/blockchain-data-foundation-and-frontiers) — `en`, 2,954 tokens, 3 env hits — keywords: `preserve`×1, `sustainability`×1, `preserving`×1
10. [https://ocular.vc/focal-point/defi-cover-an-emerging-sector-to-watch](https://ocular.vc/focal-point/defi-cover-an-emerging-sector-to-watch) — `en`, 247 tokens, 0 env hits
11. [https://ocular.vc/focal-point/understanding-polygon](https://ocular.vc/focal-point/understanding-polygon) — `en`, 3,469 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://ocular.vc/focal-point/data-stack-part2](https://ocular.vc/focal-point/data-stack-part2) — `en`, 3,769 tokens, 10 env hits — keywords: `environments`×5, `preserving`×2, `sustainability`×2, `preservation`×1
13. [https://ocular.vc/focal-point/deep-dive-into-defi-part-2](https://ocular.vc/focal-point/deep-dive-into-defi-part-2) — `en`, 4,979 tokens, 2 env hits — keywords: `environment`×2
14. [https://ocular.vc/focal-point/the-global-crypto-regulatory-landscape](https://ocular.vc/focal-point/the-global-crypto-regulatory-landscape) — `en`, 199 tokens, 0 env hits
15. [https://ocular.vc/focal-point](https://ocular.vc/focal-point) — `en`, 3,637 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 5
- `sustainability` × 4
- `preserving` × 3
- `solarians` × 2
- `environment` × 2
- `energy` × 1
- `solarian` × 1
- `preserve` × 1
- `preservation` × 1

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
