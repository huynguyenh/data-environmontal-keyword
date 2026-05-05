# Word Count Report: https://www.rockpoolcap.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 41,298
- **env_word_count:** 13
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://rockpoolcap.com/en](https://rockpoolcap.com/en)

## Sources cited (pages crawled)

1. [https://rockpoolcap.com/en](https://rockpoolcap.com/en) — `en`, 3,152 tokens, 1 env hits — keywords: `contaminating`×1
2. [https://rockpoolcap.com/about](https://rockpoolcap.com/about) — `en`, 3,441 tokens, 1 env hits — keywords: `contaminating`×1
3. [https://rockpoolcap.com/en/about](https://rockpoolcap.com/en/about) — `en`, 3,441 tokens, 1 env hits — keywords: `contaminating`×1
4. [https://rockpoolcap.com/zh-Hant/about](https://rockpoolcap.com/zh-Hant/about) — `en`, 3,098 tokens, 1 env hits — keywords: `contaminating`×1
5. [https://rockpoolcap.com/zh-Hans/about](https://rockpoolcap.com/zh-Hans/about) — `en`, 3,098 tokens, 1 env hits — keywords: `contaminating`×1
6. [https://rockpoolcap.com/zh-Hant](https://rockpoolcap.com/zh-Hant) — `en`, 3,098 tokens, 1 env hits — keywords: `contaminating`×1
7. [https://rockpoolcap.com/zh-Hans](https://rockpoolcap.com/zh-Hans) — `en`, 3,098 tokens, 1 env hits — keywords: `contaminating`×1
8. [https://rockpoolcap.com/team](https://rockpoolcap.com/team) — `en`, 3,169 tokens, 1 env hits — keywords: `contaminating`×1
9. [https://rockpoolcap.com/splash/agreeDisclaimer](https://rockpoolcap.com/splash/agreeDisclaimer) — `?`, 0 tokens, 0 env hits
10. [https://rockpoolcap.com/](https://rockpoolcap.com/) — `en`, 3,152 tokens, 1 env hits — keywords: `contaminating`×1
11. [https://rockpoolcap.com/splash/disagreeDisclaimer](https://rockpoolcap.com/splash/disagreeDisclaimer) — `en`, 39 tokens, 0 env hits
12. [https://rockpoolcap.com/news](https://rockpoolcap.com/news) — `en`, 3,125 tokens, 1 env hits — keywords: `contaminating`×1
13. [https://rockpoolcap.com/en/team](https://rockpoolcap.com/en/team) — `en`, 3,169 tokens, 1 env hits — keywords: `contaminating`×1
14. [https://rockpoolcap.com/zh-Hant/team](https://rockpoolcap.com/zh-Hant/team) — `en`, 3,109 tokens, 1 env hits — keywords: `contaminating`×1
15. [https://rockpoolcap.com/zh-Hans/team](https://rockpoolcap.com/zh-Hans/team) — `en`, 3,109 tokens, 1 env hits — keywords: `contaminating`×1

## Env-word breakdown (matched, in original language)

- `contaminating` × 13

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
