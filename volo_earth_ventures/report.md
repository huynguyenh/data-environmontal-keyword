# Word Count Report: https://www.voloearth.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 7
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 7,398
- **env_word_count:** 244
- **env_orientation_raw:** 3.30%

## Sources cited (pages crawled)

1. [https://voloearth.com/](https://voloearth.com/) — `en`, 310 tokens, 17 env hits — keywords: `energy`×11, `climate`×4, `carbon`×1, `sustainability`×1
2. [https://voloearth.com/about](https://voloearth.com/about) — `en`, 1,519 tokens, 49 env hits — keywords: `energy`×27, `climate`×6, `carbon`×4, `environmental`×4, `solar`×3, `solarcity`×1, `sustainability`×1, `environment`×1, `sustainable`×1, `emissions`×1
3. [https://voloearth.com/about/about-2](https://voloearth.com/about/about-2) — `en`, 548 tokens, 7 env hits — keywords: `energy`×3, `environmental`×1, `sustainable`×1, `carbon`×1, `emissions`×1
4. [https://voloearth.com/about/about-3](https://voloearth.com/about/about-3) — `en`, 122 tokens, 0 env hits
5. [https://voloearth.com/about/volo-earth-impact-report](https://voloearth.com/about/volo-earth-impact-report) — `en`, 18 tokens, 0 env hits
6. [https://voloearth.com/about/about-5](https://voloearth.com/about/about-5) — `?`, 0 tokens, 0 env hits
7. [https://voloearth.com/portfolio](https://voloearth.com/portfolio) — `en`, 2,610 tokens, 95 env hits — keywords: `energy`×56, `sustainable`×8, `carbon`×6, `solar`×4, `climate`×3, `waste`×3, `environmental`×2, `sustainability`×2, `emissions`×2, `water`×2, `air`×1, `recycling`×1, `recyclers`×1, `emissions-intensive`×1, `environmentally`×1, `waterless`×1, `water-scarce`×1
8. [https://voloearth.com/media](https://voloearth.com/media) — `en`, 2,271 tokens, 76 env hits — keywords: `energy`×26, `climate`×21, `sustainable`×7, `carbon`×5, `air`×4, `sustainability`×3, `waste`×2, `solar`×2, `emissions`×2, `environment`×1, `environmentally`×1, `water-independent`×1, `recycling`×1
9. [https://voloearth.com/features/features-1](https://voloearth.com/features/features-1) — `?`, 0 tokens, 0 env hits
10. [https://voloearth.com/features/features-2](https://voloearth.com/features/features-2) — `?`, 0 tokens, 0 env hits
11. [https://voloearth.com/features/features-3](https://voloearth.com/features/features-3) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 123
- `climate` × 34
- `carbon` × 17
- `sustainable` × 17
- `solar` × 9
- `sustainability` × 7
- `environmental` × 7
- `emissions` × 6
- `air` × 5
- `waste` × 5
- `environment` × 2
- `recycling` × 2
- `environmentally` × 2
- `water` × 2
- `solarcity` × 1
- `recyclers` × 1
- `emissions-intensive` × 1
- `waterless` × 1
- `water-scarce` × 1
- `water-independent` × 1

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
