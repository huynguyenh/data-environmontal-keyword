# Word Count Report: https://www.nuevocor.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,085
- **env_word_count:** 1
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://nuevocor.com/](https://nuevocor.com/)

## Sources cited (pages crawled)

1. [https://nuevocor.com/](https://nuevocor.com/) — `en`, 284 tokens, 0 env hits
2. [https://nuevocor.com/about-us](https://nuevocor.com/about-us) — `en`, 642 tokens, 0 env hits
3. [https://nuevocor.com/news-esgct2024](https://nuevocor.com/news-esgct2024) — `en`, 101 tokens, 0 env hits
4. [https://nuevocor.com/pipeline](https://nuevocor.com/pipeline) — `en`, 146 tokens, 1 env hits — keywords: `toxicology`×1
5. [https://nuevocor.com/news](https://nuevocor.com/news) — `en`, 302 tokens, 0 env hits
6. [https://nuevocor.com/science](https://nuevocor.com/science) — `en`, 267 tokens, 0 env hits
7. [https://nuevocor.com/copy-of-team/monica-shah%2C-md%2C-facc](https://nuevocor.com/copy-of-team/monica-shah%2C-md%2C-facc) — `en`, 18 tokens, 0 env hits
8. [https://nuevocor.com/copy-of-team/christian-beck%2C-phd](https://nuevocor.com/copy-of-team/christian-beck%2C-phd) — `en`, 17 tokens, 0 env hits
9. [https://nuevocor.com/copy-of-team/lucie-rouch](https://nuevocor.com/copy-of-team/lucie-rouch) — `en`, 16 tokens, 0 env hits
10. [https://nuevocor.com/copy-of-team/nicolas-guyon-gellin%2C-md%2C-msc](https://nuevocor.com/copy-of-team/nicolas-guyon-gellin%2C-md%2C-msc) — `en`, 17 tokens, 0 env hits
11. [https://nuevocor.com/copy-of-team/al-gianchetti](https://nuevocor.com/copy-of-team/al-gianchetti) — `en`, 19 tokens, 0 env hits
12. [https://nuevocor.com/copy-of-team/cheryl-lee](https://nuevocor.com/copy-of-team/cheryl-lee) — `en`, 19 tokens, 0 env hits
13. [https://nuevocor.com/copy-2-of-team/monica-shah%2C-md%2C-facc](https://nuevocor.com/copy-2-of-team/monica-shah%2C-md%2C-facc) — `mixed`, 80 tokens, 0 env hits
14. [https://nuevocor.com/copy-2-of-team/christian-beck%2C-phd](https://nuevocor.com/copy-2-of-team/christian-beck%2C-phd) — `mixed`, 79 tokens, 0 env hits
15. [https://nuevocor.com/copy-2-of-team/lucie-rouch](https://nuevocor.com/copy-2-of-team/lucie-rouch) — `mixed`, 78 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `toxicology` × 1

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
