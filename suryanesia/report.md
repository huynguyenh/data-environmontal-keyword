# Word Count Report: https://www.suryanesia.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 4,585
- **env_word_count:** 78
- **env_orientation_raw:** 1.70%

## Multi-language alternates declared by site

- `id` → [https://suryanesia.com/](https://suryanesia.com/)
- `en` → [https://suryanesia.com/en/](https://suryanesia.com/en/)

## Sources cited (pages crawled)

1. [https://suryanesia.com/](https://suryanesia.com/) — `id`, 569 tokens, 7 env hits — keywords: `solar-as-a-service`×4, `solar`×2, `energy`×1
2. [https://suryanesia.com/id/about](https://suryanesia.com/id/about) — `id`, 747 tokens, 7 env hits — keywords: `energy`×3, `solar-as-a-service`×2, `sustainable`×1, `air`×1
3. [https://suryanesia.com/about](https://suryanesia.com/about) — `id`, 747 tokens, 7 env hits — keywords: `energy`×3, `solar-as-a-service`×2, `sustainable`×1, `air`×1
4. [https://suryanesia.com/en/about](https://suryanesia.com/en/about) — `en`, 801 tokens, 23 env hits — keywords: `energy`×11, `solar`×3, `sustainability`×3, `solar-as-a-service`×2, `climate`×1, `environmental`×1, `natural`×1, `environment`×1
5. [https://suryanesia.com/id/solar-as-a-service](https://suryanesia.com/id/solar-as-a-service) — `id`, 291 tokens, 4 env hits — keywords: `solar-as-a-service`×3, `sustainable`×1
6. [https://suryanesia.com/solar-as-a-service](https://suryanesia.com/solar-as-a-service) — `id`, 291 tokens, 4 env hits — keywords: `solar-as-a-service`×3, `sustainable`×1
7. [https://suryanesia.com/id/get-a-quote](https://suryanesia.com/id/get-a-quote) — `id`, 38 tokens, 1 env hits — keywords: `solar-as-a-service`×1
8. [https://suryanesia.com/id](https://suryanesia.com/id) — `id`, 569 tokens, 7 env hits — keywords: `solar-as-a-service`×4, `solar`×2, `energy`×1
9. [https://suryanesia.com/id/projects](https://suryanesia.com/id/projects) — `id`, 44 tokens, 1 env hits — keywords: `solar-as-a-service`×1
10. [https://suryanesia.com/id/news](https://suryanesia.com/id/news) — `id`, 40 tokens, 1 env hits — keywords: `solar-as-a-service`×1
11. [https://suryanesia.com/news](https://suryanesia.com/news) — `id`, 40 tokens, 1 env hits — keywords: `solar-as-a-service`×1
12. [https://suryanesia.com/id/articles](https://suryanesia.com/id/articles) — `id`, 38 tokens, 1 env hits — keywords: `solar-as-a-service`×1
13. [https://suryanesia.com/en/solar-as-a-service](https://suryanesia.com/en/solar-as-a-service) — `en`, 288 tokens, 12 env hits — keywords: `solar-as-a-service`×4, `sustainable`×2, `energy`×2, `sustainability`×2, `environmental`×2
14. [https://suryanesia.com/projects](https://suryanesia.com/projects) — `id`, 44 tokens, 1 env hits — keywords: `solar-as-a-service`×1
15. [https://suryanesia.com/articles](https://suryanesia.com/articles) — `id`, 38 tokens, 1 env hits — keywords: `solar-as-a-service`×1

## Env-word breakdown (matched, in original language)

- `solar-as-a-service` × 31
- `energy` × 21
- `solar` × 7
- `sustainable` × 6
- `sustainability` × 5
- `environmental` × 3
- `air` × 2
- `climate` × 1
- `natural` × 1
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
