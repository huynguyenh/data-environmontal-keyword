# Word Count Report: https://fikaconnects.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,676
- **env_word_count:** 8
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://fikaconnects.com/](https://fikaconnects.com/)
- `vi` → [https://fikaconnects.com/vi/](https://fikaconnects.com/vi/)

## Sources cited (pages crawled)

1. [https://fikaconnects.com/](https://fikaconnects.com/) — `en`, 803 tokens, 0 env hits
2. [https://fikaconnects.com/about-us](https://fikaconnects.com/about-us) — `en`, 761 tokens, 0 env hits
3. [https://fikaconnects.com/about-1_2-business-consultant-jpg](https://fikaconnects.com/about-1_2-business-consultant-jpg) — `en`, 803 tokens, 0 env hits
4. [https://fikaconnects.com/boxking_about_img_11-jpg](https://fikaconnects.com/boxking_about_img_11-jpg) — `en`, 803 tokens, 0 env hits
5. [https://fikaconnects.com/child-safety-standards](https://fikaconnects.com/child-safety-standards) — `en`, 1,133 tokens, 1 env hits — keywords: `environment`×1
6. [https://fikaconnects.com/matching-algorithm](https://fikaconnects.com/matching-algorithm) — `en`, 295 tokens, 0 env hits
7. [https://fikaconnects.com/safety](https://fikaconnects.com/safety) — `en`, 633 tokens, 0 env hits
8. [https://fikaconnects.com/updates](https://fikaconnects.com/updates) — `en`, 2,321 tokens, 5 env hits — keywords: `energy`×2, `water`×1, `environment`×1, `climate`×1
9. [https://fikaconnects.com/delete-account](https://fikaconnects.com/delete-account) — `en`, 187 tokens, 0 env hits
10. [https://fikaconnects.com/community-guidelines](https://fikaconnects.com/community-guidelines) — `en`, 367 tokens, 0 env hits
11. [https://fikaconnects.com/consumer-health-data-privacy-policy](https://fikaconnects.com/consumer-health-data-privacy-policy) — `en`, 355 tokens, 0 env hits
12. [https://fikaconnects.com/fika-spots](https://fikaconnects.com/fika-spots) — `en`, 130 tokens, 0 env hits
13. [https://fikaconnects.com/safety-advice](https://fikaconnects.com/safety-advice) — `en`, 479 tokens, 2 env hits — keywords: `environment`×2
14. [https://fikaconnects.com/299-2999264_kth-royal-institute-of-technology-logo](https://fikaconnects.com/299-2999264_kth-royal-institute-of-technology-logo) — `en`, 803 tokens, 0 env hits
15. [https://fikaconnects.com/kth_royal_institute_of_technology_logo](https://fikaconnects.com/kth_royal_institute_of_technology_logo) — `en`, 803 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `energy` × 2
- `water` × 1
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
