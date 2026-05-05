# Word Count Report: https://www.caterspot.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 7,714
- **env_word_count:** 6
- **env_orientation_raw:** 0.08%

## Sources cited (pages crawled)

1. [https://caterspot.sg/](https://caterspot.sg/) — `en`, 2,424 tokens, 1 env hits — keywords: `wastage`×1
2. [https://caterspot.sg/caterers?minimum_order_values=100_or_less](https://caterspot.sg/caterers?minimum_order_values=100_or_less) — `en`, 329 tokens, 0 env hits
3. [https://caterspot.sg/caterers?minimum_order_values=200_or_less](https://caterspot.sg/caterers?minimum_order_values=200_or_less) — `en`, 329 tokens, 0 env hits
4. [https://caterspot.sg/caterers?minimum_order_values=300_or_less](https://caterspot.sg/caterers?minimum_order_values=300_or_less) — `en`, 329 tokens, 0 env hits
5. [https://caterspot.sg/caterers?minimum_order_values=400_or_less](https://caterspot.sg/caterers?minimum_order_values=400_or_less) — `en`, 329 tokens, 0 env hits
6. [https://caterspot.sg/caterers?minimum_order_values=500_or_less](https://caterspot.sg/caterers?minimum_order_values=500_or_less) — `en`, 329 tokens, 0 env hits
7. [https://caterspot.sg/p/corporate-pantry-services](https://caterspot.sg/p/corporate-pantry-services) — `en`, 734 tokens, 1 env hits — keywords: `wastage`×1
8. [https://caterspot.sg/caterers?catering_partner_types=restaurant_with_catering%2Ccatering_company](https://caterspot.sg/caterers?catering_partner_types=restaurant_with_catering%2Ccatering_company) — `en`, 334 tokens, 0 env hits
9. [https://caterspot.sg/caterers/poke-theory](https://caterspot.sg/caterers/poke-theory) — `?`, 0 tokens, 0 env hits
10. [https://caterspot.sg/pantry-suppliers?food_attributes=drinks](https://caterspot.sg/pantry-suppliers?food_attributes=drinks) — `en`, 374 tokens, 0 env hits
11. [https://caterspot.sg/l/bento-packed-meal](https://caterspot.sg/l/bento-packed-meal) — `en`, 1,235 tokens, 3 env hits — keywords: `environments`×2, `eco-friendly`×1
12. [https://caterspot.sg/caterers/the-coconut-club](https://caterspot.sg/caterers/the-coconut-club) — `?`, 0 tokens, 0 env hits
13. [https://caterspot.sg/caterers/orange-clove-catering](https://caterspot.sg/caterers/orange-clove-catering) — `?`, 0 tokens, 0 env hits
14. [https://caterspot.sg/l/asian-food-catering](https://caterspot.sg/l/asian-food-catering) — `en`, 968 tokens, 1 env hits — keywords: `environment`×1
15. [https://caterspot.sg/l/indian-food-catering](https://caterspot.sg/l/indian-food-catering) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `wastage` × 2
- `environments` × 2
- `eco-friendly` × 1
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
