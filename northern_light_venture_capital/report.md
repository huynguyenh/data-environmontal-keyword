# Word Count Report: https://www.nlvc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,552
- **env_word_count:** 2
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://nlvc.com/](https://nlvc.com/)

## Sources cited (pages crawled)

1. [https://nlvc.com/](https://nlvc.com/) — `en`, 246 tokens, 0 env hits
2. [https://nlvc.com/about](https://nlvc.com/about) — `en`, 121 tokens, 0 env hits
3. [https://nlvc.com/approach](https://nlvc.com/approach) — `en`, 321 tokens, 2 env hits — keywords: `sustainability`×1, `carbon`×1
4. [https://nlvc.com/investments](https://nlvc.com/investments) — `en`, 309 tokens, 0 env hits
5. [https://nlvc.com/2022/12/12/hello-world](https://nlvc.com/2022/12/12/hello-world) — `en`, 47 tokens, 0 env hits
6. [https://nlvc.com/investment_clients/qumulo](https://nlvc.com/investment_clients/qumulo) — `en`, 42 tokens, 0 env hits
7. [https://nlvc.com/investment_clients/aplied-cells](https://nlvc.com/investment_clients/aplied-cells) — `en`, 61 tokens, 0 env hits
8. [https://nlvc.com/investment_clients/zero](https://nlvc.com/investment_clients/zero) — `en`, 62 tokens, 0 env hits
9. [https://nlvc.com/investment_clients/immune-one](https://nlvc.com/investment_clients/immune-one) — `en`, 47 tokens, 0 env hits
10. [https://nlvc.com/investment_clients/drive-ai](https://nlvc.com/investment_clients/drive-ai) — `en`, 60 tokens, 0 env hits
11. [https://nlvc.com/investment_clients/cytek](https://nlvc.com/investment_clients/cytek) — `en`, 61 tokens, 0 env hits
12. [https://nlvc.com/investment_clients/stellar-cyber](https://nlvc.com/investment_clients/stellar-cyber) — `en`, 48 tokens, 0 env hits
13. [https://nlvc.com/2022/12](https://nlvc.com/2022/12) — `en`, 42 tokens, 0 env hits
14. [https://nlvc.com/author/redhilltechadmin](https://nlvc.com/author/redhilltechadmin) — `en`, 43 tokens, 0 env hits
15. [https://nlvc.com/category/uncategorized](https://nlvc.com/category/uncategorized) — `en`, 42 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 1
- `carbon` × 1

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
