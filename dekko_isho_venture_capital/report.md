# Word Count Report: https://di.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,593
- **env_word_count:** 64
- **env_orientation_raw:** 1.39%

## Multi-language alternates declared by site

- `en` → [https://di.vc/](https://di.vc/)

## Sources cited (pages crawled)

1. [https://di.vc/](https://di.vc/) — `en`, 887 tokens, 2 env hits — keywords: `sustainable`×1, `waste`×1
2. [https://di.vc/about-us](https://di.vc/about-us) — `en`, 339 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://di.vc/apply](https://di.vc/apply) — `en`, 93 tokens, 0 env hits
4. [https://di.vc/blog](https://di.vc/blog) — `en`, 449 tokens, 5 env hits — keywords: `waste`×3, `climate`×2
5. [https://di.vc/portfolios](https://di.vc/portfolios) — `en`, 1,106 tokens, 7 env hits — keywords: `waste`×4, `fertilizer`×2, `energy`×1
6. [https://di.vc/what-we-offer](https://di.vc/what-we-offer) — `en`, 245 tokens, 0 env hits
7. [https://di.vc/media](https://di.vc/media) — `en`, 243 tokens, 2 env hits — keywords: `waste`×2
8. [https://di.vc/paypal-checkout](https://di.vc/paypal-checkout) — `en`, 5 tokens, 0 env hits
9. [https://di.vc/order-confirmation](https://di.vc/order-confirmation) — `en`, 5 tokens, 0 env hits
10. [https://di.vc/search](https://di.vc/search) — `en`, 65 tokens, 0 env hits
11. [https://di.vc/portfolios-final/zatiq](https://di.vc/portfolios-final/zatiq) — `?`, 0 tokens, 0 env hits
12. [https://di.vc/portfolios-final/inkam](https://di.vc/portfolios-final/inkam) — `?`, 0 tokens, 0 env hits
13. [https://di.vc/portfolios-final/delivery-hobe](https://di.vc/portfolios-final/delivery-hobe) — `?`, 0 tokens, 0 env hits
14. [https://di.vc/blog/2-founders-better-than-1](https://di.vc/blog/2-founders-better-than-1) — `en`, 521 tokens, 1 env hits — keywords: `waste`×1
15. [https://di.vc/blog/circular-by-design-how-waste-is-becoming-the-hottest-category-in-venture-capital](https://di.vc/blog/circular-by-design-how-waste-is-becoming-the-hottest-category-in-venture-capital) — `en`, 635 tokens, 46 env hits — keywords: `waste`×23, `sustainable`×5, `sustainability`×3, `carbon`×2, `emissions`×2, `waste-to-value`×2, `polluting`×1, `wasted`×1, `pollute`×1, `waterways`×1, `fertilizer`×1, `water`×1, `environment`×1, `pollution`×1, `natural`×1

## Env-word breakdown (matched, in original language)

- `waste` × 34
- `sustainable` × 7
- `fertilizer` × 3
- `sustainability` × 3
- `climate` × 2
- `carbon` × 2
- `emissions` × 2
- `waste-to-value` × 2
- `energy` × 1
- `polluting` × 1
- `wasted` × 1
- `pollute` × 1
- `waterways` × 1
- `water` × 1
- `environment` × 1
- `pollution` × 1
- `natural` × 1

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
