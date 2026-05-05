# Word Count Report: https://www.athletic.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,444
- **env_word_count:** 5
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://athletic.vc/](https://athletic.vc/)

## Sources cited (pages crawled)

1. [https://athletic.vc/](https://athletic.vc/) — `en`, 402 tokens, 1 env hits — keywords: `environments`×1
2. [https://athletic.vc/av-college](https://athletic.vc/av-college) — `en`, 1,721 tokens, 1 env hits — keywords: `environments`×1
3. [https://athletic.vc/gameplan](https://athletic.vc/gameplan) — `en`, 587 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
4. [https://athletic.vc/our-team/core-team](https://athletic.vc/our-team/core-team) — `en`, 42 tokens, 0 env hits
5. [https://athletic.vc/av-champions-fund](https://athletic.vc/av-champions-fund) — `en`, 87 tokens, 0 env hits
6. [https://athletic.vc/connect](https://athletic.vc/connect) — `en`, 103 tokens, 0 env hits
7. [https://athletic.vc/portfolio](https://athletic.vc/portfolio) — `en`, 5 tokens, 0 env hits
8. [https://athletic.vc/athlete](https://athletic.vc/athlete) — `en`, 513 tokens, 0 env hits
9. [https://athletic.vc/media](https://athletic.vc/media) — `en`, 226 tokens, 0 env hits
10. [https://athletic.vc/sunrise](https://athletic.vc/sunrise) — `en`, 20 tokens, 0 env hits
11. [https://athletic.vc/nutrition-resource](https://athletic.vc/nutrition-resource) — `en`, 9 tokens, 0 env hits
12. [https://athletic.vc/join-av-college](https://athletic.vc/join-av-college) — `en`, 1,631 tokens, 1 env hits — keywords: `environments`×1
13. [https://athletic.vc/av-community](https://athletic.vc/av-community) — `en`, 21 tokens, 0 env hits
14. [https://athletic.vc/our-team/advisors](https://athletic.vc/our-team/advisors) — `en`, 36 tokens, 0 env hits
15. [https://athletic.vc/our-team/investment-advisory-commitee](https://athletic.vc/our-team/investment-advisory-commitee) — `en`, 41 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 4
- `sustainable` × 1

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
