# Word Count Report: https://www.influxgroup.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,643
- **env_word_count:** 7
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://influxgroup.io/](https://influxgroup.io/)

## Sources cited (pages crawled)

1. [https://influxgroup.io/](https://influxgroup.io/) — `en`, 1,660 tokens, 4 env hits — keywords: `natural`×2, `sustainable`×1, `solara`×1
2. [https://influxgroup.io/about](https://influxgroup.io/about) — `en`, 122 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://influxgroup.io/what-history-has-to-say-about-the-web3](https://influxgroup.io/what-history-has-to-say-about-the-web3) — `en`, 655 tokens, 0 env hits
4. [https://influxgroup.io/services](https://influxgroup.io/services) — `en`, 163 tokens, 0 env hits
5. [https://influxgroup.io/blog](https://influxgroup.io/blog) — `en`, 222 tokens, 0 env hits
6. [https://influxgroup.io/how-the-metaverse-will-change-the-world](https://influxgroup.io/how-the-metaverse-will-change-the-world) — `en`, 689 tokens, 1 env hits — keywords: `environments`×1
7. [https://influxgroup.io/1960-2](https://influxgroup.io/1960-2) — `en`, 561 tokens, 0 env hits
8. [https://influxgroup.io/how-to-profit-during-a-crypto-winter](https://influxgroup.io/how-to-profit-during-a-crypto-winter) — `en`, 751 tokens, 1 env hits — keywords: `climate`×1
9. [https://influxgroup.io/projects](https://influxgroup.io/projects) — `en`, 209 tokens, 0 env hits
10. [https://influxgroup.io/projects/phoebe-alexanders-new-acoustic-song](https://influxgroup.io/projects/phoebe-alexanders-new-acoustic-song) — `en`, 274 tokens, 0 env hits
11. [https://influxgroup.io/projects/how-we-changed-the-real-estate-industry-using-drones](https://influxgroup.io/projects/how-we-changed-the-real-estate-industry-using-drones) — `en`, 279 tokens, 0 env hits
12. [https://influxgroup.io/projects/on-the-set-of-joseph-knights-new-movie](https://influxgroup.io/projects/on-the-set-of-joseph-knights-new-movie) — `en`, 273 tokens, 0 env hits
13. [https://influxgroup.io/projects/esports-2020-competition-live-event](https://influxgroup.io/projects/esports-2020-competition-live-event) — `mixed`, 249 tokens, 0 env hits
14. [https://influxgroup.io/projects/behind-the-scene-of-purely-blue-music-video](https://influxgroup.io/projects/behind-the-scene-of-purely-blue-music-video) — `en`, 271 tokens, 0 env hits
15. [https://influxgroup.io/projects/new-york-morning-show-2020](https://influxgroup.io/projects/new-york-morning-show-2020) — `en`, 265 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `natural` × 2
- `solara` × 1
- `environments` × 1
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
