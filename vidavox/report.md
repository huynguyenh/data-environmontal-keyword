# Word Count Report: https://www.vidavox.ai

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,393
- **env_word_count:** 3
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://vidavox.ai/](https://vidavox.ai/)

## Sources cited (pages crawled)

1. [https://vidavox.ai/](https://vidavox.ai/) — `en`, 1,241 tokens, 3 env hits — keywords: `preservation`×3
2. [https://vidavox.ai/404](https://vidavox.ai/404) — `?`, 0 tokens, 0 env hits
3. [https://vidavox.ai/blog/how-to-create-an-effective-design-portfolio](https://vidavox.ai/blog/how-to-create-an-effective-design-portfolio) — `en`, 1,312 tokens, 0 env hits
4. [https://vidavox.ai/blog/best-practices](https://vidavox.ai/blog/best-practices) — `en`, 1,316 tokens, 0 env hits
5. [https://vidavox.ai/blog/starting-a-career-in-web-design](https://vidavox.ai/blog/starting-a-career-in-web-design) — `en`, 1,312 tokens, 0 env hits
6. [https://vidavox.ai/blog/create-a-landing-page-that-performs-great](https://vidavox.ai/blog/create-a-landing-page-that-performs-great) — `en`, 1,314 tokens, 0 env hits
7. [https://vidavox.ai/blog/how-can-designers-prepare-for-the-future](https://vidavox.ai/blog/how-can-designers-prepare-for-the-future) — `en`, 1,316 tokens, 0 env hits
8. [https://vidavox.ai/blog/building-a-navigation-component](https://vidavox.ai/blog/building-a-navigation-component) — `en`, 1,310 tokens, 0 env hits
9. [https://vidavox.ai/blog/how-our-partnership-catapulted-greon-s-mrr-by-24x-in-just-three-months](https://vidavox.ai/blog/how-our-partnership-catapulted-greon-s-mrr-by-24x-in-just-three-months) — `en`, 1,702 tokens, 0 env hits
10. [https://vidavox.ai/blog/how-our-partnership-6](https://vidavox.ai/blog/how-our-partnership-6) — `en`, 1,714 tokens, 0 env hits
11. [https://vidavox.ai/blog/how-our-partnership-5](https://vidavox.ai/blog/how-our-partnership-5) — `en`, 1,714 tokens, 0 env hits
12. [https://vidavox.ai/blog/how-our-partnership-4](https://vidavox.ai/blog/how-our-partnership-4) — `en`, 1,714 tokens, 0 env hits
13. [https://vidavox.ai/blog/how-our-partnership-3](https://vidavox.ai/blog/how-our-partnership-3) — `en`, 1,714 tokens, 0 env hits
14. [https://vidavox.ai/blog/how-our-partnership-2](https://vidavox.ai/blog/how-our-partnership-2) — `en`, 1,714 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preservation` × 3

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
