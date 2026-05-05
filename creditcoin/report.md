# Word Count Report: https://www.creditcoin.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,756
- **env_word_count:** 13
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://creditcoin.org/](https://creditcoin.org/)

## Sources cited (pages crawled)

1. [https://creditcoin.org/](https://creditcoin.org/) — `unknown`, 0 tokens, 0 env hits
2. [https://creditcoin.org/Build](https://creditcoin.org/Build) — `unknown`, 0 tokens, 0 env hits
3. [https://creditcoin.org/Learn](https://creditcoin.org/Learn) — `unknown`, 0 tokens, 0 env hits
4. [https://creditcoin.org/Ecosystem](https://creditcoin.org/Ecosystem) — `unknown`, 0 tokens, 0 env hits
5. [https://creditcoin.org/Community](https://creditcoin.org/Community) — `unknown`, 0 tokens, 0 env hits
6. [https://creditcoin.org/Apps](https://creditcoin.org/Apps) — `unknown`, 0 tokens, 0 env hits
7. [https://creditcoin.org/Credit-wallet](https://creditcoin.org/Credit-wallet) — `unknown`, 0 tokens, 0 env hits
8. [https://creditcoin.org/CEIP](https://creditcoin.org/CEIP) — `unknown`, 0 tokens, 0 env hits
9. [https://creditcoin.org/blog](https://creditcoin.org/blog) — `en`, 1,216 tokens, 3 env hits — keywords: `natural`×2, `energy`×1
10. [https://creditcoin.org/SwapCTC](https://creditcoin.org/SwapCTC) — `unknown`, 0 tokens, 0 env hits
11. [https://creditcoin.org/blog/ctc-staking-url-update](https://creditcoin.org/blog/ctc-staking-url-update) — `en`, 402 tokens, 2 env hits — keywords: `natural`×2
12. [https://creditcoin.org/blog/usc-testnet-v2](https://creditcoin.org/blog/usc-testnet-v2) — `en`, 1,248 tokens, 3 env hits — keywords: `natural`×2, `environments`×1
13. [https://creditcoin.org/blog/credit-wallet-giveaway](https://creditcoin.org/blog/credit-wallet-giveaway) — `en`, 761 tokens, 2 env hits — keywords: `natural`×2
14. [https://creditcoin.org/blog/the-next-generation-universal-smart-contracts-are-coming](https://creditcoin.org/blog/the-next-generation-universal-smart-contracts-are-coming) — `en`, 499 tokens, 2 env hits — keywords: `natural`×2
15. [https://creditcoin.org/blog/buidl-ctc-hackathon](https://creditcoin.org/blog/buidl-ctc-hackathon) — `en`, 630 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `natural` × 11
- `energy` × 1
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
