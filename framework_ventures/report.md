# Word Count Report: https://www.framework.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,605
- **env_word_count:** 5
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://framework.ventures/](https://framework.ventures/)

## Sources cited (pages crawled)

1. [https://framework.ventures/](https://framework.ventures/) — `en`, 104 tokens, 0 env hits
2. [https://framework.ventures/about-us](https://framework.ventures/about-us) — `en`, 154 tokens, 0 env hits
3. [https://framework.ventures/writings/stablecoin-company-plasma-raises-24-million-from-framework-ventures-to-launch-its-own-blockchain](https://framework.ventures/writings/stablecoin-company-plasma-raises-24-million-from-framework-ventures-to-launch-its-own-blockchain) — `en`, 32 tokens, 0 env hits
4. [https://framework.ventures/writings/framework-ventures-launches-400-million-defi-fund](https://framework.ventures/writings/framework-ventures-launches-400-million-defi-fund) — `de`, 18 tokens, 0 env hits
5. [https://framework.ventures/writings/big-focus-of-crypto-vc-investments-is-tokenization-framework-ventures-co-founder](https://framework.ventures/writings/big-focus-of-crypto-vc-investments-is-tokenization-framework-ventures-co-founder) — `en`, 26 tokens, 0 env hits
6. [https://framework.ventures/team](https://framework.ventures/team) — `en`, 1,446 tokens, 4 env hits — keywords: `energy`×4
7. [https://framework.ventures/press](https://framework.ventures/press) — `en`, 179 tokens, 1 env hits — keywords: `solar`×1
8. [https://framework.ventures/disclosures](https://framework.ventures/disclosures) — `en`, 764 tokens, 0 env hits
9. [https://framework.ventures/investments](https://framework.ventures/investments) — `en`, 414 tokens, 0 env hits
10. [https://framework.ventures/portfolio](https://framework.ventures/portfolio) — `en`, 286 tokens, 0 env hits
11. [https://framework.ventures/writings/public-blockchain-investors-behind-chainlink-and-synthetix-raise-8-million-for-startup-crypto-technology-laboratory](https://framework.ventures/writings/public-blockchain-investors-behind-chainlink-and-synthetix-raise-8-million-for-startup-crypto-technology-laboratory) — `en`, 34 tokens, 0 env hits
12. [https://framework.ventures/writings](https://framework.ventures/writings) — `en`, 139 tokens, 0 env hits
13. [https://framework.ventures/writings/announcing-framework-tent-a-token-gated-knowledge-base-for-the-framework-platform](https://framework.ventures/writings/announcing-framework-tent-a-token-gated-knowledge-base-for-the-framework-platform) — `en`, 1,311 tokens, 0 env hits
14. [https://framework.ventures/writings/balance-sheet-as-a-business-model-a-framework-for-understanding-synthetic-asset-platforms](https://framework.ventures/writings/balance-sheet-as-a-business-model-a-framework-for-understanding-synthetic-asset-platforms) — `en`, 1,680 tokens, 0 env hits
15. [https://framework.ventures/writings/crypto-venture-firms-challenge-the-khaki-sweater-vest-crowd](https://framework.ventures/writings/crypto-venture-firms-challenge-the-khaki-sweater-vest-crowd) — `en`, 18 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `solar` × 1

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
