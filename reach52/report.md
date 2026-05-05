# Word Count Report: https://www.reach52.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 27,298
- **env_word_count:** 40
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://reach52.com/](https://reach52.com/)

## Sources cited (pages crawled)

1. [https://reach52.com/](https://reach52.com/) — `en`, 224 tokens, 0 env hits
2. [https://reach52.com/t-c](https://reach52.com/t-c) — `en`, 1,485 tokens, 0 env hits
3. [https://reach52.com/join-us](https://reach52.com/join-us) — `en`, 220 tokens, 0 env hits
4. [https://reach52.com/consent](https://reach52.com/consent) — `en`, 1,872 tokens, 1 env hits — keywords: `natural`×1
5. [https://reach52.com/en-in-products-aneraze](https://reach52.com/en-in-products-aneraze) — `en`, 1,650 tokens, 1 env hits — keywords: `toxicity`×1
6. [https://reach52.com/en-in-products-xcloriz-mr](https://reach52.com/en-in-products-xcloriz-mr) — `en`, 4,398 tokens, 9 env hits — keywords: `toxicity`×6, `toxic`×2, `water`×1
7. [https://reach52.com/en-in-products-fevnix-650](https://reach52.com/en-in-products-fevnix-650) — `en`, 1,413 tokens, 3 env hits — keywords: `toxic`×2, `toxicity`×1
8. [https://reach52.com/en-in-products-xcloriz-p](https://reach52.com/en-in-products-xcloriz-p) — `en`, 1,797 tokens, 3 env hits — keywords: `toxicity`×3
9. [https://reach52.com/en-in-products-pepriz-d](https://reach52.com/en-in-products-pepriz-d) — `en`, 4,147 tokens, 6 env hits — keywords: `toxicity`×2, `toxic`×2, `water`×1, `toxicities`×1
10. [https://reach52.com/en-in-products-xcloriz-sp](https://reach52.com/en-in-products-xcloriz-sp) — `en`, 4,108 tokens, 10 env hits — keywords: `toxicity`×5, `toxic`×2, `natural`×2, `water`×1
11. [https://reach52.com/en-in-products-pepriz40](https://reach52.com/en-in-products-pepriz40) — `en`, 3,017 tokens, 4 env hits — keywords: `water`×1, `toxicity`×1, `toxicities`×1, `toxic`×1
12. [https://reach52.com/en-in-products-raniriz](https://reach52.com/en-in-products-raniriz) — `en`, 2,137 tokens, 2 env hits — keywords: `toxicity`×1, `toxic`×1
13. [https://reach52.com/india](https://reach52.com/india) — `en`, 293 tokens, 0 env hits
14. [https://reach52.com/growth-partners](https://reach52.com/growth-partners) — `en`, 537 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `toxicity` × 20
- `toxic` × 10
- `water` × 4
- `natural` × 3
- `toxicities` × 2
- `sustainable` × 1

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
