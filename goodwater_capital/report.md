# Word Count Report: https://www.goodwatercap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,113
- **env_word_count:** 4
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://goodwatercap.com/](https://goodwatercap.com/)

## Sources cited (pages crawled)

1. [https://goodwatercap.com/](https://goodwatercap.com/) — `en`, 209 tokens, 0 env hits
2. [https://goodwatercap.com/about](https://goodwatercap.com/about) — `en`, 315 tokens, 0 env hits
3. [https://goodwatercap.com/portfolio](https://goodwatercap.com/portfolio) — `en`, 232 tokens, 0 env hits
4. [https://goodwatercap.com/sonar](https://goodwatercap.com/sonar) — `ko`, 25 tokens, 0 env hits
5. [https://goodwatercap.com/team](https://goodwatercap.com/team) — `en`, 65 tokens, 0 env hits
6. [https://goodwatercap.com/toss](https://goodwatercap.com/toss) — `en`, 599 tokens, 0 env hits
7. [https://goodwatercap.com/insights](https://goodwatercap.com/insights) — `en`, 290 tokens, 0 env hits
8. [https://goodwatercap.com/team/chi-hua-chien](https://goodwatercap.com/team/chi-hua-chien) — `en`, 257 tokens, 2 env hits — keywords: `water`×2
9. [https://goodwatercap.com/team/eric-kim](https://goodwatercap.com/team/eric-kim) — `en`, 168 tokens, 0 env hits
10. [https://goodwatercap.com/team/coddy-johnson](https://goodwatercap.com/team/coddy-johnson) — `en`, 209 tokens, 1 env hits — keywords: `environmental`×1
11. [https://goodwatercap.com/team/jin-oh](https://goodwatercap.com/team/jin-oh) — `en`, 176 tokens, 0 env hits
12. [https://goodwatercap.com/team/vivek-subramanian](https://goodwatercap.com/team/vivek-subramanian) — `en`, 161 tokens, 0 env hits
13. [https://goodwatercap.com/team/brooke-beck](https://goodwatercap.com/team/brooke-beck) — `en`, 173 tokens, 0 env hits
14. [https://goodwatercap.com/team/luis-echeverria](https://goodwatercap.com/team/luis-echeverria) — `en`, 112 tokens, 0 env hits
15. [https://goodwatercap.com/team/gaelen-hendrickson](https://goodwatercap.com/team/gaelen-hendrickson) — `en`, 122 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `water` × 2
- `environmental` × 1
- `natural` × 1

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
