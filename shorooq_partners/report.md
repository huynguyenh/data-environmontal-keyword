# Word Count Report: https://www.shorooq.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 27,287
- **env_word_count:** 23
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://shorooq.com/](https://shorooq.com/)

## Sources cited (pages crawled)

1. [https://shorooq.com/](https://shorooq.com/) — `en`, 1,394 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://shorooq.com/about](https://shorooq.com/about) — `en`, 510 tokens, 0 env hits
3. [https://shorooq.com/what-we-do/credit-debt-financing](https://shorooq.com/what-we-do/credit-debt-financing) — `en`, 1,079 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://shorooq.com/overview-tr](https://shorooq.com/overview-tr) — `tr`, 727 tokens, 0 env hits
5. [https://shorooq.com/what-we-do/equity-venture-capital](https://shorooq.com/what-we-do/equity-venture-capital) — `en`, 948 tokens, 0 env hits
6. [https://shorooq.com/overview-ar](https://shorooq.com/overview-ar) — `mixed`, 422 tokens, 0 env hits
7. [https://shorooq.com/overview-fr](https://shorooq.com/overview-fr) — `fr`, 686 tokens, 0 env hits
8. [https://shorooq.com/overview-kr](https://shorooq.com/overview-kr) — `en`, 348 tokens, 0 env hits
9. [https://shorooq.com/overview-de](https://shorooq.com/overview-de) — `de`, 705 tokens, 0 env hits
10. [https://shorooq.com/perspectives/the-new-middle-east-regional-strategy-and-the-outlook-for-mena-with-dr-vali-r-nasr](https://shorooq.com/perspectives/the-new-middle-east-regional-strategy-and-the-outlook-for-mena-with-dr-vali-r-nasr) — `en`, 1,083 tokens, 1 env hits — keywords: `environments`×1
11. [https://shorooq.com/perspectives/top-5-strategies-to-investing-in-private-companies-during-volatile-markets](https://shorooq.com/perspectives/top-5-strategies-to-investing-in-private-companies-during-volatile-markets) — `en`, 1,264 tokens, 0 env hits
12. [https://shorooq.com/portfolio](https://shorooq.com/portfolio) — `en`, 11,821 tokens, 14 env hits — keywords: `energy`×5, `climate`×4, `water`×2, `sustainable`×2, `environments`×1
13. [https://shorooq.com/principles](https://shorooq.com/principles) — `en`, 560 tokens, 0 env hits
14. [https://shorooq.com/perspectives](https://shorooq.com/perspectives) — `en`, 5,371 tokens, 6 env hits — keywords: `climate`×3, `energy`×1, `sustainable`×1, `carbon`×1
15. [https://shorooq.com/locations](https://shorooq.com/locations) — `en`, 369 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 7
- `energy` × 6
- `sustainable` × 5
- `environments` × 2
- `water` × 2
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
