# Word Count Report: https://ventures.rga.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 6
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,416
- **env_word_count:** 80
- **env_orientation_raw:** 0.64%

## Multi-language alternates declared by site

- `en` → [https://ventures.rga.com/](https://ventures.rga.com/)

## Sources cited (pages crawled)

1. [https://ventures.rga.com/](https://ventures.rga.com/) — `en`, 244 tokens, 0 env hits
2. [https://ventures.rga.com/portfolio](https://ventures.rga.com/portfolio) — `en`, 4,954 tokens, 41 env hits — keywords: `energy`×8, `sustainable`×8, `waste`×5, `climate`×4, `natural`×2, `environmental`×2, `solar`×2, `emissions`×1, `environments`×1, `recycles`×1, `carbon`×1, `sustainability`×1, `environmentally-friendly`×1, `recycled`×1, `water`×1, `environment`×1, `wasted`×1
3. [https://ventures.rga.com/studios](https://ventures.rga.com/studios) — `en`, 1,670 tokens, 12 env hits — keywords: `climate`×6, `energy`×6
4. [https://ventures.rga.com/press](https://ventures.rga.com/press) — `unknown`, 0 tokens, 0 env hits
5. [https://ventures.rga.com/press/portfolio](https://ventures.rga.com/press/portfolio) — `en`, 3,780 tokens, 25 env hits — keywords: `water`×6, `air`×6, `waste`×4, `climate`×3, `energy-efficiency`×2, `solar`×1, `solar-powered`×1, `energy`×1, `sustainable`×1
6. [https://ventures.rga.com/press/ventures](https://ventures.rga.com/press/ventures) — `en`, 1,768 tokens, 2 env hits — keywords: `climate`×2

## Env-word breakdown (matched, in original language)

- `climate` × 15
- `energy` × 15
- `waste` × 9
- `sustainable` × 9
- `water` × 7
- `air` × 6
- `solar` × 3
- `natural` × 2
- `environmental` × 2
- `energy-efficiency` × 2
- `emissions` × 1
- `environments` × 1
- `recycles` × 1
- `carbon` × 1
- `sustainability` × 1
- `environmentally-friendly` × 1
- `recycled` × 1
- `environment` × 1
- `wasted` × 1
- `solar-powered` × 1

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
