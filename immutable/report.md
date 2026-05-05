# Word Count Report: https://www.immutable.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,270
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://immutable.com/](https://immutable.com/)

## Sources cited (pages crawled)

1. [https://immutable.com/](https://immutable.com/) — `en`, 670 tokens, 0 env hits
2. [https://immutable.com/about-us](https://immutable.com/about-us) — `en`, 189 tokens, 0 env hits
3. [https://immutable.com/blog](https://immutable.com/blog) — `en`, 344 tokens, 0 env hits
4. [https://immutable.com/attribution](https://immutable.com/attribution) — `en`, 816 tokens, 0 env hits
5. [https://immutable.com/free-demo](https://immutable.com/free-demo) — `en`, 5 tokens, 0 env hits
6. [https://immutable.com/engage](https://immutable.com/engage) — `en`, 1,005 tokens, 0 env hits
7. [https://immutable.com/trust](https://immutable.com/trust) — `en`, 764 tokens, 0 env hits
8. [https://immutable.com/social](https://immutable.com/social) — `en`, 611 tokens, 0 env hits
9. [https://immutable.com/audienceiq](https://immutable.com/audienceiq) — `en`, 2,026 tokens, 0 env hits
10. [https://immutable.com/chain](https://immutable.com/chain) — `en`, 449 tokens, 0 env hits
11. [https://immutable.com/conversion-funnel](https://immutable.com/conversion-funnel) — `en`, 818 tokens, 0 env hits
12. [https://immutable.com/passport](https://immutable.com/passport) — `en`, 535 tokens, 0 env hits
13. [https://immutable.com/product](https://immutable.com/product) — `en`, 794 tokens, 0 env hits
14. [https://immutable.com/insights](https://immutable.com/insights) — `en`, 239 tokens, 0 env hits
15. [https://immutable.com/audienceiq/apply](https://immutable.com/audienceiq/apply) — `en`, 5 tokens, 0 env hits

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
