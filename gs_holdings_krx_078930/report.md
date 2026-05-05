# Word Count Report: https://www.gs.co.kr

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,837
- **env_word_count:** 28
- **env_orientation_raw:** 0.99%

## Multi-language alternates declared by site

- `en` → [https://gs.co.kr/](https://gs.co.kr/)

## Sources cited (pages crawled)

1. [https://gs.co.kr/](https://gs.co.kr/) — `da`, 2 tokens, 0 env hits
2. [https://gs.co.kr/ko/about-gs](https://gs.co.kr/ko/about-gs) — `ko`, 66 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://gs.co.kr/ko/sustainability/strategy](https://gs.co.kr/ko/sustainability/strategy) — `ko`, 130 tokens, 1 env hits — keywords: `environment`×1
4. [https://gs.co.kr/ko/sustainability/esg](https://gs.co.kr/ko/sustainability/esg) — `ko`, 103 tokens, 0 env hits
5. [https://gs.co.kr/ko/sustainability/esg/governance](https://gs.co.kr/ko/sustainability/esg/governance) — `ko`, 251 tokens, 0 env hits
6. [https://gs.co.kr/ko/sustainability/ethics](https://gs.co.kr/ko/sustainability/ethics) — `ko`, 22 tokens, 0 env hits
7. [https://gs.co.kr/ko/about-gs/subsidiaries](https://gs.co.kr/ko/about-gs/subsidiaries) — `ko`, 144 tokens, 1 env hits — keywords: `recycling`×1
8. [https://gs.co.kr/ko/about-gs/leadership](https://gs.co.kr/ko/about-gs/leadership) — `ko`, 78 tokens, 0 env hits
9. [https://gs.co.kr/ko/about-gs/history](https://gs.co.kr/ko/about-gs/history) — `ko`, 1,290 tokens, 3 env hits — keywords: `energy`×2, `carbon`×1
10. [https://gs.co.kr/ko/sustainability/reports](https://gs.co.kr/ko/sustainability/reports) — `ko`, 39 tokens, 0 env hits
11. [https://gs.co.kr/ko/sustainability/esg/environment](https://gs.co.kr/ko/sustainability/esg/environment) — `ko`, 42 tokens, 0 env hits
12. [https://gs.co.kr/ko/sustainability/esg/social](https://gs.co.kr/ko/sustainability/esg/social) — `ko`, 37 tokens, 0 env hits
13. [https://gs.co.kr/ko/sustainability/ethics/information](https://gs.co.kr/ko/sustainability/ethics/information) — `ko`, 10 tokens, 0 env hits
14. [https://gs.co.kr/ko/sustainability/ethics/report](https://gs.co.kr/ko/sustainability/ethics/report) — `ko`, 10 tokens, 0 env hits
15. [https://gs.co.kr/en/about-gs](https://gs.co.kr/en/about-gs) — `en`, 613 tokens, 22 env hits — keywords: `energy`×6, `sustainable`×5, `sustainability`×5, `environmental`×3, `environments`×1, `eco-friendly`×1, `climate`×1

## Env-word breakdown (matched, in original language)

- `energy` × 8
- `sustainability` × 6
- `sustainable` × 5
- `environmental` × 3
- `environment` × 1
- `recycling` × 1
- `carbon` × 1
- `environments` × 1
- `eco-friendly` × 1
- `climate` × 1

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
