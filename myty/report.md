# Word Count Report: https://www.off.live

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,167
- **env_word_count:** 6
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://off.live/](https://off.live/)

## Sources cited (pages crawled)

1. [https://off.live/](https://off.live/) — `en`, 363 tokens, 1 env hits — keywords: `natural`×1
2. [https://off.live/about](https://off.live/about) — `ca`, 538 tokens, 0 env hits
3. [https://off.live/landing/product](https://off.live/landing/product) — `en`, 62 tokens, 0 env hits
4. [https://off.live/services](https://off.live/services) — `en`, 575 tokens, 0 env hits
5. [https://off.live/astrowind-template-in-depth](https://off.live/astrowind-template-in-depth) — `en`, 1,233 tokens, 2 env hits — keywords: `waste`×2
6. [https://off.live/blog](https://off.live/blog) — `en`, 124 tokens, 0 env hits
7. [https://off.live/get-started-website-with-astro-tailwind-css](https://off.live/get-started-website-with-astro-tailwind-css) — `ca`, 1,358 tokens, 0 env hits
8. [https://off.live/homes/mobile-app](https://off.live/homes/mobile-app) — `en`, 632 tokens, 0 env hits
9. [https://off.live/homes/personal](https://off.live/homes/personal) — `en`, 1,075 tokens, 2 env hits — keywords: `sustainable`×2
10. [https://off.live/homes/saas](https://off.live/homes/saas) — `en`, 1,129 tokens, 0 env hits
11. [https://off.live/homes/startup](https://off.live/homes/startup) — `en`, 707 tokens, 1 env hits — keywords: `environment`×1
12. [https://off.live/how-to-customize-astrowind-to-your-brand](https://off.live/how-to-customize-astrowind-to-your-brand) — `ca`, 1,701 tokens, 0 env hits
13. [https://off.live/landing](https://off.live/landing) — `en`, 1,531 tokens, 0 env hits
14. [https://off.live/landing/click-through](https://off.live/landing/click-through) — `en`, 60 tokens, 0 env hits
15. [https://off.live/landing/lead-generation](https://off.live/landing/lead-generation) — `en`, 79 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 2
- `sustainable` × 2
- `natural` × 1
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
