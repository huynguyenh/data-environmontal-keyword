# Word Count Report: https://www.titanangels.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,317
- **env_word_count:** 7
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://titanangels.com/](https://titanangels.com/)

## Sources cited (pages crawled)

1. [https://titanangels.com/](https://titanangels.com/) — `en`, 1,965 tokens, 0 env hits
2. [https://titanangels.com/notes](https://titanangels.com/notes) — `en`, 1,508 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
3. [https://titanangels.com/notes/2022/04/14/recommended-read-for-startup-founders-use-this-proven-ceo-productivity-trick-for-startup-fundraising](https://titanangels.com/notes/2022/04/14/recommended-read-for-startup-founders-use-this-proven-ceo-productivity-trick-for-startup-fundraising) — `en`, 230 tokens, 0 env hits
4. [https://titanangels.com/notes/2023/04/07/5-early-stage-startup-risks](https://titanangels.com/notes/2023/04/07/5-early-stage-startup-risks) — `en`, 613 tokens, 0 env hits
5. [https://titanangels.com/notes/2022/05/28/y-combinators-sobering-message-to-startups](https://titanangels.com/notes/2022/05/28/y-combinators-sobering-message-to-startups) — `en`, 242 tokens, 1 env hits — keywords: `environment`×1
6. [https://titanangels.com/notes/2022/05/27/raising-capital-what-every-startup-needs-to-know](https://titanangels.com/notes/2022/05/27/raising-capital-what-every-startup-needs-to-know) — `en`, 115 tokens, 0 env hits
7. [https://titanangels.com/notes/2022/02/21/lyrid-raises-1-1m-in-seed-to-bring-cloud-agnostic-technologies-to-masses](https://titanangels.com/notes/2022/02/21/lyrid-raises-1-1m-in-seed-to-bring-cloud-agnostic-technologies-to-masses) — `en`, 265 tokens, 0 env hits
8. [https://titanangels.com/notes/2022/02/04/the-future-of-health-testing-mylab-box-is-leading-the-way](https://titanangels.com/notes/2022/02/04/the-future-of-health-testing-mylab-box-is-leading-the-way) — `en`, 178 tokens, 0 env hits
9. [https://titanangels.com/notes/2022/01/05/titan-angels-notes](https://titanangels.com/notes/2022/01/05/titan-angels-notes) — `en`, 433 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://titanangels.com/notes/2023/04](https://titanangels.com/notes/2023/04) — `en`, 610 tokens, 0 env hits
11. [https://titanangels.com/notes/2022/05](https://titanangels.com/notes/2022/05) — `en`, 259 tokens, 1 env hits — keywords: `environment`×1
12. [https://titanangels.com/notes/2022/04](https://titanangels.com/notes/2022/04) — `en`, 218 tokens, 0 env hits
13. [https://titanangels.com/notes/2022/02](https://titanangels.com/notes/2022/02) — `en`, 337 tokens, 0 env hits
14. [https://titanangels.com/notes/2022/01](https://titanangels.com/notes/2022/01) — `en`, 432 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://titanangels.com/notes/category/uncategorized](https://titanangels.com/notes/category/uncategorized) — `en`, 912 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `sustainable` × 3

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
