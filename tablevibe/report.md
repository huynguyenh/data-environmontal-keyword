# Word Count Report: https://www.tablevibe.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 4,489
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Sources cited (pages crawled)

1. [https://tablevibe.co/](https://tablevibe.co/) — `en`, 394 tokens, 0 env hits
2. [https://tablevibe.co/about-us](https://tablevibe.co/about-us) — `en`, 537 tokens, 0 env hits
3. [https://tablevibe.co/reviews](https://tablevibe.co/reviews) — `en`, 292 tokens, 0 env hits
4. [https://tablevibe.co/democall](https://tablevibe.co/democall) — `en`, 55 tokens, 0 env hits
5. [https://tablevibe.co/blog](https://tablevibe.co/blog) — `en`, 336 tokens, 0 env hits
6. [https://tablevibe.co/post/tablevibe-partners-with-uber-direct-to-offer-australian-restaurants-commission-free-ordering](https://tablevibe.co/post/tablevibe-partners-with-uber-direct-to-offer-australian-restaurants-commission-free-ordering) — `en`, 573 tokens, 0 env hits
7. [https://tablevibe.co/post/tablevibe-and-xendit-now-offer-filipino-restaurants-commission-free-online-ordering](https://tablevibe.co/post/tablevibe-and-xendit-now-offer-filipino-restaurants-commission-free-online-ordering) — `en`, 497 tokens, 0 env hits
8. [https://tablevibe.co/cloudkitchens-meet](https://tablevibe.co/cloudkitchens-meet) — `en`, 55 tokens, 0 env hits
9. [https://tablevibe.co/post/tablevibe-partners-with-gcash-to-bring-food-services-to-millions-of-customers-across-thousands-of-restaurants](https://tablevibe.co/post/tablevibe-partners-with-gcash-to-bring-food-services-to-millions-of-customers-across-thousands-of-restaurants) — `en`, 596 tokens, 0 env hits
10. [https://tablevibe.co/post/tablevibe-partners-with-delivery-platforms-restaurants-free-online-ordering](https://tablevibe.co/post/tablevibe-partners-with-delivery-platforms-restaurants-free-online-ordering) — `en`, 529 tokens, 0 env hits
11. [https://tablevibe.co/post/tablevibe-and-qr-code-generator-offer-restaurants-touchless-solutions-across-the-customer-lifecycle](https://tablevibe.co/post/tablevibe-and-qr-code-generator-offer-restaurants-touchless-solutions-across-the-customer-lifecycle) — `en`, 388 tokens, 1 env hits — keywords: `environmentally`×1
12. [https://tablevibe.co/meet](https://tablevibe.co/meet) — `en`, 55 tokens, 0 env hits
13. [https://tablevibe.co/demo](https://tablevibe.co/demo) — `es`, 5 tokens, 0 env hits
14. [https://tablevibe.co/pricing](https://tablevibe.co/pricing) — `?`, 0 tokens, 0 env hits
15. [https://tablevibe.co/post/dont-pick-the-wrong-direct-online-ordering-system-for-your-restaurant-read-this-first](https://tablevibe.co/post/dont-pick-the-wrong-direct-online-ordering-system-for-your-restaurant-read-this-first) — `en`, 177 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmentally` × 1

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
