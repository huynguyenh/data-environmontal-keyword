# Word Count Report: https://www.presstar.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 8
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,088
- **env_word_count:** 64
- **env_orientation_raw:** 3.07%

## Multi-language alternates declared by site

- `en` → [https://presstar.com/](https://presstar.com/)

## Sources cited (pages crawled)

1. [https://presstar.com/](https://presstar.com/) — `en`, 159 tokens, 13 env hits — keywords: `water`×3, `emissions`×2, `environmental`×1, `environmentally`×1, `natural`×1, `fertilizers`×1, `water-depleting`×1, `pollute`×1, `pollution`×1, `pollutants`×1
2. [https://presstar.com/about](https://presstar.com/about) — `en`, 525 tokens, 5 env hits — keywords: `sustainable`×3, `natural`×1, `sustainability`×1
3. [https://presstar.com/approach](https://presstar.com/approach) — `en`, 175 tokens, 6 env hits — keywords: `sustainable`×5, `sustainability`×1
4. [https://presstar.com/portfolio](https://presstar.com/portfolio) — `en`, 86 tokens, 7 env hits — keywords: `sustainable`×4, `environmental`×1, `recycled`×1, `environment`×1
5. [https://presstar.com/newsroom](https://presstar.com/newsroom) — `en`, 35 tokens, 2 env hits — keywords: `sustainable`×1, `waste`×1
6. [https://presstar.com/aware](https://presstar.com/aware) — `en`, 519 tokens, 12 env hits — keywords: `sustainable`×9, `sustainability`×3
7. [https://presstar.com/alt-tex-raises-1-5m-to-scale-waste-to-wardrobe-fabric](https://presstar.com/alt-tex-raises-1-5m-to-scale-waste-to-wardrobe-fabric) — `en`, 443 tokens, 13 env hits — keywords: `waste`×4, `sustainable`×2, `environmental`×2, `carbon`×2, `waste-to-wardrobe`×1, `emissions`×1, `polluting`×1
8. [https://presstar.com/category/uncategorized](https://presstar.com/category/uncategorized) — `en`, 146 tokens, 6 env hits — keywords: `sustainable`×4, `waste`×1, `waste-to-wardrobe`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 28
- `waste` × 6
- `sustainability` × 5
- `environmental` × 4
- `water` × 3
- `emissions` × 3
- `natural` × 2
- `waste-to-wardrobe` × 2
- `carbon` × 2
- `environmentally` × 1
- `fertilizers` × 1
- `water-depleting` × 1
- `pollute` × 1
- `pollution` × 1
- `pollutants` × 1
- `recycled` × 1
- `environment` × 1
- `polluting` × 1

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
