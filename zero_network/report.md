# Word Count Report: https://www.zero.network

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,258
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://zero.network/](https://zero.network/)

## Sources cited (pages crawled)

1. [https://zero.network/](https://zero.network/) — `en`, 129 tokens, 0 env hits
2. [https://zero.network/blog](https://zero.network/blog) — `en`, 234 tokens, 0 env hits
3. [https://zero.network/blog?363ee2d4_page=2](https://zero.network/blog?363ee2d4_page=2) — `en`, 151 tokens, 0 env hits
4. [https://zero.network/blog?363ee2d4_page=1](https://zero.network/blog?363ee2d4_page=1) — `en`, 234 tokens, 0 env hits
5. [https://zero.network/blog/what-to-do-on-zero-network-a-guide](https://zero.network/blog/what-to-do-on-zero-network-a-guide) — `en`, 892 tokens, 0 env hits
6. [https://zero.network/blog/how-to-provide-liquidity-on-zero-network](https://zero.network/blog/how-to-provide-liquidity-on-zero-network) — `en`, 892 tokens, 0 env hits
7. [https://zero.network/blog/onchain-dna-who-gets-free-transactions-on-zer-network](https://zero.network/blog/onchain-dna-who-gets-free-transactions-on-zer-network) — `en`, 664 tokens, 0 env hits
8. [https://zero.network/blog/how-to-bridge-to-zer-network](https://zero.network/blog/how-to-bridge-to-zer-network) — `en`, 636 tokens, 0 env hits
9. [https://zero.network/blog/zer-mainnet-welcome-to-a-world-without-gas-fees](https://zero.network/blog/zer-mainnet-welcome-to-a-world-without-gas-fees) — `en`, 141 tokens, 0 env hits
10. [https://zero.network/blog/building-on-zero-philand-for-onchain-identity-8bbe6](https://zero.network/blog/building-on-zero-philand-for-onchain-identity-8bbe6) — `en`, 689 tokens, 0 env hits
11. [https://zero.network/blog/building-on-zer-highlight-xyz-2de4e](https://zero.network/blog/building-on-zer-highlight-xyz-2de4e) — `en`, 904 tokens, 0 env hits
12. [https://zero.network/blog/building-on-zer-zerolend-f2a53](https://zero.network/blog/building-on-zer-zerolend-f2a53) — `en`, 678 tokens, 0 env hits
13. [https://zero.network/blog/l2-wallet-what-does-this-mean-for-builders-6f57a](https://zero.network/blog/l2-wallet-what-does-this-mean-for-builders-6f57a) — `en`, 1,124 tokens, 1 env hits — keywords: `natural`×1
14. [https://zero.network/blog/zer-potential-the-defi-experience-3c009](https://zero.network/blog/zer-potential-the-defi-experience-3c009) — `en`, 1,153 tokens, 0 env hits
15. [https://zero.network/blog/building-on-zer-pooltogether-a2f8a](https://zero.network/blog/building-on-zer-pooltogether-a2f8a) — `en`, 737 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 1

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
