# Word Count Report: https://www.cento.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,877
- **env_word_count:** 6
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://cento.vc/](https://cento.vc/)

## Sources cited (pages crawled)

1. [https://cento.vc/](https://cento.vc/) — `en`, 534 tokens, 0 env hits
2. [https://cento.vc/about-cento-ventures](https://cento.vc/about-cento-ventures) — `en`, 357 tokens, 0 env hits
3. [https://cento.vc/portfolio-company](https://cento.vc/portfolio-company) — `en`, 1,244 tokens, 2 env hits — keywords: `sustainable`×2
4. [https://cento.vc/team](https://cento.vc/team) — `en`, 76 tokens, 0 env hits
5. [https://cento.vc/portfolio-stories/our-investment-in-feedme-building-southeast-asias-next-generation-restaurant-operating-system](https://cento.vc/portfolio-stories/our-investment-in-feedme-building-southeast-asias-next-generation-restaurant-operating-system) — `en`, 935 tokens, 0 env hits
6. [https://cento.vc/news-insights](https://cento.vc/news-insights) — `en`, 905 tokens, 0 env hits
7. [https://cento.vc/portfolio-stories/baskit-offline-distribution-infrastructure](https://cento.vc/portfolio-stories/baskit-offline-distribution-infrastructure) — `en`, 979 tokens, 1 env hits — keywords: `natural`×1
8. [https://cento.vc/reports/southeast-asia-tech-investment-2024](https://cento.vc/reports/southeast-asia-tech-investment-2024) — `en`, 799 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://cento.vc/portfolio-stories/unearthing-a-digital-solution-doxas-quest-to-transform-business-financing](https://cento.vc/portfolio-stories/unearthing-a-digital-solution-doxas-quest-to-transform-business-financing) — `en`, 1,798 tokens, 0 env hits
10. [https://cento.vc/portfolio-stories/e-payment-solutions-might-have-more-market-share-than-visa-and-mastercard-qa-with-2c2p-founder](https://cento.vc/portfolio-stories/e-payment-solutions-might-have-more-market-share-than-visa-and-mastercard-qa-with-2c2p-founder) — `en`, 1,545 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://cento.vc/in-the-news/jirnexu-raises-11m-to-be-a-one-stop-shop-for-buying-insurance-and-financial-products](https://cento.vc/in-the-news/jirnexu-raises-11m-to-be-a-one-stop-shop-for-buying-insurance-and-financial-products) — `en`, 344 tokens, 0 env hits
12. [https://cento.vc/portfolio-stories/our-investment-in-crepass-converging-traditional-and-alternative-credit-scoring-solutions](https://cento.vc/portfolio-stories/our-investment-in-crepass-converging-traditional-and-alternative-credit-scoring-solutions) — `en`, 707 tokens, 1 env hits — keywords: `natural`×1
13. [https://cento.vc/portfolio-stories/our-investment-in-doxa-unlocking-new-growth-within-the-supply-chain-finance](https://cento.vc/portfolio-stories/our-investment-in-doxa-unlocking-new-growth-within-the-supply-chain-finance) — `en`, 873 tokens, 0 env hits
14. [https://cento.vc/reports/southeast-asia-tech-investment-h1-2023](https://cento.vc/reports/southeast-asia-tech-investment-h1-2023) — `en`, 966 tokens, 0 env hits
15. [https://cento.vc/reports/southeast-asia-tech-investment-2022](https://cento.vc/reports/southeast-asia-tech-investment-2022) — `en`, 815 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `natural` × 2
- `sustainability` × 1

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
