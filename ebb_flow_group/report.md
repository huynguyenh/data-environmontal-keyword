# Word Count Report: https://www.ebbflowgroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,440
- **env_word_count:** 9
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://ebbflowgroup.com/](https://ebbflowgroup.com/)

## Sources cited (pages crawled)

1. [https://ebbflowgroup.com/](https://ebbflowgroup.com/) — `en`, 296 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://ebbflowgroup.com/values](https://ebbflowgroup.com/values) — `en`, 204 tokens, 0 env hits
3. [https://ebbflowgroup.com/about-us](https://ebbflowgroup.com/about-us) — `en`, 273 tokens, 2 env hits — keywords: `sustainable`×2
4. [https://ebbflowgroup.com/concepts](https://ebbflowgroup.com/concepts) — `en`, 189 tokens, 0 env hits
5. [https://ebbflowgroup.com/events](https://ebbflowgroup.com/events) — `en`, 284 tokens, 0 env hits
6. [https://ebbflowgroup.com/press](https://ebbflowgroup.com/press) — `en`, 786 tokens, 0 env hits
7. [https://ebbflowgroup.com/concepts/carlitos](https://ebbflowgroup.com/concepts/carlitos) — `en`, 234 tokens, 0 env hits
8. [https://ebbflowgroup.com/concepts/willow-asian-contemporary-dining](https://ebbflowgroup.com/concepts/willow-asian-contemporary-dining) — `en`, 254 tokens, 1 env hits — keywords: `natural`×1
9. [https://ebbflowgroup.com/concepts/casa-vostra](https://ebbflowgroup.com/concepts/casa-vostra) — `en`, 218 tokens, 2 env hits — keywords: `natural`×1, `preservatives`×1
10. [https://ebbflowgroup.com/concepts/chin-mee-chin](https://ebbflowgroup.com/concepts/chin-mee-chin) — `en`, 303 tokens, 1 env hits — keywords: `preserve`×1
11. [https://ebbflowgroup.com/concepts/temper](https://ebbflowgroup.com/concepts/temper) — `en`, 173 tokens, 0 env hits
12. [https://ebbflowgroup.com/concepts/curlys](https://ebbflowgroup.com/concepts/curlys) — `en`, 191 tokens, 0 env hits
13. [https://ebbflowgroup.com/concepts/ungrafted-vines](https://ebbflowgroup.com/concepts/ungrafted-vines) — `en`, 228 tokens, 0 env hits
14. [https://ebbflowgroup.com/concepts/firebird-by-suetomi](https://ebbflowgroup.com/concepts/firebird-by-suetomi) — `en`, 207 tokens, 0 env hits
15. [https://ebbflowgroup.com/post/a-new-brigade-young-chefs-to-watch-in-singapore](https://ebbflowgroup.com/post/a-new-brigade-young-chefs-to-watch-in-singapore) — `en`, 600 tokens, 2 env hits — keywords: `environment`×1, `energy`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `natural` × 2
- `preservatives` × 1
- `preserve` × 1
- `environment` × 1
- `energy` × 1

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
