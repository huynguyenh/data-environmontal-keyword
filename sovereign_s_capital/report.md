# Word Count Report: https://www.sovereignscapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,919
- **env_word_count:** 9
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://sovereignscapital.com/](https://sovereignscapital.com/)

## Sources cited (pages crawled)

1. [https://sovereignscapital.com/](https://sovereignscapital.com/) — `en`, 619 tokens, 0 env hits
2. [https://sovereignscapital.com/markets/business-consulting-group](https://sovereignscapital.com/markets/business-consulting-group) — `en`, 1,145 tokens, 5 env hits — keywords: `preserving`×1, `waters`×1, `environment`×1, `environmental`×1, `preserve`×1
3. [https://sovereignscapital.com/private-resources](https://sovereignscapital.com/private-resources) — `en`, 195 tokens, 0 env hits
4. [https://sovereignscapital.com/team](https://sovereignscapital.com/team) — `en`, 682 tokens, 0 env hits
5. [https://sovereignscapital.com/markets/private-equity](https://sovereignscapital.com/markets/private-equity) — `en`, 766 tokens, 2 env hits — keywords: `preserve`×1, `sustainable`×1
6. [https://sovereignscapital.com/markets/real-estate](https://sovereignscapital.com/markets/real-estate) — `en`, 847 tokens, 1 env hits — keywords: `environments`×1
7. [https://sovereignscapital.com/markets/venture-capital](https://sovereignscapital.com/markets/venture-capital) — `en`, 1,309 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://sovereignscapital.com/markets/public-equity](https://sovereignscapital.com/markets/public-equity) — `en`, 407 tokens, 0 env hits
9. [https://sovereignscapital.com/markets/fund-of-funds-and-co-investing](https://sovereignscapital.com/markets/fund-of-funds-and-co-investing) — `en`, 855 tokens, 0 env hits
10. [https://sovereignscapital.com/markets/business-consulting-group/resources](https://sovereignscapital.com/markets/business-consulting-group/resources) — `en`, 16 tokens, 0 env hits
11. [https://sovereignscapital.com/markets/private-equity/resources](https://sovereignscapital.com/markets/private-equity/resources) — `en`, 15 tokens, 0 env hits
12. [https://sovereignscapital.com/markets/public-equity/resources](https://sovereignscapital.com/markets/public-equity/resources) — `en`, 15 tokens, 0 env hits
13. [https://sovereignscapital.com/markets/real-estate/resources](https://sovereignscapital.com/markets/real-estate/resources) — `en`, 15 tokens, 0 env hits
14. [https://sovereignscapital.com/markets/venture-capital/resources](https://sovereignscapital.com/markets/venture-capital/resources) — `en`, 15 tokens, 0 env hits
15. [https://sovereignscapital.com/markets/fund-of-funds-and-co-investing/resources](https://sovereignscapital.com/markets/fund-of-funds-and-co-investing/resources) — `en`, 18 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 2
- `sustainable` × 2
- `preserving` × 1
- `waters` × 1
- `environment` × 1
- `environmental` × 1
- `environments` × 1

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
