# Word Count Report: https://www.rightsidecapital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,403
- **env_word_count:** 22
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://rightsidecapital.com/](https://rightsidecapital.com/)

## Sources cited (pages crawled)

1. [https://rightsidecapital.com/](https://rightsidecapital.com/) — `en`, 733 tokens, 0 env hits
2. [https://rightsidecapital.com/thank-you-for-your-submission](https://rightsidecapital.com/thank-you-for-your-submission) — `en`, 89 tokens, 0 env hits
3. [https://rightsidecapital.com/founder-testimonials](https://rightsidecapital.com/founder-testimonials) — `en`, 1,300 tokens, 1 env hits — keywords: `environment`×1
4. [https://rightsidecapital.com/investors](https://rightsidecapital.com/investors) — `en`, 433 tokens, 0 env hits
5. [https://rightsidecapital.com/portfolio](https://rightsidecapital.com/portfolio) — `en`, 900 tokens, 5 env hits — keywords: `natural`×2, `energy`×1, `eco-friendly`×1, `waste`×1
6. [https://rightsidecapital.com/by-the-numbers](https://rightsidecapital.com/by-the-numbers) — `en`, 207 tokens, 0 env hits
7. [https://rightsidecapital.com/blog](https://rightsidecapital.com/blog) — `en`, 656 tokens, 3 env hits — keywords: `environment`×2, `watershed`×1
8. [https://rightsidecapital.com/submit](https://rightsidecapital.com/submit) — `en`, 1,144 tokens, 0 env hits
9. [https://rightsidecapital.com/investors-data](https://rightsidecapital.com/investors-data) — `?`, 0 tokens, 0 env hits
10. [https://rightsidecapital.com/team](https://rightsidecapital.com/team) — `en`, 510 tokens, 0 env hits
11. [https://rightsidecapital.com/password-request](https://rightsidecapital.com/password-request) — `en`, 63 tokens, 0 env hits
12. [https://rightsidecapital.com/submit-form](https://rightsidecapital.com/submit-form) — `en`, 13 tokens, 0 env hits
13. [https://rightsidecapital.com/portfolio?6a1802e5_page=2](https://rightsidecapital.com/portfolio?6a1802e5_page=2) — `en`, 928 tokens, 6 env hits — keywords: `natural`×2, `energy`×2, `waste`×1, `preserves`×1
14. [https://rightsidecapital.com/blog?0249f05e_page=2](https://rightsidecapital.com/blog?0249f05e_page=2) — `en`, 527 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
15. [https://rightsidecapital.com/portfolio?6a1802e5_page=1](https://rightsidecapital.com/portfolio?6a1802e5_page=1) — `en`, 900 tokens, 5 env hits — keywords: `natural`×2, `energy`×1, `eco-friendly`×1, `waste`×1

## Env-word breakdown (matched, in original language)

- `natural` × 6
- `environment` × 4
- `energy` × 4
- `waste` × 3
- `eco-friendly` × 2
- `watershed` × 1
- `preserves` × 1
- `sustainable` × 1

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
