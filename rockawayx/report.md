# Word Count Report: https://www.rockawayx.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,295
- **env_word_count:** 2
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://rockawayx.com/](https://rockawayx.com/)

## Sources cited (pages crawled)

1. [https://rockawayx.com/](https://rockawayx.com/) — `en`, 387 tokens, 0 env hits
2. [https://rockawayx.com/team](https://rockawayx.com/team) — `en`, 103 tokens, 0 env hits
3. [https://rockawayx.com/insights](https://rockawayx.com/insights) — `en`, 303 tokens, 0 env hits
4. [https://rockawayx.com/funds](https://rockawayx.com/funds) — `en`, 359 tokens, 0 env hits
5. [https://rockawayx.com/liquidity](https://rockawayx.com/liquidity) — `en`, 386 tokens, 0 env hits
6. [https://rockawayx.com/infrastructure](https://rockawayx.com/infrastructure) — `en`, 470 tokens, 0 env hits
7. [https://rockawayx.com/investments](https://rockawayx.com/investments) — `en`, 61 tokens, 0 env hits
8. [https://rockawayx.com/style-guide](https://rockawayx.com/style-guide) — `en`, 162 tokens, 0 env hits
9. [https://rockawayx.com/newsletter](https://rockawayx.com/newsletter) — `en`, 66 tokens, 0 env hits
10. [https://rockawayx.com/whysolana](https://rockawayx.com/whysolana) — `en`, 269 tokens, 0 env hits
11. [https://rockawayx.com/why-solana-deck](https://rockawayx.com/why-solana-deck) — `en`, 106 tokens, 0 env hits
12. [https://rockawayx.com/zela](https://rockawayx.com/zela) — `en`, 786 tokens, 0 env hits
13. [https://rockawayx.com/vaults](https://rockawayx.com/vaults) — `en`, 542 tokens, 2 env hits — keywords: `sustainable`×2
14. [https://rockawayx.com/insight-categories/educational](https://rockawayx.com/insight-categories/educational) — `en`, 142 tokens, 0 env hits
15. [https://rockawayx.com/insight-categories/events](https://rockawayx.com/insight-categories/events) — `en`, 153 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2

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
