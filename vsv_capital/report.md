# Word Count Report: https://www.vsvcapital.com.vn

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,132
- **env_word_count:** 27
- **env_orientation_raw:** 0.30%

## Multi-language alternates declared by site

- `en` → [https://vsvcapital.com.vn/](https://vsvcapital.com.vn/)

## Sources cited (pages crawled)

1. [https://vsvcapital.com.vn/](https://vsvcapital.com.vn/) — `en`, 108 tokens, 0 env hits
2. [https://vsvcapital.com.vn/about](https://vsvcapital.com.vn/about) — `en`, 521 tokens, 0 env hits
3. [https://vsvcapital.com.vn/impact-up](https://vsvcapital.com.vn/impact-up) — `en`, 640 tokens, 2 env hits — keywords: `environmental`×1, `air`×1
4. [https://vsvcapital.com.vn/image-credits](https://vsvcapital.com.vn/image-credits) — `en`, 130 tokens, 0 env hits
5. [https://vsvcapital.com.vn/global](https://vsvcapital.com.vn/global) — `en`, 914 tokens, 4 env hits — keywords: `sustainable`×1, `eco-friendly`×1, `recycling`×1, `carbon`×1
6. [https://vsvcapital.com.vn/portfolio](https://vsvcapital.com.vn/portfolio) — `en`, 827 tokens, 4 env hits — keywords: `environment`×2, `waste`×1, `ecological`×1
7. [https://vsvcapital.com.vn/vc-fund](https://vsvcapital.com.vn/vc-fund) — `en`, 561 tokens, 0 env hits
8. [https://vsvcapital.com.vn/accelerator](https://vsvcapital.com.vn/accelerator) — `en`, 1,342 tokens, 1 env hits — keywords: `waste`×1
9. [https://vsvcapital.com.vn/team](https://vsvcapital.com.vn/team) — `en`, 138 tokens, 0 env hits
10. [https://vsvcapital.com.vn/search](https://vsvcapital.com.vn/search) — `en`, 105 tokens, 0 env hits
11. [https://vsvcapital.com.vn/portfolio-accelerator-only](https://vsvcapital.com.vn/portfolio-accelerator-only) — `en`, 1,212 tokens, 4 env hits — keywords: `environment`×2, `waste`×1, `ecological`×1
12. [https://vsvcapital.com.vn/news](https://vsvcapital.com.vn/news) — `vi`, 650 tokens, 5 env hits — keywords: `nước`×2, `hệ sinh thái`×1, `sinh thái`×1, `carbon`×1
13. [https://vsvcapital.com.vn/global-2018-2023](https://vsvcapital.com.vn/global-2018-2023) — `en`, 1,542 tokens, 7 env hits — keywords: `eco-friendly`×3, `environment`×2, `waterproof`×1, `air`×1
14. [https://vsvcapital.com.vn/portfolio-vc-only](https://vsvcapital.com.vn/portfolio-vc-only) — `en`, 238 tokens, 0 env hits
15. [https://vsvcapital.com.vn/portfolio-exited](https://vsvcapital.com.vn/portfolio-exited) — `en`, 204 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `eco-friendly` × 4
- `waste` × 3
- `air` × 2
- `carbon` × 2
- `ecological` × 2
- `nước` × 2
- `environmental` × 1
- `sustainable` × 1
- `recycling` × 1
- `hệ sinh thái` × 1
- `sinh thái` × 1
- `waterproof` × 1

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
