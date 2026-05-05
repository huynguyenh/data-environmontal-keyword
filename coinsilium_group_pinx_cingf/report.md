# Word Count Report: https://www.coinsilium.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,124
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://coinsilium.com/](https://coinsilium.com/)

## Sources cited (pages crawled)

1. [https://coinsilium.com/](https://coinsilium.com/) — `en`, 792 tokens, 0 env hits
2. [https://coinsilium.com/about-us/meet-the-team](https://coinsilium.com/about-us/meet-the-team) — `en`, 595 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
3. [https://coinsilium.com/about-us](https://coinsilium.com/about-us) — `?`, 0 tokens, 0 env hits
4. [https://coinsilium.com/investors/news](https://coinsilium.com/investors/news) — `en`, 24 tokens, 0 env hits
5. [https://coinsilium.com/investors/investing](https://coinsilium.com/investors/investing) — `en`, 272 tokens, 0 env hits
6. [https://coinsilium.com/user-privacy-policy](https://coinsilium.com/user-privacy-policy) — `en`, 1,700 tokens, 0 env hits
7. [https://coinsilium.com/investors/aquis-rule-4-14](https://coinsilium.com/investors/aquis-rule-4-14) — `en`, 1,266 tokens, 0 env hits
8. [https://coinsilium.com/investors/presentations](https://coinsilium.com/investors/presentations) — `mixed`, 1 tokens, 0 env hits
9. [https://coinsilium.com/investors/investors](https://coinsilium.com/investors/investors) — `en`, 30 tokens, 0 env hits
10. [https://coinsilium.com/investors](https://coinsilium.com/investors) — `en`, 30 tokens, 0 env hits
11. [https://coinsilium.com/acceptable-use-policy](https://coinsilium.com/acceptable-use-policy) — `en`, 1,134 tokens, 0 env hits
12. [https://coinsilium.com/investors/web3-reports](https://coinsilium.com/investors/web3-reports) — `mixed`, 1 tokens, 0 env hits
13. [https://coinsilium.com/portfolio](https://coinsilium.com/portfolio) — `en`, 94 tokens, 0 env hits
14. [https://coinsilium.com/bitcoin-treasury-policy-and-strategic-plan](https://coinsilium.com/bitcoin-treasury-policy-and-strategic-plan) — `en`, 1,969 tokens, 2 env hits — keywords: `sustainability`×1, `preservation`×1
15. [https://coinsilium.com/shareholder-privacy-policy](https://coinsilium.com/shareholder-privacy-policy) — `en`, 1,216 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 1
- `energy` × 1
- `sustainability` × 1
- `preservation` × 1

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
