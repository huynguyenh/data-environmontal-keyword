# Word Count Report: https://www.runchise.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 9,018
- **env_word_count:** 10
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `id` → [https://runchise.com/](https://runchise.com/)

## Sources cited (pages crawled)

1. [https://runchise.com/](https://runchise.com/) — `id`, 1,816 tokens, 4 env hits — keywords: `waste`×4
2. [https://runchise.com/en/about-us](https://runchise.com/en/about-us) — `en`, 409 tokens, 0 env hits
3. [https://runchise.com/id/quick-service-restaurant](https://runchise.com/id/quick-service-restaurant) — `id`, 297 tokens, 0 env hits
4. [https://runchise.com/id/full-service-restaurant](https://runchise.com/id/full-service-restaurant) — `id`, 269 tokens, 0 env hits
5. [https://runchise.com/id/all-feature](https://runchise.com/id/all-feature) — `id`, 850 tokens, 1 env hits — keywords: `waste`×1
6. [https://runchise.com/id/service-kiosk](https://runchise.com/id/service-kiosk) — `id`, 343 tokens, 0 env hits
7. [https://runchise.com/id/cafe-and-bakery](https://runchise.com/id/cafe-and-bakery) — `id`, 194 tokens, 0 env hits
8. [https://runchise.com/id/franchise](https://runchise.com/id/franchise) — `id`, 289 tokens, 0 env hits
9. [https://runchise.com/id/tentang-runchise](https://runchise.com/id/tentang-runchise) — `id`, 447 tokens, 0 env hits
10. [https://runchise.com/id/kitchen-display](https://runchise.com/id/kitchen-display) — `id`, 239 tokens, 0 env hits
11. [https://runchise.com/id/qr-dinein](https://runchise.com/id/qr-dinein) — `id`, 325 tokens, 0 env hits
12. [https://runchise.com/en](https://runchise.com/en) — `en`, 1,789 tokens, 5 env hits — keywords: `waste`×5
13. [https://runchise.com/en/insight](https://runchise.com/en/insight) — `en`, 357 tokens, 0 env hits
14. [https://runchise.com/id/referral-program](https://runchise.com/id/referral-program) — `id`, 170 tokens, 0 env hits
15. [https://runchise.com/id/hardware](https://runchise.com/id/hardware) — `en`, 1,224 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 10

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
