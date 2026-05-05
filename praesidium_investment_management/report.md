# Word Count Report: https://www.praesidiumim.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,359
- **env_word_count:** 2
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://praesidiumim.com/](https://praesidiumim.com/)

## Sources cited (pages crawled)

1. [https://praesidiumim.com/](https://praesidiumim.com/) — `en`, 260 tokens, 1 env hits — keywords: `waters`×1
2. [https://praesidiumim.com/values](https://praesidiumim.com/values) — `en`, 209 tokens, 0 env hits
3. [https://praesidiumim.com/our-team](https://praesidiumim.com/our-team) — `en`, 1,335 tokens, 0 env hits
4. [https://praesidiumim.com/212-821-1490](https://praesidiumim.com/212-821-1490) — `?`, 0 tokens, 0 env hits
5. [https://praesidiumim.com/media-public-information](https://praesidiumim.com/media-public-information) — `en`, 45 tokens, 0 env hits
6. [https://praesidiumim.com/strategy](https://praesidiumim.com/strategy) — `en`, 424 tokens, 1 env hits — keywords: `waters`×1
7. [https://praesidiumim.com/team/caitlin-tennant](https://praesidiumim.com/team/caitlin-tennant) — `en`, 116 tokens, 0 env hits
8. [https://praesidiumim.com/team/john-scott](https://praesidiumim.com/team/john-scott) — `en`, 129 tokens, 0 env hits
9. [https://praesidiumim.com/team/kevin-oram](https://praesidiumim.com/team/kevin-oram) — `en`, 129 tokens, 0 env hits
10. [https://praesidiumim.com/team/peter-uddo](https://praesidiumim.com/team/peter-uddo) — `en`, 145 tokens, 0 env hits
11. [https://praesidiumim.com/team/alexandra-king](https://praesidiumim.com/team/alexandra-king) — `en`, 72 tokens, 0 env hits
12. [https://praesidiumim.com/team/gregory-sih](https://praesidiumim.com/team/gregory-sih) — `en`, 167 tokens, 0 env hits
13. [https://praesidiumim.com/team/imran-halani](https://praesidiumim.com/team/imran-halani) — `en`, 120 tokens, 0 env hits
14. [https://praesidiumim.com/team/jessica-minio](https://praesidiumim.com/team/jessica-minio) — `en`, 112 tokens, 0 env hits
15. [https://praesidiumim.com/team/amy-witherspoon](https://praesidiumim.com/team/amy-witherspoon) — `en`, 96 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waters` × 2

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
