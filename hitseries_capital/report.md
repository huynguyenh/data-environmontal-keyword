# Word Count Report: https://www.hitseries.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,303
- **env_word_count:** 31
- **env_orientation_raw:** 0.37%

## Multi-language alternates declared by site

- `en` → [https://hitseries.com/](https://hitseries.com/)

## Sources cited (pages crawled)

1. [https://hitseries.com/](https://hitseries.com/) — `en`, 998 tokens, 6 env hits — keywords: `energy`×3, `water`×1, `natural`×1, `climate`×1
2. [https://hitseries.com/about/diversity-and-inclusion](https://hitseries.com/about/diversity-and-inclusion) — `en`, 223 tokens, 3 env hits — keywords: `carbon`×3
3. [https://hitseries.com/about/greetings](https://hitseries.com/about/greetings) — `en`, 496 tokens, 3 env hits — keywords: `energy`×1, `carbon`×1, `water`×1
4. [https://hitseries.com/about](https://hitseries.com/about) — `ja`, 213 tokens, 0 env hits
5. [https://hitseries.com/about/talents](https://hitseries.com/about/talents) — `en`, 2,255 tokens, 5 env hits — keywords: `air`×5
6. [https://hitseries.com/about/leadership](https://hitseries.com/about/leadership) — `en`, 136 tokens, 0 env hits
7. [https://hitseries.com/about/identity](https://hitseries.com/about/identity) — `en`, 318 tokens, 0 env hits
8. [https://hitseries.com/about/interoception-and-performance-correlation](https://hitseries.com/about/interoception-and-performance-correlation) — `en`, 194 tokens, 0 env hits
9. [https://hitseries.com/about/genius-loci](https://hitseries.com/about/genius-loci) — `en`, 138 tokens, 0 env hits
10. [https://hitseries.com/vision/rise-and-fall-of-supernations](https://hitseries.com/vision/rise-and-fall-of-supernations) — `en`, 254 tokens, 2 env hits — keywords: `water`×1, `energy`×1
11. [https://hitseries.com/vision](https://hitseries.com/vision) — `en`, 252 tokens, 0 env hits
12. [https://hitseries.com/vision/acquisition-policy](https://hitseries.com/vision/acquisition-policy) — `ja`, 599 tokens, 2 env hits — keywords: `preservation`×2
13. [https://hitseries.com/vision/strategy](https://hitseries.com/vision/strategy) — `en`, 632 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://hitseries.com/vision/pace-maker](https://hitseries.com/vision/pace-maker) — `en`, 762 tokens, 1 env hits — keywords: `natural`×1
15. [https://hitseries.com/intangibles](https://hitseries.com/intangibles) — `en`, 833 tokens, 8 env hits — keywords: `carbon`×6, `energy`×1, `solar`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 10
- `energy` × 6
- `air` × 5
- `water` × 3
- `natural` × 2
- `preservation` × 2
- `climate` × 1
- `sustainable` × 1
- `solar` × 1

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
