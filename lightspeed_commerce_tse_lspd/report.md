# Word Count Report: https://www.lightspeedhq.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, fr, nl, de, es, no (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,528
- **env_word_count:** 18
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://www.lightspeedhq.com/au/](https://www.lightspeedhq.com/au/)
- `fr` → [https://www.lightspeedhq.com/ch/](https://www.lightspeedhq.com/ch/)
- `nl` → [https://www.lightspeedhq.be/](https://www.lightspeedhq.be/)
- `de` → [https://www.lightspeedhq.com/ch-de/](https://www.lightspeedhq.com/ch-de/)
- `es` → [https://www.lightspeedhq.com/mx/](https://www.lightspeedhq.com/mx/)
- `no` → [https://www.lightspeedhq.no/](https://www.lightspeedhq.no/)

## Sources cited (pages crawled)

1. [https://lightspeedhq.com/](https://lightspeedhq.com/) — `en`, 845 tokens, 0 env hits
2. [https://lightspeedhq.com/about](https://lightspeedhq.com/about) — `en`, 267 tokens, 0 env hits
3. [https://lightspeedhq.com/sustainability](https://lightspeedhq.com/sustainability) — `en`, 376 tokens, 8 env hits — keywords: `environment`×3, `sustainability`×2, `environmental`×2, `carbon`×1
4. [https://lightspeedhq.com/uk/about](https://lightspeedhq.com/uk/about) — `en`, 267 tokens, 0 env hits
5. [https://lightspeedhq.com/au/about](https://lightspeedhq.com/au/about) — `en`, 222 tokens, 0 env hits
6. [https://lightspeedhq.com/pos/retail/B2B-wholesale-platform](https://lightspeedhq.com/pos/retail/B2B-wholesale-platform) — `en`, 822 tokens, 0 env hits
7. [https://lightspeedhq.com/pos/retail/features](https://lightspeedhq.com/pos/retail/features) — `en`, 1,873 tokens, 0 env hits
8. [https://lightspeedhq.com/pos/restaurant/quick-service-restaurant-pos](https://lightspeedhq.com/pos/restaurant/quick-service-restaurant-pos) — `en`, 1,685 tokens, 3 env hits — keywords: `waste`×2, `environments`×1
9. [https://lightspeedhq.com/pos/restaurant/features](https://lightspeedhq.com/pos/restaurant/features) — `en`, 1,103 tokens, 1 env hits — keywords: `environment`×1
10. [https://lightspeedhq.com/pos/retail/service-orders](https://lightspeedhq.com/pos/retail/service-orders) — `en`, 713 tokens, 0 env hits
11. [https://lightspeedhq.com/pos/retail/beauty-products-pos](https://lightspeedhq.com/pos/retail/beauty-products-pos) — `en`, 937 tokens, 0 env hits
12. [https://lightspeedhq.com/resources](https://lightspeedhq.com/resources) — `en`, 42 tokens, 0 env hits
13. [https://lightspeedhq.com/experts](https://lightspeedhq.com/experts) — `en`, 159 tokens, 0 env hits
14. [https://lightspeedhq.com/blog](https://lightspeedhq.com/blog) — `en`, 1,154 tokens, 6 env hits — keywords: `environment`×2, `sustainability`×2, `environments`×1, `sustainable`×1
15. [https://lightspeedhq.com/support](https://lightspeedhq.com/support) — `en`, 63 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `sustainability` × 4
- `environmental` × 2
- `environments` × 2
- `waste` × 2
- `carbon` × 1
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
