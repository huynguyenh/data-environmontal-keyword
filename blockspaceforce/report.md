# Word Count Report: https://www.blockspaceforce.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,730
- **env_word_count:** 5
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://blockspaceforce.com/](https://blockspaceforce.com/)

## Sources cited (pages crawled)

1. [https://blockspaceforce.com/](https://blockspaceforce.com/) — `en`, 289 tokens, 0 env hits
2. [https://blockspaceforce.com/aboutus](https://blockspaceforce.com/aboutus) — `en`, 251 tokens, 0 env hits
3. [https://blockspaceforce.com/blockstocks](https://blockspaceforce.com/blockstocks) — `en`, 2,080 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://blockspaceforce.com/research](https://blockspaceforce.com/research) — `en`, 394 tokens, 0 env hits
5. [https://blockspaceforce.com/bsf-store](https://blockspaceforce.com/bsf-store) — `en`, 52 tokens, 0 env hits
6. [https://blockspaceforce.com/press](https://blockspaceforce.com/press) — `en`, 312 tokens, 0 env hits
7. [https://blockspaceforce.com/portfolio](https://blockspaceforce.com/portfolio) — `en`, 64 tokens, 0 env hits
8. [https://blockspaceforce.com/crypto-treasury](https://blockspaceforce.com/crypto-treasury) — `?`, 0 tokens, 0 env hits
9. [https://blockspaceforce.com/glossary](https://blockspaceforce.com/glossary) — `en`, 675 tokens, 0 env hits
10. [https://blockspaceforce.com/follow-us](https://blockspaceforce.com/follow-us) — `en`, 4 tokens, 0 env hits
11. [https://blockspaceforce.com/research/a-cap-in-every-sector-why-financial-productization-will-eat-traditional-ops](https://blockspaceforce.com/research/a-cap-in-every-sector-why-financial-productization-will-eat-traditional-ops) — `en`, 1,047 tokens, 3 env hits — keywords: `energy`×2, `solar`×1
12. [https://blockspaceforce.com/research/from-etf-to-cap-the-next-evolution-of-crypto-market-access-products](https://blockspaceforce.com/research/from-etf-to-cap-the-next-evolution-of-crypto-market-access-products) — `en`, 962 tokens, 1 env hits — keywords: `watershed`×1
13. [https://blockspaceforce.com/research/what-are-cap-companies-crypto-asset-product-companies-explained](https://blockspaceforce.com/research/what-are-cap-companies-crypto-asset-product-companies-explained) — `en`, 1,009 tokens, 0 env hits
14. [https://blockspaceforce.com/crypto-asset-product-companies-caps](https://blockspaceforce.com/crypto-asset-product-companies-caps) — `en`, 277 tokens, 0 env hits
15. [https://blockspaceforce.com/research/insights-from-strategys-q3-earnings](https://blockspaceforce.com/research/insights-from-strategys-q3-earnings) — `en`, 1,314 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `sustainability` × 1
- `solar` × 1
- `watershed` × 1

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
