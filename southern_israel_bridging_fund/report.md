# Word Count Report: https://www.sibf.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,230
- **env_word_count:** 14
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://sibf.vc/](https://sibf.vc/)

## Sources cited (pages crawled)

1. [https://sibf.vc/](https://sibf.vc/) — `en`, 3,848 tokens, 6 env hits — keywords: `energy`×4, `natural`×1, `solar`×1
2. [https://sibf.vc/portuguese](https://sibf.vc/portuguese) — `pt`, 4,486 tokens, 3 env hits — keywords: `solar`×1, `sustainable`×1, `energy`×1
3. [https://sibf.vc/news](https://sibf.vc/news) — `en`, 268 tokens, 2 env hits — keywords: `emissions`×1, `sustainable`×1
4. [https://sibf.vc/elementor-301](https://sibf.vc/elementor-301) — `en`, 375 tokens, 0 env hits
5. [https://sibf.vc/elementor-370](https://sibf.vc/elementor-370) — `en`, 636 tokens, 0 env hits
6. [https://sibf.vc/%d7%99%d7%95%d7%9c%d7%99-2020](https://sibf.vc/%d7%99%d7%95%d7%9c%d7%99-2020) — `en`, 512 tokens, 3 env hits — keywords: `energy`×2, `solar`×1
7. [https://sibf.vc/nanox-security](https://sibf.vc/nanox-security) — `en`, 10 tokens, 0 env hits
8. [https://sibf.vc/elementor-1834](https://sibf.vc/elementor-1834) — `he`, 5 tokens, 0 env hits
9. [https://sibf.vc/cyber-food-gritech](https://sibf.vc/cyber-food-gritech) — `en`, 164 tokens, 0 env hits
10. [https://sibf.vc/super-website](https://sibf.vc/super-website) — `de`, 3 tokens, 0 env hits
11. [https://sibf.vc/sketch](https://sibf.vc/sketch) — `en`, 374 tokens, 0 env hits
12. [https://sibf.vc/investors](https://sibf.vc/investors) — `en`, 374 tokens, 0 env hits
13. [https://sibf.vc/invest](https://sibf.vc/invest) — `en`, 374 tokens, 0 env hits
14. [https://sibf.vc/news/petah-tikva-ev-start-up-to-open-india-factory](https://sibf.vc/news/petah-tikva-ev-start-up-to-open-india-factory) — `en`, 421 tokens, 0 env hits
15. [https://sibf.vc/news/%d7%94%d7%a1%d7%98%d7%90%d7%a8%d7%98-%d7%90%d7%a4-evrideo-%d7%a9%d7%a4%d7%99%d7%aa%d7%97-%d7%a4%d7%9c%d7%98%d7%a4%d7%95%d7%a8%d7%9e%d7%aa-%d7%a9%d7%99%d7%93%d7%95%d7%a8-%d7%91%d7%a2%d7%a0%d7%9f](https://sibf.vc/news/%d7%94%d7%a1%d7%98%d7%90%d7%a8%d7%98-%d7%90%d7%a4-evrideo-%d7%a9%d7%a4%d7%99%d7%aa%d7%97-%d7%a4%d7%9c%d7%98%d7%a4%d7%95%d7%a8%d7%9e%d7%aa-%d7%a9%d7%99%d7%93%d7%95%d7%a8-%d7%91%d7%a2%d7%a0%d7%9f) — `en`, 380 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 7
- `solar` × 3
- `sustainable` × 2
- `natural` × 1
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
