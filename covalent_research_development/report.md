# Word Count Report: https://www.covalenthq.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,065
- **env_word_count:** 14
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://covalenthq.com/](https://covalenthq.com/)

## Sources cited (pages crawled)

1. [https://covalenthq.com/](https://covalenthq.com/) — `en`, 258 tokens, 0 env hits
2. [https://covalenthq.com/products/light-client](https://covalenthq.com/products/light-client) — `en`, 658 tokens, 1 env hits — keywords: `preserve`×1
3. [https://covalenthq.com/blog](https://covalenthq.com/blog) — `en`, 1,586 tokens, 6 env hits — keywords: `sustainable`×2, `emissions`×2, `preserving`×1, `preserve`×1
4. [https://covalenthq.com/press](https://covalenthq.com/press) — `en`, 1,439 tokens, 0 env hits
5. [https://covalenthq.com/staking](https://covalenthq.com/staking) — `en`, 266 tokens, 0 env hits
6. [https://covalenthq.com/ecosystem](https://covalenthq.com/ecosystem) — `en`, 68 tokens, 0 env hits
7. [https://covalenthq.com/docs](https://covalenthq.com/docs) — `en`, 648 tokens, 1 env hits — keywords: `emission`×1
8. [https://covalenthq.com/team](https://covalenthq.com/team) — `en`, 109 tokens, 0 env hits
9. [https://covalenthq.com/products/ethereum-wayback-machine](https://covalenthq.com/products/ethereum-wayback-machine) — `en`, 151 tokens, 0 env hits
10. [https://covalenthq.com/products/light-client/rewards](https://covalenthq.com/products/light-client/rewards) — `en`, 57 tokens, 0 env hits
11. [https://covalenthq.com/airdrops](https://covalenthq.com/airdrops) — `en`, 104 tokens, 0 env hits
12. [https://covalenthq.com/docs/cxt/staking-guide](https://covalenthq.com/docs/cxt/staking-guide) — `en`, 1,114 tokens, 1 env hits — keywords: `emission`×1
13. [https://covalenthq.com/docs/cxt/tokenomics](https://covalenthq.com/docs/cxt/tokenomics) — `en`, 691 tokens, 3 env hits — keywords: `emission`×1, `sustainability`×1, `emissions`×1
14. [https://covalenthq.com/docs/resources/audits](https://covalenthq.com/docs/resources/audits) — `en`, 367 tokens, 1 env hits — keywords: `emission`×1
15. [https://covalenthq.com/docs/nodes/overview](https://covalenthq.com/docs/nodes/overview) — `en`, 549 tokens, 1 env hits — keywords: `emission`×1

## Env-word breakdown (matched, in original language)

- `emission` × 5
- `emissions` × 3
- `preserve` × 2
- `sustainable` × 2
- `preserving` × 1
- `sustainability` × 1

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
