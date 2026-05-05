# Word Count Report: https://www.blackdragon.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,058
- **env_word_count:** 2
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://blackdragon.io/](https://blackdragon.io/)

## Sources cited (pages crawled)

1. [https://blackdragon.io/](https://blackdragon.io/) — `en`, 604 tokens, 1 env hits — keywords: `environment`×1
2. [https://blackdragon.io/about](https://blackdragon.io/about) — `en`, 566 tokens, 1 env hits — keywords: `environment`×1
3. [https://blackdragon.io/brand-resources](https://blackdragon.io/brand-resources) — `en`, 148 tokens, 0 env hits
4. [https://blackdragon.io/portfolio](https://blackdragon.io/portfolio) — `en`, 237 tokens, 0 env hits
5. [https://blackdragon.io/blog](https://blackdragon.io/blog) — `en`, 41 tokens, 0 env hits
6. [https://blackdragon.io/cdn-cgi/l/email-protection](https://blackdragon.io/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
7. [https://blackdragon.io/project/qanplatform](https://blackdragon.io/project/qanplatform) — `en`, 51 tokens, 0 env hits
8. [https://blackdragon.io/project/ankr](https://blackdragon.io/project/ankr) — `en`, 51 tokens, 0 env hits
9. [https://blackdragon.io/project/ampleforth](https://blackdragon.io/project/ampleforth) — `en`, 51 tokens, 0 env hits
10. [https://blackdragon.io/project/ontology](https://blackdragon.io/project/ontology) — `en`, 51 tokens, 0 env hits
11. [https://blackdragon.io/project/zilliqa](https://blackdragon.io/project/zilliqa) — `en`, 51 tokens, 0 env hits
12. [https://blackdragon.io/project/chainlink](https://blackdragon.io/project/chainlink) — `en`, 51 tokens, 0 env hits
13. [https://blackdragon.io/project/mantradao](https://blackdragon.io/project/mantradao) — `en`, 51 tokens, 0 env hits
14. [https://blackdragon.io/project/thorchain](https://blackdragon.io/project/thorchain) — `en`, 51 tokens, 0 env hits
15. [https://blackdragon.io/project/ferrum-network](https://blackdragon.io/project/ferrum-network) — `en`, 54 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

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
