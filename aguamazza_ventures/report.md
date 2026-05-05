# Word Count Report: https://aguamazza.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,354
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://aguamazza.com/](https://aguamazza.com/)

## Sources cited (pages crawled)

1. [https://aguamazza.com/](https://aguamazza.com/) — `en`, 510 tokens, 0 env hits
2. [https://aguamazza.com/about](https://aguamazza.com/about) — `en`, 600 tokens, 1 env hits — keywords: `waste`×1
3. [https://aguamazza.com/capital-partners](https://aguamazza.com/capital-partners) — `en`, 492 tokens, 0 env hits
4. [https://aguamazza.com/portfolio](https://aguamazza.com/portfolio) — `en`, 698 tokens, 1 env hits — keywords: `environments`×1
5. [https://aguamazza.com/hello-world](https://aguamazza.com/hello-world) — `en`, 40 tokens, 0 env hits
6. [https://aguamazza.com/introducing-mavo-create-web-apps-entirely-by-writing-html](https://aguamazza.com/introducing-mavo-create-web-apps-entirely-by-writing-html) — `en`, 400 tokens, 0 env hits
7. [https://aguamazza.com/five-powerful-tips-and-tricks-for-web-developer-and-designers](https://aguamazza.com/five-powerful-tips-and-tricks-for-web-developer-and-designers) — `en`, 402 tokens, 0 env hits
8. [https://aguamazza.com/introducing-jelly-navigation-menu-when-canvas-meets-paperjs](https://aguamazza.com/introducing-jelly-navigation-menu-when-canvas-meets-paperjs) — `en`, 398 tokens, 0 env hits
9. [https://aguamazza.com/how-to-make-responsive-html-email-coding-with-easy-way](https://aguamazza.com/how-to-make-responsive-html-email-coding-with-easy-way) — `en`, 402 tokens, 0 env hits
10. [https://aguamazza.com/an-introduction-to-building-and-sending-html-email-for-web-developers](https://aguamazza.com/an-introduction-to-building-and-sending-html-email-for-web-developers) — `en`, 404 tokens, 0 env hits
11. [https://aguamazza.com/replacing-jquery-with-vue-js-no-build-step-necessary](https://aguamazza.com/replacing-jquery-with-vue-js-no-build-step-necessary) — `en`, 400 tokens, 0 env hits
12. [https://aguamazza.com/implications-of-thinking-in-blocks-instead-of-blobs](https://aguamazza.com/implications-of-thinking-in-blocks-instead-of-blobs) — `en`, 398 tokens, 0 env hits
13. [https://aguamazza.com/building-a-node-js-express-api-to-convert-markdown-to-html](https://aguamazza.com/building-a-node-js-express-api-to-convert-markdown-to-html) — `en`, 404 tokens, 0 env hits
14. [https://aguamazza.com/building-a-node-js-express-api-to-convert-markdown-to-html-2](https://aguamazza.com/building-a-node-js-express-api-to-convert-markdown-to-html-2) — `en`, 404 tokens, 0 env hits
15. [https://aguamazza.com/how-to-make-responsive-html-email-coding-with-easy-way-2](https://aguamazza.com/how-to-make-responsive-html-email-coding-with-easy-way-2) — `en`, 402 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 1
- `environments` × 1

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
