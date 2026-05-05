# Word Count Report: https://www.oyindonesia.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en, id (primary: `en`)
- **translated:** 0
- **total_word_count:** 27,961
- **env_word_count:** 8
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://www.oyindonesia.com/en](https://www.oyindonesia.com/en)
- `id` → [https://www.oyindonesia.com/id](https://www.oyindonesia.com/id)

## Sources cited (pages crawled)

1. [https://oyindonesia.com/en](https://oyindonesia.com/en) — `en`, 2,541 tokens, 2 env hits — keywords: `water`×2
2. [https://oyindonesia.com/en/about-us](https://oyindonesia.com/en/about-us) — `en`, 1,073 tokens, 1 env hits — keywords: `environment`×1
3. [https://oyindonesia.com/id/about-us](https://oyindonesia.com/id/about-us) — `id`, 1,042 tokens, 0 env hits
4. [https://oyindonesia.com/en/other-products](https://oyindonesia.com/en/other-products) — `en`, 620 tokens, 0 env hits
5. [https://oyindonesia.com/en/use-case-logistics](https://oyindonesia.com/en/use-case-logistics) — `en`, 1,140 tokens, 0 env hits
6. [https://oyindonesia.com/en/use-case-transportation](https://oyindonesia.com/en/use-case-transportation) — `en`, 1,203 tokens, 0 env hits
7. [https://oyindonesia.com/en/use-case-retail](https://oyindonesia.com/en/use-case-retail) — `en`, 1,127 tokens, 0 env hits
8. [https://oyindonesia.com/en/product-demo](https://oyindonesia.com/en/product-demo) — `en`, 511 tokens, 1 env hits — keywords: `water`×1
9. [https://oyindonesia.com/en/syarat-dan-ketentuan](https://oyindonesia.com/en/syarat-dan-ketentuan) — `id`, 6,085 tokens, 0 env hits
10. [https://oyindonesia.com/id](https://oyindonesia.com/id) — `id`, 2,414 tokens, 2 env hits — keywords: `air`×2
11. [https://oyindonesia.com/en/business-app](https://oyindonesia.com/en/business-app) — `?`, 0 tokens, 0 env hits
12. [https://oyindonesia.com/en/pricing](https://oyindonesia.com/en/pricing) — `?`, 0 tokens, 0 env hits
13. [https://oyindonesia.com/blog](https://oyindonesia.com/blog) — `id`, 1,105 tokens, 0 env hits
14. [https://oyindonesia.com/en/frequently-asked-questions](https://oyindonesia.com/en/frequently-asked-questions) — `en`, 7,061 tokens, 0 env hits
15. [https://oyindonesia.com/en/send-money](https://oyindonesia.com/en/send-money) — `en`, 2,039 tokens, 2 env hits — keywords: `water`×2

## Env-word breakdown (matched, in original language)

- `water` × 5
- `air` × 2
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
