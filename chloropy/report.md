# Word Count Report: https://www.chloropy.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,939
- **env_word_count:** 14
- **env_orientation_raw:** 0.28%

## Multi-language alternates declared by site

- `en` → [https://chloropy.com/](https://chloropy.com/)

## Sources cited (pages crawled)

1. [https://chloropy.com/](https://chloropy.com/) — `en`, 203 tokens, 0 env hits
2. [https://chloropy.com/about](https://chloropy.com/about) — `en`, 257 tokens, 0 env hits
3. [https://chloropy.com/messages](https://chloropy.com/messages) — `en`, 1 tokens, 0 env hits
4. [https://chloropy.com/blog](https://chloropy.com/blog) — `en`, 168 tokens, 0 env hits
5. [https://chloropy.com/tools](https://chloropy.com/tools) — `en`, 10 tokens, 0 env hits
6. [https://chloropy.com/bloomeo](https://chloropy.com/bloomeo) — `en`, 188 tokens, 0 env hits
7. [https://chloropy.com/my-subscriptions](https://chloropy.com/my-subscriptions) — `en`, 1 tokens, 0 env hits
8. [https://chloropy.com/post/farm-automation-breaking-ground-or-hitting-a-wall](https://chloropy.com/post/farm-automation-breaking-ground-or-hitting-a-wall) — `en`, 382 tokens, 0 env hits
9. [https://chloropy.com/post/navigating-compliance-a-startup-s-guide-to-regulatory-success](https://chloropy.com/post/navigating-compliance-a-startup-s-guide-to-regulatory-success) — `en`, 1,231 tokens, 8 env hits — keywords: `environment`×5, `environmental`×1, `waste`×1, `sustainable`×1
10. [https://chloropy.com/post/indian-farming-apps-closer-to-peak](https://chloropy.com/post/indian-farming-apps-closer-to-peak) — `en`, 145 tokens, 0 env hits
11. [https://chloropy.com/post/india-s-top-agricultural-apps-leading-the-way-in-2024](https://chloropy.com/post/india-s-top-agricultural-apps-leading-the-way-in-2024) — `en`, 703 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://chloropy.com/post/china-s-push-for-genetically-modified-corn-and-soy-a-story-of-food-security-and-innovation](https://chloropy.com/post/china-s-push-for-genetically-modified-corn-and-soy-a-story-of-food-security-and-innovation) — `en`, 120 tokens, 0 env hits
13. [https://chloropy.com/post/top-farm-apps-reshaping-indian-agriculture-in-2023](https://chloropy.com/post/top-farm-apps-reshaping-indian-agriculture-in-2023) — `en`, 1,036 tokens, 5 env hits — keywords: `sustainable`×2, `fertilizer`×2, `fertilizers`×1
14. [https://chloropy.com/pricing-plans/list](https://chloropy.com/pricing-plans/list) — `en`, 21 tokens, 0 env hits
15. [https://chloropy.com/data-privacy](https://chloropy.com/data-privacy) — `en`, 473 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `sustainable` × 4
- `fertilizer` × 2
- `environmental` × 1
- `waste` × 1
- `fertilizers` × 1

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
