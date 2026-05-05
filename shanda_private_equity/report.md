# Word Count Report: https://www.shanda.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,751
- **env_word_count:** 10
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://www.shanda.com/](https://www.shanda.com/)
- `zh` → [https://www.shanda.com/cn/](https://www.shanda.com/cn/)

## Sources cited (pages crawled)

1. [https://shanda.com/](https://shanda.com/) — `en`, 159 tokens, 1 env hits — keywords: `natural`×1
2. [https://shanda.com/overview](https://shanda.com/overview) — `en`, 334 tokens, 1 env hits — keywords: `natural`×1
3. [https://shanda.com/shanda-group-participates-in-cordance-medicals-oversubscribed-8m-seed-financing-to-advance-focused-ultrasound-platform-for-brain-disease-treatment](https://shanda.com/shanda-group-participates-in-cordance-medicals-oversubscribed-8m-seed-financing-to-advance-focused-ultrasound-platform-for-brain-disease-treatment) — `en`, 296 tokens, 0 env hits
4. [https://shanda.com/natural-resources](https://shanda.com/natural-resources) — `en`, 68 tokens, 3 env hits — keywords: `natural`×3
5. [https://shanda.com/the-twilight-of-management-and-the-dawn-of-intelligence-rewriting-the-biological-genes-of-enterprises](https://shanda.com/the-twilight-of-management-and-the-dawn-of-intelligence-rewriting-the-biological-genes-of-enterprises) — `en`, 1,832 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
6. [https://shanda.com/shanda-games](https://shanda.com/shanda-games) — `en`, 362 tokens, 0 env hits
7. [https://shanda.com/shanda-investment](https://shanda.com/shanda-investment) — `en`, 13 tokens, 0 env hits
8. [https://shanda.com/our-story](https://shanda.com/our-story) — `en`, 144 tokens, 0 env hits
9. [https://shanda.com/milestones](https://shanda.com/milestones) — `en`, 600 tokens, 0 env hits
10. [https://shanda.com/the-chen-couple-and-the-geopolitical-philanthropy-of-the-21st-century](https://shanda.com/the-chen-couple-and-the-geopolitical-philanthropy-of-the-21st-century) — `en`, 398 tokens, 0 env hits
11. [https://shanda.com/science-education-and-advocacy](https://shanda.com/science-education-and-advocacy) — `en`, 257 tokens, 0 env hits
12. [https://shanda.com/team](https://shanda.com/team) — `en`, 179 tokens, 0 env hits
13. [https://shanda.com/cn/首页](https://shanda.com/cn/首页) — `zh-cn`, 8 tokens, 0 env hits
14. [https://shanda.com/shanda-literature](https://shanda.com/shanda-literature) — `en`, 497 tokens, 0 env hits
15. [https://shanda.com/shanda-venture-capital](https://shanda.com/shanda-venture-capital) — `en`, 604 tokens, 3 env hits — keywords: `environment`×1, `natural`×1, `carbon`×1

## Env-word breakdown (matched, in original language)

- `natural` × 7
- `environment` × 2
- `carbon` × 1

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
