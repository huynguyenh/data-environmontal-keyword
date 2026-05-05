# Word Count Report: https://www.latinleap.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,163
- **env_word_count:** 22
- **env_orientation_raw:** 0.43%

## Multi-language alternates declared by site

- `en` → [https://latinleap.vc/](https://latinleap.vc/)
- `zh` → [https://latinleap.vc/zh/](https://latinleap.vc/zh/)

## Sources cited (pages crawled)

1. [https://latinleap.vc/](https://latinleap.vc/) — `en`, 132 tokens, 0 env hits
2. [https://latinleap.vc/about-us](https://latinleap.vc/about-us) — `en`, 386 tokens, 0 env hits
3. [https://latinleap.vc/latam-early-stage](https://latinleap.vc/latam-early-stage) — `en`, 757 tokens, 0 env hits
4. [https://latinleap.vc/geographies](https://latinleap.vc/geographies) — `en`, 266 tokens, 0 env hits
5. [https://latinleap.vc/casestudies](https://latinleap.vc/casestudies) — `en`, 65 tokens, 0 env hits
6. [https://latinleap.vc/areas-of-expertise](https://latinleap.vc/areas-of-expertise) — `en`, 442 tokens, 0 env hits
7. [https://latinleap.vc/sic](https://latinleap.vc/sic) — `en`, 144 tokens, 0 env hits
8. [https://latinleap.vc/?page_id=206](https://latinleap.vc/?page_id=206) — `en`, 132 tokens, 0 env hits
9. [https://latinleap.vc/press](https://latinleap.vc/press) — `en`, 80 tokens, 0 env hits
10. [https://latinleap.vc/asia-to-latam](https://latinleap.vc/asia-to-latam) — `en`, 179 tokens, 0 env hits
11. [https://latinleap.vc/portfolio](https://latinleap.vc/portfolio) — `en`, 217 tokens, 0 env hits
12. [https://latinleap.vc/blog](https://latinleap.vc/blog) — `en`, 232 tokens, 0 env hits
13. [https://latinleap.vc/verticals](https://latinleap.vc/verticals) — `en`, 1,574 tokens, 15 env hits — keywords: `energy`×4, `environment`×3, `sustainable`×2, `natural`×1, `water`×1, `environmentally`×1, `solar`×1, `environmental`×1, `climate`×1
14. [https://latinleap.vc/white-papers](https://latinleap.vc/white-papers) — `en`, 199 tokens, 5 env hits — keywords: `environmental`×1, `sustainability`×1, `climate`×1, `water`×1, `pollution`×1
15. [https://latinleap.vc/next-gen](https://latinleap.vc/next-gen) — `en`, 358 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `sustainable` × 3
- `environment` × 3
- `water` × 2
- `environmental` × 2
- `climate` × 2
- `sustainability` × 2
- `natural` × 1
- `environmentally` × 1
- `solar` × 1
- `pollution` × 1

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
