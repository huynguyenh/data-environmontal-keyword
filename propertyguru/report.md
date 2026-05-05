# Word Count Report: https://www.propertygurugroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,934
- **env_word_count:** 32
- **env_orientation_raw:** 0.81%

## Multi-language alternates declared by site

- `en` → [https://propertygurugroup.com/](https://propertygurugroup.com/)

## Sources cited (pages crawled)

1. [https://propertygurugroup.com/](https://propertygurugroup.com/) — `en`, 305 tokens, 4 env hits — keywords: `sustainable`×3, `sustainability`×1
2. [https://propertygurugroup.com/about-us](https://propertygurugroup.com/about-us) — `en`, 263 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
3. [https://propertygurugroup.com/sustainability](https://propertygurugroup.com/sustainability) — `en`, 468 tokens, 18 env hits — keywords: `sustainable`×8, `climate`×4, `sustainability`×2, `energy`×2, `natural`×1, `carbon`×1
4. [https://propertygurugroup.com/about-us/leaders](https://propertygurugroup.com/about-us/leaders) — `en`, 117 tokens, 0 env hits
5. [https://propertygurugroup.com/about-us/journey](https://propertygurugroup.com/about-us/journey) — `en`, 226 tokens, 0 env hits
6. [https://propertygurugroup.com/about-us/leaders/lewis-ng](https://propertygurugroup.com/about-us/leaders/lewis-ng) — `en`, 279 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://propertygurugroup.com/about-us/leaders/ruth-kerr](https://propertygurugroup.com/about-us/leaders/ruth-kerr) — `en`, 335 tokens, 1 env hits — keywords: `environment`×1
8. [https://propertygurugroup.com/about-us/leaders/yi-wei-ang](https://propertygurugroup.com/about-us/leaders/yi-wei-ang) — `en`, 238 tokens, 0 env hits
9. [https://propertygurugroup.com/about-us/leaders/disha-goenka-das](https://propertygurugroup.com/about-us/leaders/disha-goenka-das) — `en`, 369 tokens, 2 env hits — keywords: `sustainability`×1, `environmental`×1
10. [https://propertygurugroup.com/about-us/leaders/joe-dische](https://propertygurugroup.com/about-us/leaders/joe-dische) — `en`, 193 tokens, 0 env hits
11. [https://propertygurugroup.com/about-us/leaders/lu-yao](https://propertygurugroup.com/about-us/leaders/lu-yao) — `en`, 286 tokens, 0 env hits
12. [https://propertygurugroup.com/about-us/leaders/duong-bach](https://propertygurugroup.com/about-us/leaders/duong-bach) — `en`, 264 tokens, 0 env hits
13. [https://propertygurugroup.com/about-us/leaders/vic-sithasanan](https://propertygurugroup.com/about-us/leaders/vic-sithasanan) — `en`, 236 tokens, 0 env hits
14. [https://propertygurugroup.com/about-us/our-leadership](https://propertygurugroup.com/about-us/our-leadership) — `en`, 117 tokens, 0 env hits
15. [https://propertygurugroup.com/newsroom/inspiring-informed-decisions-through-our-sustainability-efforts](https://propertygurugroup.com/newsroom/inspiring-informed-decisions-through-our-sustainability-efforts) — `en`, 238 tokens, 4 env hits — keywords: `sustainability`×2, `sustainable`×1, `climate`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 14
- `sustainability` × 7
- `climate` × 5
- `energy` × 2
- `natural` × 1
- `carbon` × 1
- `environment` × 1
- `environmental` × 1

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
