# Word Count Report: https://www.atomionics.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 10
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,049
- **env_word_count:** 46
- **env_orientation_raw:** 0.76%

## Multi-language alternates declared by site

- `en` → [https://atomionics.com/](https://atomionics.com/)

## Sources cited (pages crawled)

1. [https://atomionics.com/](https://atomionics.com/) — `en`, 432 tokens, 7 env hits — keywords: `wasted`×2, `energy`×1, `solar`×1, `wasteful`×1, `waste`×1, `environmental`×1
2. [https://atomionics.com/about](https://atomionics.com/about) — `en`, 719 tokens, 1 env hits — keywords: `waterloo`×1
3. [https://atomionics.com/technology](https://atomionics.com/technology) — `en`, 1,213 tokens, 20 env hits — keywords: `environmental`×10, `energy`×4, `carbon`×2, `emissions`×2, `climate`×2
4. [https://atomionics.com/applications](https://atomionics.com/applications) — `en`, 322 tokens, 2 env hits — keywords: `energy`×1, `wasted`×1
5. [https://atomionics.com/news](https://atomionics.com/news) — `en`, 725 tokens, 3 env hits — keywords: `energy`×2, `environment`×1
6. [https://atomionics.com/news-detail/atomionics-urban-quantum-gravimetry-singapore](https://atomionics.com/news-detail/atomionics-urban-quantum-gravimetry-singapore) — `en`, 715 tokens, 7 env hits — keywords: `environments`×4, `environment`×2, `emissions`×1
7. [https://atomionics.com/news-detail/atomionics-expands-into-united-states-quantum-sensing-critical-minerals-strategic-subsurface-intelligence](https://atomionics.com/news-detail/atomionics-expands-into-united-states-quantum-sensing-critical-minerals-strategic-subsurface-intelligence) — `en`, 645 tokens, 4 env hits — keywords: `environmental`×2, `energy`×1, `sustainable`×1
8. [https://atomionics.com/news-detail/john-bain-new-advisor](https://atomionics.com/news-detail/john-bain-new-advisor) — `en`, 319 tokens, 0 env hits
9. [https://atomionics.com/news-detail/atomionics-india-office](https://atomionics.com/news-detail/atomionics-india-office) — `en`, 224 tokens, 0 env hits
10. [https://atomionics.com/news-detail/atomionics-raises-12-7m-pre-series-copy](https://atomionics.com/news-detail/atomionics-raises-12-7m-pre-series-copy) — `en`, 735 tokens, 2 env hits — keywords: `energy`×1, `emitting`×1

## Env-word breakdown (matched, in original language)

- `environmental` × 13
- `energy` × 10
- `environments` × 4
- `wasted` × 3
- `emissions` × 3
- `environment` × 3
- `carbon` × 2
- `climate` × 2
- `solar` × 1
- `wasteful` × 1
- `waste` × 1
- `waterloo` × 1
- `sustainable` × 1
- `emitting` × 1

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
