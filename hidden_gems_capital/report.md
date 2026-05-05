# Word Count Report: https://www.hiddengemscapitals.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** da
- **languages_available:** zh (primary: `zh`)
- **translated:** 0
- **total_word_count:** 12,264
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `zh` → [https://hiddengemscapitals.com/](https://hiddengemscapitals.com/)

## Sources cited (pages crawled)

1. [https://hiddengemscapitals.com/](https://hiddengemscapitals.com/) — `sv`, 484 tokens, 0 env hits
2. [https://hiddengemscapitals.com/about](https://hiddengemscapitals.com/about) — `sv`, 140 tokens, 0 env hits
3. [https://hiddengemscapitals.com/book](https://hiddengemscapitals.com/book) — `da`, 780 tokens, 0 env hits
4. [https://hiddengemscapitals.com/sitemap.xml](https://hiddengemscapitals.com/sitemap.xml) — `?`, 0 tokens, 0 env hits
5. [https://hiddengemscapitals.com/book/article-117](https://hiddengemscapitals.com/book/article-117) — `da`, 833 tokens, 0 env hits
6. [https://hiddengemscapitals.com/tags](https://hiddengemscapitals.com/tags) — `da`, 144 tokens, 0 env hits
7. [https://hiddengemscapitals.com/book/2023-11-15-3-12](https://hiddengemscapitals.com/book/2023-11-15-3-12) — `sv`, 846 tokens, 0 env hits
8. [https://hiddengemscapitals.com/book/china-spacewalk-shenzhou18](https://hiddengemscapitals.com/book/china-spacewalk-shenzhou18) — `mixed`, 2,649 tokens, 0 env hits
9. [https://hiddengemscapitals.com/book/2](https://hiddengemscapitals.com/book/2) — `sv`, 742 tokens, 0 env hits
10. [https://hiddengemscapitals.com/book/3](https://hiddengemscapitals.com/book/3) — `sv`, 145 tokens, 0 env hits
11. [https://hiddengemscapitals.com/book/10-27-x-117](https://hiddengemscapitals.com/book/10-27-x-117) — `sv`, 917 tokens, 0 env hits
12. [https://hiddengemscapitals.com/book/2024-5-21-117](https://hiddengemscapitals.com/book/2024-5-21-117) — `da`, 699 tokens, 0 env hits
13. [https://hiddengemscapitals.com/book/us-california-fire-spread-attention-new-novel-survive-fire](https://hiddengemscapitals.com/book/us-california-fire-spread-attention-new-novel-survive-fire) — `da`, 794 tokens, 0 env hits
14. [https://hiddengemscapitals.com/book/beijing-rain-metro-closed-red-warning-117](https://hiddengemscapitals.com/book/beijing-rain-metro-closed-red-warning-117) — `da`, 837 tokens, 0 env hits
15. [https://hiddengemscapitals.com/book/us-federal-express-package-lost-industry-shake-regulators-investigating](https://hiddengemscapitals.com/book/us-federal-express-package-lost-industry-shake-regulators-investigating) — `mixed`, 2,254 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
