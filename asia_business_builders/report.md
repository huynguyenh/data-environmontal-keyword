# Word Count Report: https://asiabusinessbuilders.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,098
- **env_word_count:** 10
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://asiabusinessbuilders.com/](https://asiabusinessbuilders.com/)
- `vi` → [https://asiabusinessbuilders.com/vi/](https://asiabusinessbuilders.com/vi/)

## Sources cited (pages crawled)

1. [https://asiabusinessbuilders.com/](https://asiabusinessbuilders.com/) — `en`, 344 tokens, 0 env hits
2. [https://asiabusinessbuilders.com/overview](https://asiabusinessbuilders.com/overview) — `en`, 1,244 tokens, 4 env hits — keywords: `sustainable`×4
3. [https://asiabusinessbuilders.com/talk-to-us](https://asiabusinessbuilders.com/talk-to-us) — `en`, 230 tokens, 0 env hits
4. [https://asiabusinessbuilders.com/vi](https://asiabusinessbuilders.com/vi) — `en`, 345 tokens, 0 env hits
5. [https://asiabusinessbuilders.com/our-team](https://asiabusinessbuilders.com/our-team) — `en`, 437 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://asiabusinessbuilders.com/value-creation](https://asiabusinessbuilders.com/value-creation) — `en`, 35 tokens, 0 env hits
7. [https://asiabusinessbuilders.com/investment-themes](https://asiabusinessbuilders.com/investment-themes) — `en`, 87 tokens, 0 env hits
8. [https://asiabusinessbuilders.com/vi/overview](https://asiabusinessbuilders.com/vi/overview) — `en`, 1,245 tokens, 4 env hits — keywords: `sustainable`×4
9. [https://asiabusinessbuilders.com/vi/our-team](https://asiabusinessbuilders.com/vi/our-team) — `mixed`, 326 tokens, 1 env hits — keywords: `bền vững`×1
10. [https://asiabusinessbuilders.com/vi/investment-themes](https://asiabusinessbuilders.com/vi/investment-themes) — `en`, 88 tokens, 0 env hits
11. [https://asiabusinessbuilders.com/vi/talk-to-us](https://asiabusinessbuilders.com/vi/talk-to-us) — `en`, 231 tokens, 0 env hits
12. [https://asiabusinessbuilders.com/vi/home](https://asiabusinessbuilders.com/vi/home) — `en`, 345 tokens, 0 env hits
13. [https://asiabusinessbuilders.com/deals](https://asiabusinessbuilders.com/deals) — `en`, 95 tokens, 0 env hits
14. [https://asiabusinessbuilders.com/deals/vingroup-buys-ocean-retail](https://asiabusinessbuilders.com/deals/vingroup-buys-ocean-retail) — `en`, 18 tokens, 0 env hits
15. [https://asiabusinessbuilders.com/deals/mondelez-buys-kinh-dos-snack-business](https://asiabusinessbuilders.com/deals/mondelez-buys-kinh-dos-snack-business) — `en`, 28 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 9
- `bền vững` × 1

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
