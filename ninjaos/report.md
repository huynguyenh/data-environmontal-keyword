# Word Count Report: https://www.ninjaos.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,752
- **env_word_count:** 6
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://ninjaos.com/](https://ninjaos.com/)

## Sources cited (pages crawled)

1. [https://ninjaos.com/](https://ninjaos.com/) — `en`, 1,992 tokens, 0 env hits
2. [https://ninjaos.com/all-you-need-to-know-about-online-ordering-system](https://ninjaos.com/all-you-need-to-know-about-online-ordering-system) — `en`, 762 tokens, 0 env hits
3. [https://ninjaos.com/5-food-delivery-app-trends-you-need-to-know-about-right-now](https://ninjaos.com/5-food-delivery-app-trends-you-need-to-know-about-right-now) — `en`, 697 tokens, 0 env hits
4. [https://ninjaos.com/impact-of-online-food-delivery-websites-on-businesses](https://ninjaos.com/impact-of-online-food-delivery-websites-on-businesses) — `en`, 688 tokens, 1 env hits — keywords: `waste`×1
5. [https://ninjaos.com/what-you-need-to-know-about-the-most-popular-food-delivery-apps](https://ninjaos.com/what-you-need-to-know-about-the-most-popular-food-delivery-apps) — `en`, 734 tokens, 0 env hits
6. [https://ninjaos.com/about-us](https://ninjaos.com/about-us) — `en`, 613 tokens, 0 env hits
7. [https://ninjaos.com/features](https://ninjaos.com/features) — `en`, 1,099 tokens, 3 env hits — keywords: `wasted`×3
8. [https://ninjaos.com/referandearnprogram](https://ninjaos.com/referandearnprogram) — `en`, 154 tokens, 0 env hits
9. [https://ninjaos.com/ninjaos-mobile-app-deck](https://ninjaos.com/ninjaos-mobile-app-deck) — `en`, 134 tokens, 0 env hits
10. [https://ninjaos.com/online-ordering-delivery-system-for-restaurants](https://ninjaos.com/online-ordering-delivery-system-for-restaurants) — `en`, 547 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://ninjaos.com/mobile-kiosk](https://ninjaos.com/mobile-kiosk) — `en`, 184 tokens, 0 env hits
12. [https://ninjaos.com/getstarted](https://ninjaos.com/getstarted) — `en`, 127 tokens, 0 env hits
13. [https://ninjaos.com/ninjamarketplace-deck](https://ninjaos.com/ninjamarketplace-deck) — `en`, 134 tokens, 0 env hits
14. [https://ninjaos.com/online-ordering-takeaway-system-for-restaurants](https://ninjaos.com/online-ordering-takeaway-system-for-restaurants) — `en`, 469 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://ninjaos.com/ninjaos-terms-of-use](https://ninjaos.com/ninjaos-terms-of-use) — `en`, 4,418 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `wasted` × 3
- `sustainable` × 2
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
