# Word Count Report: https://www.surgeventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 13,532
- **env_word_count:** 5
- **env_orientation_raw:** 0.04%

## Sources cited (pages crawled)

1. [https://surgeventures.com/](https://surgeventures.com/) — `en`, 2,085 tokens, 0 env hits
2. [https://surgeventures.com/labs](https://surgeventures.com/labs) — `en`, 366 tokens, 0 env hits
3. [https://surgeventures.com/resources](https://surgeventures.com/resources) — `en`, 652 tokens, 0 env hits
4. [https://surgeventures.com/resources/surge-labs-virtual-incubator-program-for-startups](https://surgeventures.com/resources/surge-labs-virtual-incubator-program-for-startups) — `en`, 395 tokens, 0 env hits
5. [https://surgeventures.com/resources/surge-ventures-launches-surgeone-ai](https://surgeventures.com/resources/surge-ventures-launches-surgeone-ai) — `en`, 679 tokens, 0 env hits
6. [https://surgeventures.com/team](https://surgeventures.com/team) — `en`, 1,255 tokens, 2 env hits — keywords: `energy`×2
7. [https://surgeventures.com/resources/surgeone-ai-acquires-mgl-consulting](https://surgeventures.com/resources/surgeone-ai-acquires-mgl-consulting) — `en`, 880 tokens, 0 env hits
8. [https://surgeventures.com/regtech](https://surgeventures.com/regtech) — `en`, 299 tokens, 0 env hits
9. [https://surgeventures.com/investment](https://surgeventures.com/investment) — `en`, 318 tokens, 0 env hits
10. [https://surgeventures.com/apply](https://surgeventures.com/apply) — `en`, 137 tokens, 0 env hits
11. [https://surgeventures.com/surge-studio](https://surgeventures.com/surge-studio) — `en`, 1,476 tokens, 0 env hits
12. [https://surgeventures.com/resources/surge-ventures-launches-an-innovative-venture-studio-starting-with-a-focus-in-the-financial-services-and-wealth-management-industry](https://surgeventures.com/resources/surge-ventures-launches-an-innovative-venture-studio-starting-with-a-focus-in-the-financial-services-and-wealth-management-industry) — `en`, 1,830 tokens, 2 env hits — keywords: `environments`×1, `air`×1
13. [https://surgeventures.com/resources/surge-ventures-launches-industry-leading-data-integration-platform-for-wealth-management-through-kovair-acquisition](https://surgeventures.com/resources/surge-ventures-launches-industry-leading-data-integration-platform-for-wealth-management-through-kovair-acquisition) — `en`, 1,048 tokens, 1 env hits — keywords: `environment`×1
14. [https://surgeventures.com/resources/a-wealth-management-firms-guide-to-data-privacy](https://surgeventures.com/resources/a-wealth-management-firms-guide-to-data-privacy) — `en`, 1,217 tokens, 0 env hits
15. [https://surgeventures.com/resources/all-wealth-management-firms-need-to-use-regtech-software](https://surgeventures.com/resources/all-wealth-management-firms-need-to-use-regtech-software) — `en`, 895 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `environments` × 1
- `air` × 1
- `environment` × 1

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
