# Word Count Report: https://www.artem.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,436
- **env_word_count:** 8
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://artem.vc/](https://artem.vc/)

## Sources cited (pages crawled)

1. [https://artem.vc/](https://artem.vc/) — `en`, 468 tokens, 3 env hits — keywords: `sustainable`×3
2. [https://artem.vc/debunking-5-common-misconceptions-about-product-market-fit](https://artem.vc/debunking-5-common-misconceptions-about-product-market-fit) — `en`, 813 tokens, 0 env hits
3. [https://artem.vc/company/healthmetrics](https://artem.vc/company/healthmetrics) — `en`, 97 tokens, 0 env hits
4. [https://artem.vc/company](https://artem.vc/company) — `en`, 189 tokens, 0 env hits
5. [https://artem.vc/company/paywatch-global](https://artem.vc/company/paywatch-global) — `en`, 104 tokens, 0 env hits
6. [https://artem.vc/company/equitable-technologies](https://artem.vc/company/equitable-technologies) — `en`, 111 tokens, 0 env hits
7. [https://artem.vc/providing-better-service-for-customers](https://artem.vc/providing-better-service-for-customers) — `mixed`, 418 tokens, 0 env hits
8. [https://artem.vc/company/sonobee-ultrasound](https://artem.vc/company/sonobee-ultrasound) — `en`, 95 tokens, 0 env hits
9. [https://artem.vc/company/valiance-health](https://artem.vc/company/valiance-health) — `en`, 105 tokens, 0 env hits
10. [https://artem.vc/company/madcash](https://artem.vc/company/madcash) — `en`, 84 tokens, 0 env hits
11. [https://artem.vc/switching-gears-in-a-slowdown-a-mid-year-review-of-emerging-trends-in-5-numbers](https://artem.vc/switching-gears-in-a-slowdown-a-mid-year-review-of-emerging-trends-in-5-numbers) — `en`, 450 tokens, 0 env hits
12. [https://artem.vc/get-in-touch](https://artem.vc/get-in-touch) — `en`, 44 tokens, 0 env hits
13. [https://artem.vc/supporting-development-and-experience-of-a-future-generation](https://artem.vc/supporting-development-and-experience-of-a-future-generation) — `en`, 446 tokens, 0 env hits
14. [https://artem.vc/pace-by-artem](https://artem.vc/pace-by-artem) — `en`, 835 tokens, 5 env hits — keywords: `sustainable`×4, `climate`×1
15. [https://artem.vc/media](https://artem.vc/media) — `en`, 177 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `climate` × 1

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
