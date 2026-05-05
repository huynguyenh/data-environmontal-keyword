# Word Count Report: https://www.rougevc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,293
- **env_word_count:** 37
- **env_orientation_raw:** 0.70%

## Multi-language alternates declared by site

- `en` → [https://rougevc.com/](https://rougevc.com/)

## Sources cited (pages crawled)

1. [https://rougevc.com/](https://rougevc.com/) — `en`, 346 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://rougevc.com/optimize.html](https://rougevc.com/optimize.html) — `en`, 1,045 tokens, 3 env hits — keywords: `sustainable`×1, `energy`×1, `sustainability`×1
3. [https://rougevc.com/clients.html](https://rougevc.com/clients.html) — `en`, 400 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://rougevc.com/venture-capital.html](https://rougevc.com/venture-capital.html) — `en`, 186 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://rougevc.com/partners.html](https://rougevc.com/partners.html) — `en`, 166 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://rougevc.com/accelerator.html](https://rougevc.com/accelerator.html) — `en`, 1,786 tokens, 17 env hits — keywords: `environment`×6, `sustainability`×3, `climate`×2, `sustainable`×2, `water`×1, `preserve`×1, `contamination`×1, `fertilisers`×1
7. [https://rougevc.com/vc-portfolio.html](https://rougevc.com/vc-portfolio.html) — `en`, 217 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://rougevc.com/team.html](https://rougevc.com/team.html) — `en`, 235 tokens, 5 env hits — keywords: `sustainability`×4, `energy`×1
9. [https://rougevc.com/charity.html](https://rougevc.com/charity.html) — `en`, 149 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://rougevc.com/events.html](https://rougevc.com/events.html) — `en`, 108 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://rougevc.com/case-sogua-music-platform.html](https://rougevc.com/case-sogua-music-platform.html) — `en`, 100 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://rougevc.com/case-exmo.html](https://rougevc.com/case-exmo.html) — `en`, 98 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://rougevc.com/destroy.html](https://rougevc.com/destroy.html) — `en`, 259 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://rougevc.com/case-leica.html](https://rougevc.com/case-leica.html) — `en`, 98 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://rougevc.com/case-ffmc-monte-carlo.html](https://rougevc.com/case-ffmc-monte-carlo.html) — `en`, 100 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 20
- `environment` × 6
- `sustainable` × 3
- `energy` × 2
- `climate` × 2
- `water` × 1
- `preserve` × 1
- `contamination` × 1
- `fertilisers` × 1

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
