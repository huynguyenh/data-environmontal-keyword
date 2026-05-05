# Word Count Report: https://venturesquare.net

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 10,760
- **env_word_count:** 12
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `ko` → [https://venturesquare.net/](https://venturesquare.net/)

## Sources cited (pages crawled)

1. [https://venturesquare.net/](https://venturesquare.net/) — `ko`, 167 tokens, 0 env hits
2. [https://venturesquare.net/1080106](https://venturesquare.net/1080106) — `en`, 1,155 tokens, 1 env hits — keywords: `natural`×1
3. [https://venturesquare.net/1079889](https://venturesquare.net/1079889) — `en`, 875 tokens, 0 env hits
4. [https://venturesquare.net/1080166](https://venturesquare.net/1080166) — `en`, 1,187 tokens, 1 env hits — keywords: `environment`×1
5. [https://venturesquare.net/1079997](https://venturesquare.net/1079997) — `en`, 1,009 tokens, 3 env hits — keywords: `environment`×1, `environments`×1, `sustainable`×1
6. [https://venturesquare.net/1080259](https://venturesquare.net/1080259) — `en`, 1,134 tokens, 1 env hits — keywords: `environment`×1
7. [https://venturesquare.net/application/%ec%b0%bd%ec%97%85%ea%b5%90%ec%9c%a1](https://venturesquare.net/application/%ec%b0%bd%ec%97%85%ea%b5%90%ec%9c%a1) — `ko`, 91 tokens, 0 env hits
8. [https://venturesquare.net/announcement/1080026](https://venturesquare.net/announcement/1080026) — `ko`, 89 tokens, 0 env hits
9. [https://venturesquare.net/application/%ec%82%ac%ec%97%85%ed%99%94](https://venturesquare.net/application/%ec%82%ac%ec%97%85%ed%99%94) — `ko`, 101 tokens, 0 env hits
10. [https://venturesquare.net/1080056](https://venturesquare.net/1080056) — `en`, 1,371 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
11. [https://venturesquare.net/application/%ec%a0%95%ec%b1%85%ec%9e%90%ea%b8%88](https://venturesquare.net/application/%ec%a0%95%ec%b1%85%ec%9e%90%ea%b8%88) — `ko`, 81 tokens, 0 env hits
12. [https://venturesquare.net/announcement/1080034](https://venturesquare.net/announcement/1080034) — `ko`, 33 tokens, 0 env hits
13. [https://venturesquare.net/announcement/1080027](https://venturesquare.net/announcement/1080027) — `ko`, 56 tokens, 0 env hits
14. [https://venturesquare.net/1079981](https://venturesquare.net/1079981) — `en`, 996 tokens, 4 env hits — keywords: `energy`×4
15. [https://venturesquare.net/1078926](https://venturesquare.net/1078926) — `en`, 2,415 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `energy` × 4
- `sustainable` × 2
- `natural` × 1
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
