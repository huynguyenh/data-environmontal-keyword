# Word Count Report: https://www.orderez.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,940
- **env_word_count:** 22
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://orderez.co/](https://orderez.co/)

## Sources cited (pages crawled)

1. [https://orderez.co/](https://orderez.co/) — `en`, 1,654 tokens, 2 env hits — keywords: `natural`×1, `sustainable`×1
2. [https://orderez.co/company](https://orderez.co/company) — `en`, 278 tokens, 0 env hits
3. [https://orderez.co/blog](https://orderez.co/blog) — `en`, 326 tokens, 0 env hits
4. [https://orderez.co/pricing](https://orderez.co/pricing) — `en`, 184 tokens, 0 env hits
5. [https://orderez.co/post/breaking-bread-trio-tet-vietnam](https://orderez.co/post/breaking-bread-trio-tet-vietnam) — `en`, 1,068 tokens, 3 env hits — keywords: `energy`×2, `air`×1
6. [https://orderez.co/post/mise-en-place-self-distribute-until-you-cant](https://orderez.co/post/mise-en-place-self-distribute-until-you-cant) — `en`, 882 tokens, 0 env hits
7. [https://orderez.co/post/tipsy-travels-lao-snake-scorpion-infused-spirits-along-the-mekong-river](https://orderez.co/post/tipsy-travels-lao-snake-scorpion-infused-spirits-along-the-mekong-river) — `en`, 730 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
8. [https://orderez.co/post/media-bites-burgers-past-present-and-future](https://orderez.co/post/media-bites-burgers-past-present-and-future) — `en`, 2,035 tokens, 10 env hits — keywords: `environment`×3, `environmental`×3, `sustainability`×1, `natural`×1, `climate`×1, `preservatives`×1
9. [https://orderez.co/post/breaking-bread-food-family-legacy](https://orderez.co/post/breaking-bread-food-family-legacy) — `en`, 574 tokens, 0 env hits
10. [https://orderez.co/post/tipsy-travels-low-intervention-wine-in-georgia](https://orderez.co/post/tipsy-travels-low-intervention-wine-in-georgia) — `en`, 2,975 tokens, 3 env hits — keywords: `natural`×3
11. [https://orderez.co/post/mise-en-place-nuts-bolts-bottles-bills](https://orderez.co/post/mise-en-place-nuts-bolts-bottles-bills) — `en`, 1,366 tokens, 0 env hits
12. [https://orderez.co/post/media-bites-olive-oil-and-the-american-dream](https://orderez.co/post/media-bites-olive-oil-and-the-american-dream) — `en`, 1,409 tokens, 1 env hits — keywords: `water`×1
13. [https://orderez.co/post/breaking-bread-flan-across-borders](https://orderez.co/post/breaking-bread-flan-across-borders) — `en`, 1,023 tokens, 0 env hits
14. [https://orderez.co/post/launching-a-stellar-sales-effort](https://orderez.co/post/launching-a-stellar-sales-effort) — `en`, 1,822 tokens, 1 env hits — keywords: `natural`×1
15. [https://orderez.co/post/proper-po-boys-in-louisiana](https://orderez.co/post/proper-po-boys-in-louisiana) — `en`, 1,614 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 7
- `environment` × 4
- `environmental` × 3
- `energy` × 2
- `sustainable` × 1
- `air` × 1
- `sustainability` × 1
- `climate` × 1
- `preservatives` × 1
- `water` × 1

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
