# Word Count Report: https://www.canadaici.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, fr (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,831
- **env_word_count:** 10
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://www.canadaici.com/](https://www.canadaici.com/)
- `fr` → [https://www.canadaici.com/fr/](https://www.canadaici.com/fr/)

## Sources cited (pages crawled)

1. [https://canadaici.com/](https://canadaici.com/) — `en`, 720 tokens, 1 env hits — keywords: `environment`×1
2. [https://canadaici.com/esg](https://canadaici.com/esg) — `en`, 650 tokens, 2 env hits — keywords: `environmental`×2
3. [https://canadaici.com/about-us](https://canadaici.com/about-us) — `en`, 851 tokens, 0 env hits
4. [https://canadaici.com/experts/jamie-macinnes](https://canadaici.com/experts/jamie-macinnes) — `en`, 440 tokens, 1 env hits — keywords: `environment`×1
5. [https://canadaici.com/experts/jacob-hatch](https://canadaici.com/experts/jacob-hatch) — `en`, 490 tokens, 1 env hits — keywords: `environment`×1
6. [https://canadaici.com/experts/stephanie-gruhle](https://canadaici.com/experts/stephanie-gruhle) — `en`, 479 tokens, 0 env hits
7. [https://canadaici.com/experts/jennifer-nguyen](https://canadaici.com/experts/jennifer-nguyen) — `en`, 487 tokens, 2 env hits — keywords: `environment`×2
8. [https://canadaici.com/market-data](https://canadaici.com/market-data) — `en`, 355 tokens, 0 env hits
9. [https://canadaici.com/experts/jodi-godwin](https://canadaici.com/experts/jodi-godwin) — `en`, 417 tokens, 2 env hits — keywords: `energy`×1, `waste`×1
10. [https://canadaici.com/experts/tyler-hildebrand](https://canadaici.com/experts/tyler-hildebrand) — `en`, 432 tokens, 0 env hits
11. [https://canadaici.com/experts/zhen-liang](https://canadaici.com/experts/zhen-liang) — `en`, 418 tokens, 0 env hits
12. [https://canadaici.com/experts/andy-brar](https://canadaici.com/experts/andy-brar) — `en`, 465 tokens, 0 env hits
13. [https://canadaici.com/experts/alannah-hanrahan](https://canadaici.com/experts/alannah-hanrahan) — `en`, 583 tokens, 0 env hits
14. [https://canadaici.com/experts/patric-joly](https://canadaici.com/experts/patric-joly) — `en`, 529 tokens, 0 env hits
15. [https://canadaici.com/experts/evan-klutke](https://canadaici.com/experts/evan-klutke) — `en`, 515 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `environmental` × 2
- `energy` × 1
- `waste` × 1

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
