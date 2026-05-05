# Word Count Report: https://www.starship.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 4
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,960
- **env_word_count:** 62
- **env_orientation_raw:** 0.57%

## Multi-language alternates declared by site

- `en` → [https://starship.vc/](https://starship.vc/)

## Sources cited (pages crawled)

1. [https://starship.vc/](https://starship.vc/) — `en`, 293 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
2. [https://starship.vc/portfolio](https://starship.vc/portfolio) — `en`, 3,846 tokens, 44 env hits — keywords: `water`×10, `air`×8, `solar`×5, `waste`×4, `energy`×3, `watersheds`×3, `emissions`×2, `natural`×2, `solar-first`×1, `preservatives`×1, `sustainable`×1, `recharged`×1, `environments`×1, `environment`×1, `climate`×1
3. [https://starship.vc/ren-tech](https://starship.vc/ren-tech) — `en`, 2,448 tokens, 14 env hits — keywords: `solar`×4, `energy`×4, `air`×4, `waste`×1, `natural`×1
4. [https://starship.vc/team](https://starship.vc/team) — `en`, 4,373 tokens, 2 env hits — keywords: `recycle`×1, `energy`×1

## Env-word breakdown (matched, in original language)

- `air` × 12
- `water` × 10
- `energy` × 9
- `solar` × 9
- `waste` × 5
- `watersheds` × 3
- `natural` × 3
- `environment` × 2
- `emissions` × 2
- `solar-first` × 1
- `preservatives` × 1
- `sustainable` × 1
- `recharged` × 1
- `environments` × 1
- `climate` × 1
- `recycle` × 1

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
