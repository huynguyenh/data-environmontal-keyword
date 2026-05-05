# Word Count Report: https://www.avevai.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,743
- **env_word_count:** 28
- **env_orientation_raw:** 0.59%

## Multi-language alternates declared by site

- `en` → [https://avevai.com/](https://avevai.com/)

## Sources cited (pages crawled)

1. [https://avevai.com/](https://avevai.com/) — `en`, 111 tokens, 0 env hits
2. [https://avevai.com/about-us](https://avevai.com/about-us) — `en`, 134 tokens, 0 env hits
3. [https://avevai.com/products](https://avevai.com/products) — `en`, 128 tokens, 0 env hits
4. [https://avevai.com/battery-pack-solution](https://avevai.com/battery-pack-solution) — `en`, 273 tokens, 0 env hits
5. [https://avevai.com/services](https://avevai.com/services) — `en`, 189 tokens, 1 env hits — keywords: `energy`×1
6. [https://avevai.com/gems-technology](https://avevai.com/gems-technology) — `en`, 561 tokens, 21 env hits — keywords: `energy`×17, `wasted`×1, `waste`×1, `sustainability`×1, `sustainable`×1
7. [https://avevai.com/e-mobility-consulting](https://avevai.com/e-mobility-consulting) — `en`, 250 tokens, 0 env hits
8. [https://avevai.com/work-with-us](https://avevai.com/work-with-us) — `en`, 270 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://avevai.com/alfie](https://avevai.com/alfie) — `en`, 206 tokens, 0 env hits
10. [https://avevai.com/fleet-managment](https://avevai.com/fleet-managment) — `en`, 185 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://avevai.com/iona-xs](https://avevai.com/iona-xs) — `en`, 609 tokens, 3 env hits — keywords: `air`×2, `energy`×1
12. [https://avevai.com/data-protection-notice](https://avevai.com/data-protection-notice) — `en`, 1,452 tokens, 0 env hits
13. [https://avevai.com/iona-3-3w](https://avevai.com/iona-3-3w) — `en`, 67 tokens, 0 env hits
14. [https://avevai.com/avevai-a12-a10](https://avevai.com/avevai-a12-a10) — `en`, 247 tokens, 1 env hits — keywords: `energy`×1
15. [https://avevai.com/iona-xl](https://avevai.com/iona-xl) — `en`, 61 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 20
- `sustainability` × 2
- `sustainable` × 2
- `air` × 2
- `wasted` × 1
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
