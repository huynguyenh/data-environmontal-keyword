# Word Count Report: https://www.camelotportfolios.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,845
- **env_word_count:** 3
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://camelotportfolios.com/](https://camelotportfolios.com/)

## Sources cited (pages crawled)

1. [https://camelotportfolios.com/](https://camelotportfolios.com/) — `en`, 604 tokens, 1 env hits — keywords: `preservation`×1
2. [https://camelotportfolios.com/values](https://camelotportfolios.com/values) — `en`, 103 tokens, 0 env hits
3. [https://camelotportfolios.com/commentaries/2021/12/15/thinking-about-inflation](https://camelotportfolios.com/commentaries/2021/12/15/thinking-about-inflation) — `en`, 1,645 tokens, 2 env hits — keywords: `energy`×2
4. [https://camelotportfolios.com/commentaries/2021/10/18/fake-news-about-the-tax-gap](https://camelotportfolios.com/commentaries/2021/10/18/fake-news-about-the-tax-gap) — `en`, 1,941 tokens, 0 env hits
5. [https://camelotportfolios.com/strategy-updates/2023/4/25/christian-values-update](https://camelotportfolios.com/strategy-updates/2023/4/25/christian-values-update) — `en`, 42 tokens, 0 env hits
6. [https://camelotportfolios.com/strategy-updates/2022/12/13/biblically-responsible-update](https://camelotportfolios.com/strategy-updates/2022/12/13/biblically-responsible-update) — `en`, 43 tokens, 0 env hits
7. [https://camelotportfolios.com/strategy-updates/2022/11/18/christian-values-update](https://camelotportfolios.com/strategy-updates/2022/11/18/christian-values-update) — `en`, 44 tokens, 0 env hits
8. [https://camelotportfolios.com/strategy-updates/2022/1/27/christian-values](https://camelotportfolios.com/strategy-updates/2022/1/27/christian-values) — `en`, 49 tokens, 0 env hits
9. [https://camelotportfolios.com/strategy-updates/2020/9/25/biblically-responsible-rebalanced](https://camelotportfolios.com/strategy-updates/2020/9/25/biblically-responsible-rebalanced) — `en`, 34 tokens, 0 env hits
10. [https://camelotportfolios.com/strategy-updates/2020/7/22/biblically-responsible-rebalanced](https://camelotportfolios.com/strategy-updates/2020/7/22/biblically-responsible-rebalanced) — `en`, 35 tokens, 0 env hits
11. [https://camelotportfolios.com/strategy-updates/2019/9/13/biblically-responsible-rebalanced](https://camelotportfolios.com/strategy-updates/2019/9/13/biblically-responsible-rebalanced) — `en`, 43 tokens, 0 env hits
12. [https://camelotportfolios.com/strategy-updates/2019/8/6/biblically-responsible-rebalanced](https://camelotportfolios.com/strategy-updates/2019/8/6/biblically-responsible-rebalanced) — `en`, 38 tokens, 0 env hits
13. [https://camelotportfolios.com/strategy-updates/2019/3/7/biblically-responsible-rebalanced](https://camelotportfolios.com/strategy-updates/2019/3/7/biblically-responsible-rebalanced) — `en`, 35 tokens, 0 env hits
14. [https://camelotportfolios.com/christianvaluesinvesting](https://camelotportfolios.com/christianvaluesinvesting) — `en`, 112 tokens, 0 env hits
15. [https://camelotportfolios.com/market-update-call](https://camelotportfolios.com/market-update-call) — `en`, 77 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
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
