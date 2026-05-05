# Word Count Report: https://www.falconx.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,922
- **env_word_count:** 11
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://falconx.io/](https://falconx.io/)

## Sources cited (pages crawled)

1. [https://falconx.io/](https://falconx.io/) — `en`, 358 tokens, 0 env hits
2. [https://falconx.io/about-us](https://falconx.io/about-us) — `en`, 511 tokens, 0 env hits
3. [https://falconx.io/about-us/ceo](https://falconx.io/about-us/ceo) — `en`, 297 tokens, 0 env hits
4. [https://falconx.io/newsroom/bitcoin-nears-100k-what-liquidity-trends-tell-us-about-the-rallys-continuation](https://falconx.io/newsroom/bitcoin-nears-100k-what-liquidity-trends-tell-us-about-the-rallys-continuation) — `en`, 1,598 tokens, 0 env hits
5. [https://falconx.io/newsroom/fed-loosens-up-initial-thoughts-on-crypto-cycles-and-interest-rate-environments](https://falconx.io/newsroom/fed-loosens-up-initial-thoughts-on-crypto-cycles-and-interest-rate-environments) — `en`, 1,383 tokens, 6 env hits — keywords: `environments`×3, `environment`×3
6. [https://falconx.io/newsroom/the-impact-of-2024-presidential-election-odds-on-crypto-prices-an-initial-exploration](https://falconx.io/newsroom/the-impact-of-2024-presidential-election-odds-on-crypto-prices-an-initial-exploration) — `en`, 1,868 tokens, 1 env hits — keywords: `environment`×1
7. [https://falconx.io/newsroom/what-can-spot-etf-flows-tell-us-about-the-trajectory-of-bitcoin-prices-a-preliminary-statistical-investigation](https://falconx.io/newsroom/what-can-spot-etf-flows-tell-us-about-the-trajectory-of-bitcoin-prices-a-preliminary-statistical-investigation) — `en`, 1,942 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
8. [https://falconx.io/newsroom/what-eths-relative-liquidity-dynamics-tell-us-about-the-potential-price-impact-of-initial-etf-flows](https://falconx.io/newsroom/what-eths-relative-liquidity-dynamics-tell-us-about-the-potential-price-impact-of-initial-etf-flows) — `en`, 1,756 tokens, 2 env hits — keywords: `environment`×2
9. [https://falconx.io/services/custody](https://falconx.io/services/custody) — `en`, 422 tokens, 0 env hits
10. [https://falconx.io/services/electronic-options](https://falconx.io/services/electronic-options) — `en`, 285 tokens, 0 env hits
11. [https://falconx.io/services/trading](https://falconx.io/services/trading) — `en`, 694 tokens, 0 env hits
12. [https://falconx.io/services/financing](https://falconx.io/services/financing) — `en`, 658 tokens, 0 env hits
13. [https://falconx.io/services/direct-market-access](https://falconx.io/services/direct-market-access) — `en`, 577 tokens, 0 env hits
14. [https://falconx.io/services/etf](https://falconx.io/services/etf) — `en`, 514 tokens, 0 env hits
15. [https://falconx.io/newsroom](https://falconx.io/newsroom) — `en`, 59 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `environments` × 3
- `sustainable` × 1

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
