# Word Count Report: https://www.varys.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,107
- **env_word_count:** 12
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://varys.capital/](https://varys.capital/)

## Sources cited (pages crawled)

1. [https://varys.capital/](https://varys.capital/) — `en`, 2,303 tokens, 5 env hits — keywords: `sustainable`×1, `emissions`×1, `toxic`×1, `environments`×1, `environment`×1
2. [https://varys.capital/projectsubmission](https://varys.capital/projectsubmission) — `en`, 95 tokens, 0 env hits
3. [https://varys.capital/venturesubmissioncomplete](https://varys.capital/venturesubmissioncomplete) — `en`, 81 tokens, 0 env hits
4. [https://varys.capital/press](https://varys.capital/press) — `en`, 813 tokens, 2 env hits — keywords: `sustainability`×1, `environment`×1
5. [https://varys.capital/portfolio](https://varys.capital/portfolio) — `en`, 728 tokens, 3 env hits — keywords: `emissions`×1, `toxic`×1, `environments`×1
6. [https://varys.capital/team](https://varys.capital/team) — `en`, 291 tokens, 0 env hits
7. [https://varys.capital/investor-profile](https://varys.capital/investor-profile) — `en`, 209 tokens, 0 env hits
8. [https://varys.capital/complete](https://varys.capital/complete) — `en`, 120 tokens, 0 env hits
9. [https://varys.capital/newsletterconfirmation](https://varys.capital/newsletterconfirmation) — `en`, 129 tokens, 0 env hits
10. [https://varys.capital/subscription-form-test](https://varys.capital/subscription-form-test) — `en`, 3 tokens, 0 env hits
11. [https://varys.capital/open-positions](https://varys.capital/open-positions) — `en`, 391 tokens, 1 env hits — keywords: `environment`×1
12. [https://varys.capital/test](https://varys.capital/test) — `en`, 142 tokens, 0 env hits
13. [https://varys.capital/internshipapplicants](https://varys.capital/internshipapplicants) — `en`, 593 tokens, 1 env hits — keywords: `environment`×1
14. [https://varys.capital/internshipconfirmation](https://varys.capital/internshipconfirmation) — `en`, 110 tokens, 0 env hits
15. [https://varys.capital/completedjobapplication](https://varys.capital/completedjobapplication) — `en`, 99 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `emissions` × 2
- `toxic` × 2
- `environments` × 2
- `sustainable` × 1
- `sustainability` × 1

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
