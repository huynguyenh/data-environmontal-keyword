# Word Count Report: https://www.searchlightcap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,154
- **env_word_count:** 5
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://searchlightcap.com/](https://searchlightcap.com/)

## Sources cited (pages crawled)

1. [https://searchlightcap.com/](https://searchlightcap.com/) — `en`, 374 tokens, 0 env hits
2. [https://searchlightcap.com/impact](https://searchlightcap.com/impact) — `en`, 274 tokens, 0 env hits
3. [https://searchlightcap.com/overview](https://searchlightcap.com/overview) — `en`, 221 tokens, 0 env hits
4. [https://searchlightcap.com/strategy/private-equity](https://searchlightcap.com/strategy/private-equity) — `en`, 230 tokens, 0 env hits
5. [https://searchlightcap.com/team](https://searchlightcap.com/team) — `en`, 8,765 tokens, 4 env hits — keywords: `waterloo`×2, `energy`×1, `waterfall`×1
6. [https://searchlightcap.com/culture](https://searchlightcap.com/culture) — `en`, 293 tokens, 0 env hits
7. [https://searchlightcap.com/portfolio](https://searchlightcap.com/portfolio) — `en`, 196 tokens, 0 env hits
8. [https://searchlightcap.com/strategy/opportunistic-credit](https://searchlightcap.com/strategy/opportunistic-credit) — `en`, 233 tokens, 1 env hits — keywords: `environment`×1
9. [https://searchlightcap.com/investment-philosophy](https://searchlightcap.com/investment-philosophy) — `en`, 213 tokens, 0 env hits
10. [https://searchlightcap.com/strategies](https://searchlightcap.com/strategies) — `en`, 173 tokens, 0 env hits
11. [https://searchlightcap.com/news](https://searchlightcap.com/news) — `en`, 246 tokens, 0 env hits
12. [https://searchlightcap.com/portfolio/electric-lightwave](https://searchlightcap.com/portfolio/electric-lightwave) — `en`, 174 tokens, 0 env hits
13. [https://searchlightcap.com/portfolio/global-risk-partners-ltd](https://searchlightcap.com/portfolio/global-risk-partners-ltd) — `en`, 167 tokens, 0 env hits
14. [https://searchlightcap.com/portfolio/mm-food-market](https://searchlightcap.com/portfolio/mm-food-market) — `en`, 177 tokens, 0 env hits
15. [https://searchlightcap.com/news/ocean-group-acquires-mediaco-outdoor](https://searchlightcap.com/news/ocean-group-acquires-mediaco-outdoor) — `en`, 418 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterloo` × 2
- `energy` × 1
- `waterfall` × 1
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
