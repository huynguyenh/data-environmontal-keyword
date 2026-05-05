# Word Count Report: https://www.pulsar.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,332
- **env_word_count:** 3
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://pulsar.com/](https://pulsar.com/)

## Sources cited (pages crawled)

1. [https://pulsar.com/](https://pulsar.com/) — `en`, 416 tokens, 0 env hits
2. [https://pulsar.com/about-us](https://pulsar.com/about-us) — `en`, 654 tokens, 1 env hits — keywords: `environment`×1
3. [https://pulsar.com/news-and-events/pulsar-speaks-at-hk-web3-festival-2024-insights-on-digital-asset-trading-and-long-term-partnerships](https://pulsar.com/news-and-events/pulsar-speaks-at-hk-web3-festival-2024-insights-on-digital-asset-trading-and-long-term-partnerships) — `en`, 379 tokens, 0 env hits
4. [https://pulsar.com/our-business](https://pulsar.com/our-business) — `en`, 257 tokens, 0 env hits
5. [https://pulsar.com/news-and-events](https://pulsar.com/news-and-events) — `en`, 209 tokens, 0 env hits
6. [https://pulsar.com/our-business/pulsar-ventures](https://pulsar.com/our-business/pulsar-ventures) — `en`, 578 tokens, 0 env hits
7. [https://pulsar.com/our-business/market-making-proprietary-trading](https://pulsar.com/our-business/market-making-proprietary-trading) — `en`, 433 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://pulsar.com/news-and-events/pulsar-ventures-backs-bitwaves-vision-in-series-a-funding-round](https://pulsar.com/news-and-events/pulsar-ventures-backs-bitwaves-vision-in-series-a-funding-round) — `en`, 360 tokens, 0 env hits
9. [https://pulsar.com/news-and-events/pulsar-ventures-invests-in-bitquery-to-support-the-blockchain-data-infrastructure-development](https://pulsar.com/news-and-events/pulsar-ventures-invests-in-bitquery-to-support-the-blockchain-data-infrastructure-development) — `en`, 186 tokens, 0 env hits
10. [https://pulsar.com/news-and-events/pulsar-joins-roundtable-discussion-on-token-listings-outlook](https://pulsar.com/news-and-events/pulsar-joins-roundtable-discussion-on-token-listings-outlook) — `en`, 337 tokens, 0 env hits
11. [https://pulsar.com/news-and-events/connecting-with-future-talent-graduates-recruitment-at-hkust](https://pulsar.com/news-and-events/connecting-with-future-talent-graduates-recruitment-at-hkust) — `en`, 358 tokens, 0 env hits
12. [https://pulsar.com/news-and-events/pulsar-shares-insights-on-the-evolution-of-derivative-markets-at-hk-web3-festival-2023](https://pulsar.com/news-and-events/pulsar-shares-insights-on-the-evolution-of-derivative-markets-at-hk-web3-festival-2023) — `en`, 332 tokens, 0 env hits
13. [https://pulsar.com/news-and-events/pulsar-co-hosts-an-inspiring-fireside-chat-on-opportunities-in-digital-finance](https://pulsar.com/news-and-events/pulsar-co-hosts-an-inspiring-fireside-chat-on-opportunities-in-digital-finance) — `en`, 349 tokens, 1 env hits — keywords: `energy`×1
14. [https://pulsar.com/news-and-events/pulsar-ventures-invests-in-intuition](https://pulsar.com/news-and-events/pulsar-ventures-invests-in-intuition) — `en`, 240 tokens, 0 env hits
15. [https://pulsar.com/news-and-events/pulsar-ventures-invests-in-pendle-finance](https://pulsar.com/news-and-events/pulsar-ventures-invests-in-pendle-finance) — `en`, 244 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1
- `sustainable` × 1
- `energy` × 1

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
