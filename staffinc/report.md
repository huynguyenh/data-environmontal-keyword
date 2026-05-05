# Word Count Report: https://www.staffinc.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 13,054
- **env_word_count:** 12
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `id` → [https://staffinc.co/](https://staffinc.co/)

## Sources cited (pages crawled)

1. [https://staffinc.co/](https://staffinc.co/) — `id`, 795 tokens, 0 env hits
2. [https://staffinc.co/wawasan/business-insights/impact-of-product-placement-on-retail-sales](https://staffinc.co/wawasan/business-insights/impact-of-product-placement-on-retail-sales) — `en`, 964 tokens, 0 env hits
3. [https://staffinc.co/en/wawasan/business-insights/impact-of-product-placement-on-retail-sales](https://staffinc.co/en/wawasan/business-insights/impact-of-product-placement-on-retail-sales) — `en`, 1,154 tokens, 0 env hits
4. [https://staffinc.co/ja/wawasan/business-insights/impact-of-product-placement-on-retail-sales](https://staffinc.co/ja/wawasan/business-insights/impact-of-product-placement-on-retail-sales) — `en`, 810 tokens, 0 env hits
5. [https://staffinc.co/solusi/platform/manajemen-sku](https://staffinc.co/solusi/platform/manajemen-sku) — `id`, 594 tokens, 0 env hits
6. [https://staffinc.co/solusi/platform](https://staffinc.co/solusi/platform) — `id`, 1,353 tokens, 3 env hits — keywords: `air`×3
7. [https://staffinc.co/solusi/platform/applicant-tracking-system](https://staffinc.co/solusi/platform/applicant-tracking-system) — `id`, 1,353 tokens, 3 env hits — keywords: `air`×3
8. [https://staffinc.co/solusi/platform/sistem-penggajian](https://staffinc.co/solusi/platform/sistem-penggajian) — `id`, 642 tokens, 0 env hits
9. [https://staffinc.co/solusi/platform/sistem-shift-kerja](https://staffinc.co/solusi/platform/sistem-shift-kerja) — `id`, 531 tokens, 0 env hits
10. [https://staffinc.co/solusi/platform/job-posting](https://staffinc.co/solusi/platform/job-posting) — `id`, 1,353 tokens, 3 env hits — keywords: `air`×3
11. [https://staffinc.co/solusi/bpo/it-solution](https://staffinc.co/solusi/bpo/it-solution) — `id`, 953 tokens, 0 env hits
12. [https://staffinc.co/solusi/hr-professional-service/tech-roles](https://staffinc.co/solusi/hr-professional-service/tech-roles) — `id`, 571 tokens, 0 env hits
13. [https://staffinc.co/solusi/platform/onboarding](https://staffinc.co/solusi/platform/onboarding) — `id`, 1,353 tokens, 3 env hits — keywords: `air`×3
14. [https://staffinc.co/solusi/hr-professional-service/professional-service](https://staffinc.co/solusi/hr-professional-service/professional-service) — `id`, 628 tokens, 0 env hits
15. [https://staffinc.co/id/solusi/platform/earned-wage-access](https://staffinc.co/id/solusi/platform/earned-wage-access) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 12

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
