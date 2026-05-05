# Word Count Report: https://www.ease-healthcare.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,578
- **env_word_count:** 17
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://ease-healthcare.com](https://ease-healthcare.com)

## Sources cited (pages crawled)

1. [https://ease-healthcare.com/](https://ease-healthcare.com/) — `en`, 726 tokens, 0 env hits
2. [https://ease-healthcare.com/about-ease](https://ease-healthcare.com/about-ease) — `en`, 1,638 tokens, 0 env hits
3. [https://ease-healthcare.com/interested-in-learning-more-about-ease-for-work](https://ease-healthcare.com/interested-in-learning-more-about-ease-for-work) — `en`, 248 tokens, 0 env hits
4. [https://ease-healthcare.com/product-catalog](https://ease-healthcare.com/product-catalog) — `en`, 1,017 tokens, 0 env hits
5. [https://ease-healthcare.com/menstrual-health-teleconsultation](https://ease-healthcare.com/menstrual-health-teleconsultation) — `en`, 1,493 tokens, 4 env hits — keywords: `energy`×4
6. [https://ease-healthcare.com/hair-skin](https://ease-healthcare.com/hair-skin) — `en`, 1,342 tokens, 0 env hits
7. [https://ease-healthcare.com/ph-balanced-mist](https://ease-healthcare.com/ph-balanced-mist) — `en`, 1,012 tokens, 3 env hits — keywords: `natural`×3
8. [https://ease-healthcare.com/Menstrual-Health?tab4](https://ease-healthcare.com/Menstrual-Health?tab4) — `en`, 1,899 tokens, 0 env hits
9. [https://ease-healthcare.com/peri-menopause](https://ease-healthcare.com/peri-menopause) — `?`, 0 tokens, 0 env hits
10. [https://ease-healthcare.com/Peri-Menopause?tab7](https://ease-healthcare.com/Peri-Menopause?tab7) — `?`, 0 tokens, 0 env hits
11. [https://ease-healthcare.com/pap-smear-test](https://ease-healthcare.com/pap-smear-test) — `en`, 2,379 tokens, 0 env hits
12. [https://ease-healthcare.com/acne-teleconsultation](https://ease-healthcare.com/acne-teleconsultation) — `en`, 1,491 tokens, 0 env hits
13. [https://ease-healthcare.com/Peri-Menopause?tab5](https://ease-healthcare.com/Peri-Menopause?tab5) — `?`, 0 tokens, 0 env hits
14. [https://ease-healthcare.com/probiotic-cleanser](https://ease-healthcare.com/probiotic-cleanser) — `en`, 1,487 tokens, 10 env hits — keywords: `natural`×6, `water`×4
15. [https://ease-healthcare.com/Sexual-Health](https://ease-healthcare.com/Sexual-Health) — `en`, 1,846 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 9
- `energy` × 4
- `water` × 4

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
