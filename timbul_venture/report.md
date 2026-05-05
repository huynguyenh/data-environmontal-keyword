# Word Count Report: https://www.timbul-venture.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 5
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,620
- **env_word_count:** 98
- **env_orientation_raw:** 3.74%

## Multi-language alternates declared by site

- `en` → [https://timbul-venture.com/](https://timbul-venture.com/)

## Sources cited (pages crawled)

1. [https://timbul-venture.com/](https://timbul-venture.com/) — `en`, 313 tokens, 16 env hits — keywords: `energy`×15, `emissions`×1
2. [https://timbul-venture.com/about](https://timbul-venture.com/about) — `en`, 335 tokens, 12 env hits — keywords: `energy`×8, `sustainable`×2, `environment`×1, `carbon`×1
3. [https://timbul-venture.com/valuation-services](https://timbul-venture.com/valuation-services) — `en`, 473 tokens, 0 env hits
4. [https://timbul-venture.com/portfolio](https://timbul-venture.com/portfolio) — `en`, 968 tokens, 51 env hits — keywords: `energy`×19, `solar`×12, `sustainable`×4, `water`×4, `carbon`×4, `environmental`×2, `sustainability`×2, `waste`×2, `conservation`×1, `recycling`×1
5. [https://timbul-venture.com/strategy](https://timbul-venture.com/strategy) — `en`, 531 tokens, 19 env hits — keywords: `energy`×11, `sustainability`×3, `environmental`×3, `sustainable`×1, `environment`×1

## Env-word breakdown (matched, in original language)

- `energy` × 53
- `solar` × 12
- `sustainable` × 7
- `carbon` × 5
- `environmental` × 5
- `sustainability` × 5
- `water` × 4
- `environment` × 2
- `waste` × 2
- `emissions` × 1
- `conservation` × 1
- `recycling` × 1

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
