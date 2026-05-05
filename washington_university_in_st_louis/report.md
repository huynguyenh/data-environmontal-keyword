# Word Count Report: https://www.washu.edu

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,905
- **env_word_count:** 9
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://washu.edu/](https://washu.edu/)

## Sources cited (pages crawled)

1. [https://washu.edu/](https://washu.edu/) — `en`, 271 tokens, 1 env hits — keywords: `climate`×1
2. [https://washu.edu/about-washu/university-policies](https://washu.edu/about-washu/university-policies) — `en`, 154 tokens, 0 env hits
3. [https://washu.edu/about-washu](https://washu.edu/about-washu) — `en`, 283 tokens, 0 env hits
4. [https://washu.edu/about-washu/university-leadership/deans](https://washu.edu/about-washu/university-leadership/deans) — `en`, 158 tokens, 0 env hits
5. [https://washu.edu/about-washu/our-mission-and-vision](https://washu.edu/about-washu/our-mission-and-vision) — `en`, 440 tokens, 2 env hits — keywords: `environment`×2
6. [https://washu.edu/about-washu/locations-and-maps](https://washu.edu/about-washu/locations-and-maps) — `en`, 302 tokens, 0 env hits
7. [https://washu.edu/about-washu/audited-financial-statements](https://washu.edu/about-washu/audited-financial-statements) — `en`, 147 tokens, 0 env hits
8. [https://washu.edu/about-washu/university-facts](https://washu.edu/about-washu/university-facts) — `en`, 1,390 tokens, 6 env hits — keywords: `energy`×2, `environment`×1, `sustainable`×1, `environmental`×1, `emissions`×1
9. [https://washu.edu/about-washu/university-leadership/university-council](https://washu.edu/about-washu/university-leadership/university-council) — `en`, 496 tokens, 0 env hits
10. [https://washu.edu/about-washu/history-and-traditions/past-chancellors](https://washu.edu/about-washu/history-and-traditions/past-chancellors) — `en`, 153 tokens, 0 env hits
11. [https://washu.edu/about-washu/our-campuses/campus-stores](https://washu.edu/about-washu/our-campuses/campus-stores) — `en`, 166 tokens, 0 env hits
12. [https://washu.edu/about-washu/our-campuses/danforth-campus](https://washu.edu/about-washu/our-campuses/danforth-campus) — `en`, 212 tokens, 0 env hits
13. [https://washu.edu/about-washu/university-leadership](https://washu.edu/about-washu/university-leadership) — `en`, 387 tokens, 0 env hits
14. [https://washu.edu/about-washu/history-and-traditions](https://washu.edu/about-washu/history-and-traditions) — `en`, 1,067 tokens, 0 env hits
15. [https://washu.edu/about-washu/university-leadership/cabinet](https://washu.edu/about-washu/university-leadership/cabinet) — `en`, 279 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `energy` × 2
- `climate` × 1
- `sustainable` × 1
- `environmental` × 1
- `emissions` × 1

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
