# Word Count Report: https://www.firstpick.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,313
- **env_word_count:** 20
- **env_orientation_raw:** 0.38%

## Multi-language alternates declared by site

- `en` → [https://firstpick.vc/](https://firstpick.vc/)

## Sources cited (pages crawled)

1. [https://firstpick.vc/](https://firstpick.vc/) — `en`, 516 tokens, 0 env hits
2. [https://firstpick.vc/esg-policy](https://firstpick.vc/esg-policy) — `en`, 1,335 tokens, 17 env hits — keywords: `sustainable`×4, `environment`×4, `sustainability`×3, `environmental`×2, `waste`×2, `energy`×1, `conservation`×1
3. [https://firstpick.vc/about-us](https://firstpick.vc/about-us) — `en`, 987 tokens, 2 env hits — keywords: `energy`×1, `recharge`×1
4. [https://firstpick.vc/blog](https://firstpick.vc/blog) — `en`, 70 tokens, 0 env hits
5. [https://firstpick.vc/baltic-startup-funding-report](https://firstpick.vc/baltic-startup-funding-report) — `en`, 214 tokens, 0 env hits
6. [https://firstpick.vc/all-stars](https://firstpick.vc/all-stars) — `en`, 759 tokens, 0 env hits
7. [https://firstpick.vc/portfolio](https://firstpick.vc/portfolio) — `en`, 925 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://firstpick.vc/deal](https://firstpick.vc/deal) — `en`, 426 tokens, 0 env hits
9. [https://firstpick.vc/apply](https://firstpick.vc/apply) — `en`, 81 tokens, 0 env hits
10. [https://firstpick.vc/ai-accelerator](https://firstpick.vc/ai-accelerator) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 5
- `environment` × 4
- `sustainability` × 3
- `environmental` × 2
- `energy` × 2
- `waste` × 2
- `conservation` × 1
- `recharge` × 1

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
