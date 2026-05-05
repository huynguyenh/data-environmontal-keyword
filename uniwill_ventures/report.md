# Word Count Report: https://www.uniwillventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,800
- **env_word_count:** 21
- **env_orientation_raw:** 1.17%

## Multi-language alternates declared by site

- `en` → [https://uniwillventures.com/](https://uniwillventures.com/)

## Sources cited (pages crawled)

1. [https://uniwillventures.com/](https://uniwillventures.com/) — `en`, 120 tokens, 0 env hits
2. [https://uniwillventures.com/about](https://uniwillventures.com/about) — `en`, 266 tokens, 5 env hits — keywords: `waste`×1, `environmental`×1, `climate`×1, `water`×1, `pollution`×1
3. [https://uniwillventures.com/press](https://uniwillventures.com/press) — `en`, 12 tokens, 0 env hits
4. [https://uniwillventures.com/team](https://uniwillventures.com/team) — `en`, 398 tokens, 1 env hits — keywords: `environmental`×1
5. [https://uniwillventures.com/investments](https://uniwillventures.com/investments) — `en`, 54 tokens, 1 env hits — keywords: `environment`×1
6. [https://uniwillventures.com/junzi](https://uniwillventures.com/junzi) — `en`, 98 tokens, 0 env hits
7. [https://uniwillventures.com/solaracess](https://uniwillventures.com/solaracess) — `en`, 86 tokens, 13 env hits — keywords: `energy`×5, `solar`×4, `solaraccess`×2, `sustainability`×1, `sustainable`×1
8. [https://uniwillventures.com/arcus](https://uniwillventures.com/arcus) — `en`, 152 tokens, 0 env hits
9. [https://uniwillventures.com/lafayettecoffee](https://uniwillventures.com/lafayettecoffee) — `en`, 93 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://uniwillventures.com/equipmentshare](https://uniwillventures.com/equipmentshare) — `en`, 134 tokens, 0 env hits
11. [https://uniwillventures.com/ximalaya](https://uniwillventures.com/ximalaya) — `en`, 67 tokens, 0 env hits
12. [https://uniwillventures.com/delee](https://uniwillventures.com/delee) — `en`, 103 tokens, 0 env hits
13. [https://uniwillventures.com/cider](https://uniwillventures.com/cider) — `en`, 44 tokens, 0 env hits
14. [https://uniwillventures.com/soar-robotics](https://uniwillventures.com/soar-robotics) — `en`, 78 tokens, 0 env hits
15. [https://uniwillventures.com/supchina](https://uniwillventures.com/supchina) — `en`, 95 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `solar` × 4
- `environmental` × 2
- `solaraccess` × 2
- `sustainable` × 2
- `waste` × 1
- `climate` × 1
- `water` × 1
- `pollution` × 1
- `environment` × 1
- `sustainability` × 1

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
