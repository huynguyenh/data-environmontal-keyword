# Word Count Report: https://verticaloceans.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,166
- **env_word_count:** 45
- **env_orientation_raw:** 1.42%

## Multi-language alternates declared by site

- `en` → [https://verticaloceans.com/](https://verticaloceans.com/)

## Sources cited (pages crawled)

1. [https://verticaloceans.com/](https://verticaloceans.com/) — `en`, 1,207 tokens, 15 env hits — keywords: `environmentally`×5, `contaminated`×5, `water`×2, `environment`×2, `waters`×1
2. [https://verticaloceans.com/about-us](https://verticaloceans.com/about-us) — `en`, 403 tokens, 7 env hits — keywords: `environments`×2, `water`×2, `natural`×1, `environment`×1, `environmental`×1
3. [https://verticaloceans.com/our-technology](https://verticaloceans.com/our-technology) — `en`, 473 tokens, 13 env hits — keywords: `water`×4, `waste`×3, `natural`×2, `environment`×1, `environmental`×1, `fertilizer`×1, `recycling`×1
4. [https://verticaloceans.com/for-chefs-and-restaurants](https://verticaloceans.com/for-chefs-and-restaurants) — `en`, 282 tokens, 3 env hits — keywords: `preserves`×1, `recyclable`×1, `waste`×1
5. [https://verticaloceans.com/our-prawns](https://verticaloceans.com/our-prawns) — `en`, 742 tokens, 7 env hits — keywords: `water`×4, `natural`×2, `preserved`×1
6. [https://verticaloceans.com/menu](https://verticaloceans.com/menu) — `en`, 6 tokens, 0 env hits
7. [https://verticaloceans.com/bg-white](https://verticaloceans.com/bg-white) — `en`, 6 tokens, 0 env hits
8. [https://verticaloceans.com/bg-orange](https://verticaloceans.com/bg-orange) — `en`, 6 tokens, 0 env hits
9. [https://verticaloceans.com/bg-blue](https://verticaloceans.com/bg-blue) — `en`, 6 tokens, 0 env hits
10. [https://verticaloceans.com/avatar-image2](https://verticaloceans.com/avatar-image2) — `en`, 6 tokens, 0 env hits
11. [https://verticaloceans.com/avatar-image](https://verticaloceans.com/avatar-image) — `en`, 6 tokens, 0 env hits
12. [https://verticaloceans.com/shape](https://verticaloceans.com/shape) — `en`, 6 tokens, 0 env hits
13. [https://verticaloceans.com/scroll-down](https://verticaloceans.com/scroll-down) — `en`, 6 tokens, 0 env hits
14. [https://verticaloceans.com/logo-footer](https://verticaloceans.com/logo-footer) — `en`, 6 tokens, 0 env hits
15. [https://verticaloceans.com/logo-6](https://verticaloceans.com/logo-6) — `mixed`, 5 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 12
- `environmentally` × 5
- `contaminated` × 5
- `natural` × 5
- `environment` × 4
- `waste` × 4
- `environments` × 2
- `environmental` × 2
- `waters` × 1
- `fertilizer` × 1
- `recycling` × 1
- `preserves` × 1
- `recyclable` × 1
- `preserved` × 1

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
