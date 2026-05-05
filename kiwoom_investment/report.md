# Word Count Report: https://www.kiwoominvest.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 13,684
- **env_word_count:** 2
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `ko` → [https://kiwoominvest.com/](https://kiwoominvest.com/)

## Sources cited (pages crawled)

1. [https://kiwoominvest.com/](https://kiwoominvest.com/) — `vi`, 76 tokens, 0 env hits
2. [https://kiwoominvest.com/about?PHPSESSID=870bf14323190ba35584530eb993529b](https://kiwoominvest.com/about?PHPSESSID=870bf14323190ba35584530eb993529b) — `vi`, 835 tokens, 0 env hits
3. [https://kiwoominvest.com/esg?PHPSESSID=870bf14323190ba35584530eb993529b](https://kiwoominvest.com/esg?PHPSESSID=870bf14323190ba35584530eb993529b) — `vi`, 742 tokens, 0 env hits
4. [https://kiwoominvest.com/about](https://kiwoominvest.com/about) — `vi`, 835 tokens, 0 env hits
5. [https://kiwoominvest.com/esg](https://kiwoominvest.com/esg) — `vi`, 742 tokens, 0 env hits
6. [https://kiwoominvest.com/team?PHPSESSID=870bf14323190ba35584530eb993529b](https://kiwoominvest.com/team?PHPSESSID=870bf14323190ba35584530eb993529b) — `vi`, 456 tokens, 0 env hits
7. [https://kiwoominvest.com/portfolio?PHPSESSID=870bf14323190ba35584530eb993529b](https://kiwoominvest.com/portfolio?PHPSESSID=870bf14323190ba35584530eb993529b) — `en`, 82 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://kiwoominvest.com/bbs/index.php?so_table=news&PHPSESSID=870bf14323190ba35584530eb993529b](https://kiwoominvest.com/bbs/index.php?so_table=news&PHPSESSID=870bf14323190ba35584530eb993529b) — `en`, 14 tokens, 0 env hits
9. [https://kiwoominvest.com/policy/tokurei.php?PHPSESSID=870bf14323190ba35584530eb993529b](https://kiwoominvest.com/policy/tokurei.php?PHPSESSID=870bf14323190ba35584530eb993529b) — `sq`, 74 tokens, 0 env hits
10. [https://kiwoominvest.com/?PHPSESSID=870bf14323190ba35584530eb993529b](https://kiwoominvest.com/?PHPSESSID=870bf14323190ba35584530eb993529b) — `vi`, 76 tokens, 0 env hits
11. [https://kiwoominvest.com/policy/customer-privacy.php?PHPSESSID=870bf14323190ba35584530eb993529b](https://kiwoominvest.com/policy/customer-privacy.php?PHPSESSID=870bf14323190ba35584530eb993529b) — `vi`, 2,344 tokens, 0 env hits
12. [https://kiwoominvest.com/policy/stewardship.php?PHPSESSID=870bf14323190ba35584530eb993529b](https://kiwoominvest.com/policy/stewardship.php?PHPSESSID=870bf14323190ba35584530eb993529b) — `vi`, 3,435 tokens, 0 env hits
13. [https://kiwoominvest.com/portfolio](https://kiwoominvest.com/portfolio) — `en`, 82 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://kiwoominvest.com/team](https://kiwoominvest.com/team) — `vi`, 456 tokens, 0 env hits
15. [https://kiwoominvest.com/policy/stewardship.php](https://kiwoominvest.com/policy/stewardship.php) — `vi`, 3,435 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 2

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
