# Word Count Report: https://www.woorivp.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,195
- **env_word_count:** 24
- **env_orientation_raw:** 0.24%

## Multi-language alternates declared by site

- `en` → [https://woorivp.com/home/en/main/main.do](https://woorivp.com/home/en/main/main.do)

## Sources cited (pages crawled)

1. [https://woorivp.com/home/en/main/main.do](https://woorivp.com/home/en/main/main.do) — `en`, 183 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://woorivp.com/home/en/about/about.do](https://woorivp.com/home/en/about/about.do) — `en`, 1,400 tokens, 2 env hits — keywords: `environment`×2
3. [https://woorivp.com/home/en/watwedo/overview.do](https://woorivp.com/home/en/watwedo/overview.do) — `en`, 113 tokens, 0 env hits
4. [https://woorivp.com/home/en/meetourpartners/all.do](https://woorivp.com/home/en/meetourpartners/all.do) — `en`, 4,523 tokens, 10 env hits — keywords: `air`×3, `energy`×3, `natural`×2, `emission`×2
5. [https://woorivp.com/home/en/watwedo/philosophy.do](https://woorivp.com/home/en/watwedo/philosophy.do) — `en`, 173 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://woorivp.com/home/en/whoweare/korea.do](https://woorivp.com/home/en/whoweare/korea.do) — `en`, 120 tokens, 0 env hits
7. [https://woorivp.com/home/main/main.do](https://woorivp.com/home/main/main.do) — `ko`, 47 tokens, 0 env hits
8. [https://woorivp.com/home/about/about.do](https://woorivp.com/home/about/about.do) — `ko`, 114 tokens, 0 env hits
9. [https://woorivp.com/home/valuesystem/valuesystem.do](https://woorivp.com/home/valuesystem/valuesystem.do) — `ko`, 4 tokens, 0 env hits
10. [https://woorivp.com/home/esg/esg.do](https://woorivp.com/home/esg/esg.do) — `ko`, 38 tokens, 0 env hits
11. [https://woorivp.com/home/esg/human.do](https://woorivp.com/home/esg/human.do) — `ko`, 41 tokens, 0 env hits
12. [https://woorivp.com/home/watwedo/overview.do](https://woorivp.com/home/watwedo/overview.do) — `ko`, 57 tokens, 0 env hits
13. [https://woorivp.com/home/watwedo/ethic.do](https://woorivp.com/home/watwedo/ethic.do) — `ko`, 25 tokens, 0 env hits
14. [https://woorivp.com/home/en/watwedo/history.do](https://woorivp.com/home/en/watwedo/history.do) — `en`, 76 tokens, 0 env hits
15. [https://woorivp.com/home/en/meetourpartners/domestic.do](https://woorivp.com/home/en/meetourpartners/domestic.do) — `en`, 3,281 tokens, 10 env hits — keywords: `air`×3, `energy`×3, `natural`×2, `emission`×2

## Env-word breakdown (matched, in original language)

- `air` × 6
- `energy` × 6
- `natural` × 4
- `emission` × 4
- `sustainable` × 2
- `environment` × 2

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
