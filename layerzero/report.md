# Word Count Report: https://www.layerzero.network

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,389
- **env_word_count:** 19
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://layerzero.network/](https://layerzero.network/)

## Sources cited (pages crawled)

1. [https://layerzero.network/](https://layerzero.network/) — `en`, 395 tokens, 0 env hits
2. [https://layerzero.network/about](https://layerzero.network/about) — `en`, 153 tokens, 0 env hits
3. [https://layerzero.network/interop](https://layerzero.network/interop) — `en`, 2,293 tokens, 0 env hits
4. [https://layerzero.network/zero](https://layerzero.network/zero) — `en`, 2,621 tokens, 1 env hits — keywords: `environment`×1
5. [https://layerzero.network/blog](https://layerzero.network/blog) — `en`, 424 tokens, 0 env hits
6. [https://layerzero.network/subscribe](https://layerzero.network/subscribe) — `en`, 24 tokens, 0 env hits
7. [https://layerzero.network/blog/kelpdao-incident-statement](https://layerzero.network/blog/kelpdao-incident-statement) — `en`, 1,105 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
8. [https://layerzero.network/blog/korda-tokenizes-gold-with-layerzero](https://layerzero.network/blog/korda-tokenizes-gold-with-layerzero) — `en`, 698 tokens, 1 env hits — keywords: `environments`×1
9. [https://layerzero.network/blog/worldpay-payments-dvn-now-live](https://layerzero.network/blog/worldpay-payments-dvn-now-live) — `en`, 442 tokens, 0 env hits
10. [https://layerzero.network/blog/canton-network-goes-live](https://layerzero.network/blog/canton-network-goes-live) — `en`, 504 tokens, 0 env hits
11. [https://layerzero.network/blog/layerzero-centrifuge](https://layerzero.network/blog/layerzero-centrifuge) — `en`, 603 tokens, 4 env hits — keywords: `environments`×3, `preserving`×1
12. [https://layerzero.network/blog/better-money-technology-for-fx](https://layerzero.network/blog/better-money-technology-for-fx) — `en`, 1,928 tokens, 4 env hits — keywords: `environment`×2, `carbon`×1, `environments`×1
13. [https://layerzero.network/blog/thetradfidebate](https://layerzero.network/blog/thetradfidebate) — `en`, 1,076 tokens, 0 env hits
14. [https://layerzero.network/blog/zero-technical-positioning-paper](https://layerzero.network/blog/zero-technical-positioning-paper) — `en`, 2,555 tokens, 3 env hits — keywords: `preserving`×2, `preserve`×1
15. [https://layerzero.network/blog/zero-the-decentralized-multi-core-world-computer](https://layerzero.network/blog/zero-the-decentralized-multi-core-world-computer) — `en`, 3,568 tokens, 4 env hits — keywords: `wasting`×2, `environment`×1, `waste`×1

## Env-word breakdown (matched, in original language)

- `environments` × 6
- `environment` × 5
- `preserving` × 3
- `wasting` × 2
- `carbon` × 1
- `preserve` × 1
- `waste` × 1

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
