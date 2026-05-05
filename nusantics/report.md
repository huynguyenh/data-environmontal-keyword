# Word Count Report: https://www.nusantics.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,786
- **env_word_count:** 17
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://nusantics.com:443/en](https://nusantics.com:443/en)

## Sources cited (pages crawled)

1. [https://nusantics.com:443/en](https://nusantics.com:443/en) — `en`, 1,382 tokens, 0 env hits
2. [https://nusantics.com:443/products/human-diagnostics/reproductive-health/pathoscan-hrhpv](https://nusantics.com:443/products/human-diagnostics/reproductive-health/pathoscan-hrhpv) — `en`, 898 tokens, 2 env hits — keywords: `purified`×2
3. [https://nusantics.com:443/products/human-diagnostics/microbiome](https://nusantics.com:443/products/human-diagnostics/microbiome) — `en`, 340 tokens, 0 env hits
4. [https://nusantics.com:443/products/animal-diagnostics/shrimp](https://nusantics.com:443/products/animal-diagnostics/shrimp) — `en`, 687 tokens, 6 env hits — keywords: `contaminating`×1, `contaminated`×1, `water`×1, `environment`×1, `contamination`×1, `purification`×1
5. [https://nusantics.com:443/products/animal-diagnostics/shrimp/shrimprotect-ahpndems](https://nusantics.com:443/products/animal-diagnostics/shrimp/shrimprotect-ahpndems) — `en`, 716 tokens, 3 env hits — keywords: `purified`×2, `water`×1
6. [https://nusantics.com:443/products/human-diagnostics/reproductive-health](https://nusantics.com:443/products/human-diagnostics/reproductive-health) — `en`, 420 tokens, 1 env hits — keywords: `contamination`×1
7. [https://nusantics.com:443/products/human-diagnostics](https://nusantics.com:443/products/human-diagnostics) — `en`, 339 tokens, 0 env hits
8. [https://nusantics.com:443/products/animal-diagnostics](https://nusantics.com:443/products/animal-diagnostics) — `en`, 238 tokens, 1 env hits — keywords: `environmental`×1
9. [https://nusantics.com:443/products/human-diagnostics/respiratory](https://nusantics.com:443/products/human-diagnostics/respiratory) — `en`, 407 tokens, 0 env hits
10. [https://nusantics.com:443/](https://nusantics.com:443/) — `en`, 1,382 tokens, 0 env hits
11. [https://nusantics.com:443/paper-publication](https://nusantics.com:443/paper-publication) — `en`, 1,175 tokens, 2 env hits — keywords: `water`×2
12. [https://nusantics.com:443/news](https://nusantics.com:443/news) — `en`, 2 tokens, 0 env hits
13. [https://nusantics.com:443/media-coverage](https://nusantics.com:443/media-coverage) — `en`, 3 tokens, 0 env hits
14. [https://nusantics.com:443/blog](https://nusantics.com:443/blog) — `no`, 2 tokens, 0 env hits
15. [https://nusantics.com:443/en/products/human-diagnostics/reproductive-health/pathoscan-hrhpv-lite](https://nusantics.com:443/en/products/human-diagnostics/reproductive-health/pathoscan-hrhpv-lite) — `en`, 795 tokens, 2 env hits — keywords: `purified`×2

## Env-word breakdown (matched, in original language)

- `purified` × 6
- `water` × 4
- `contamination` × 2
- `contaminating` × 1
- `contaminated` × 1
- `environment` × 1
- `purification` × 1
- `environmental` × 1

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
