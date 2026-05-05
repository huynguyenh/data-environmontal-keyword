# Word Count Report: https://www.goodcapital.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,422
- **env_word_count:** 47
- **env_orientation_raw:** 0.41%

## Multi-language alternates declared by site

- `en` → [https://goodcapital.vc/](https://goodcapital.vc/)

## Sources cited (pages crawled)

1. [https://goodcapital.vc/](https://goodcapital.vc/) — `en`, 1,067 tokens, 1 env hits — keywords: `preserving`×1
2. [https://goodcapital.vc/gc-blog/how-to-deliver-an-impact](https://goodcapital.vc/gc-blog/how-to-deliver-an-impact) — `en`, 1,970 tokens, 2 env hits — keywords: `eco-friendly`×1, `waste`×1
3. [https://goodcapital.vc/gc-blog/indias-rooftop-solar-mission](https://goodcapital.vc/gc-blog/indias-rooftop-solar-mission) — `en`, 958 tokens, 34 env hits — keywords: `solar`×30, `energy`×2, `air`×1, `water`×1
4. [https://goodcapital.vc/about](https://goodcapital.vc/about) — `en`, 344 tokens, 0 env hits
5. [https://goodcapital.vc/gc-blog/marketplaces-and-ai](https://goodcapital.vc/gc-blog/marketplaces-and-ai) — `en`, 821 tokens, 3 env hits — keywords: `preserving`×1, `environments`×1, `natural`×1
6. [https://goodcapital.vc/gc-blog/the-semaglutide-opportunity](https://goodcapital.vc/gc-blog/the-semaglutide-opportunity) — `en`, 901 tokens, 0 env hits
7. [https://goodcapital.vc/gc-blog/when-to-raise-an-internal-round](https://goodcapital.vc/gc-blog/when-to-raise-an-internal-round) — `en`, 777 tokens, 1 env hits — keywords: `preserve`×1
8. [https://goodcapital.vc/team](https://goodcapital.vc/team) — `en`, 76 tokens, 0 env hits
9. [https://goodcapital.vc/gc-blog/why-did-we-invest-in-skillbee](https://goodcapital.vc/gc-blog/why-did-we-invest-in-skillbee) — `en`, 668 tokens, 0 env hits
10. [https://goodcapital.vc/pitch-to-us](https://goodcapital.vc/pitch-to-us) — `en`, 56 tokens, 0 env hits
11. [https://goodcapital.vc/gc-blog/our-content-workflow-pt2](https://goodcapital.vc/gc-blog/our-content-workflow-pt2) — `en`, 761 tokens, 2 env hits — keywords: `preserving`×1, `preserves`×1
12. [https://goodcapital.vc/gc-blog/second-thesis-for-ai-in-india](https://goodcapital.vc/gc-blog/second-thesis-for-ai-in-india) — `en`, 1,226 tokens, 2 env hits — keywords: `preserving`×1, `environment`×1
13. [https://goodcapital.vc/gc-blog/ai-thesis-for-india-pt-2](https://goodcapital.vc/gc-blog/ai-thesis-for-india-pt-2) — `en`, 1,137 tokens, 0 env hits
14. [https://goodcapital.vc/portfolio](https://goodcapital.vc/portfolio) — `mixed`, 6 tokens, 0 env hits
15. [https://goodcapital.vc/gc-blog/our-content-workflow-pt1](https://goodcapital.vc/gc-blog/our-content-workflow-pt1) — `en`, 654 tokens, 2 env hits — keywords: `preserving`×2

## Env-word breakdown (matched, in original language)

- `solar` × 30
- `preserving` × 6
- `energy` × 2
- `eco-friendly` × 1
- `waste` × 1
- `air` × 1
- `water` × 1
- `environments` × 1
- `natural` × 1
- `preserve` × 1
- `preserves` × 1
- `environment` × 1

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
