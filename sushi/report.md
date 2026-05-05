# Word Count Report: https://www.sushi.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,302
- **env_word_count:** 2
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://sushi.com/ethereum/swap](https://sushi.com/ethereum/swap)

## Sources cited (pages crawled)

1. [https://sushi.com/ethereum/swap](https://sushi.com/ethereum/swap) — `sw`, 2 tokens, 0 env hits
2. [https://sushi.com/academy/impacts-of-behavioral-biases](https://sushi.com/academy/impacts-of-behavioral-biases) — `en`, 621 tokens, 0 env hits
3. [https://sushi.com/academy/what-is-slippage-price-impact](https://sushi.com/academy/what-is-slippage-price-impact) — `en`, 532 tokens, 0 env hits
4. [https://sushi.com/academy/miso-v2-permissionless-multi-chain-launchpad](https://sushi.com/academy/miso-v2-permissionless-multi-chain-launchpad) — `en`, 1,211 tokens, 0 env hits
5. [https://sushi.com/academy/trident-pool-1-constant-product-pool](https://sushi.com/academy/trident-pool-1-constant-product-pool) — `en`, 937 tokens, 1 env hits — keywords: `environments`×1
6. [https://sushi.com/academy](https://sushi.com/academy) — `en`, 261 tokens, 0 env hits
7. [https://sushi.com/academy/explore](https://sushi.com/academy/explore) — `en`, 43 tokens, 0 env hits
8. [https://sushi.com/academy/removing-from-the-block-explorer-trident](https://sushi.com/academy/removing-from-the-block-explorer-trident) — `en`, 1,304 tokens, 0 env hits
9. [https://sushi.com/academy/tutorial-limit-order-dca](https://sushi.com/academy/tutorial-limit-order-dca) — `en`, 604 tokens, 0 env hits
10. [https://sushi.com/academy/tutorial-smart-pools-2](https://sushi.com/academy/tutorial-smart-pools-2) — `en`, 314 tokens, 0 env hits
11. [https://sushi.com/academy/skale-tutorial](https://sushi.com/academy/skale-tutorial) — `en`, 979 tokens, 0 env hits
12. [https://sushi.com/academy/understanding-route-processors-in-dexs](https://sushi.com/academy/understanding-route-processors-in-dexs) — `en`, 598 tokens, 0 env hits
13. [https://sushi.com/academy/what-are-honeypots](https://sushi.com/academy/what-are-honeypots) — `en`, 616 tokens, 1 env hits — keywords: `environment`×1
14. [https://sushi.com/academy/how-to-v3](https://sushi.com/academy/how-to-v3) — `en`, 1,588 tokens, 0 env hits
15. [https://sushi.com/academy/tutorial-swap-lp-frax-assets-on-scroll](https://sushi.com/academy/tutorial-swap-lp-frax-assets-on-scroll) — `en`, 692 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 1
- `environment` × 1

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
