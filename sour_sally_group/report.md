# Word Count Report: https://soursally.co.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 9,068
- **env_word_count:** 12
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `id` → [https://soursally.co.id/](https://soursally.co.id/)

## Sources cited (pages crawled)

1. [https://soursally.co.id/](https://soursally.co.id/) — `en`, 783 tokens, 1 env hits — keywords: `energy`×1
2. [https://soursally.co.id/en/sour-sally/about-us](https://soursally.co.id/en/sour-sally/about-us) — `en`, 488 tokens, 0 env hits
3. [https://soursally.co.id/product](https://soursally.co.id/product) — `?`, 0 tokens, 0 env hits
4. [https://soursally.co.id/en/sour-sally/product](https://soursally.co.id/en/sour-sally/product) — `en`, 707 tokens, 6 env hits — keywords: `natural`×6
5. [https://soursally.co.id/en/detail-news/sour-sally-dance-challenge-mau-tiket-konser-atau-merchandise-k-pop-gratis](https://soursally.co.id/en/detail-news/sour-sally-dance-challenge-mau-tiket-konser-atau-merchandise-k-pop-gratis) — `en`, 201 tokens, 0 env hits
6. [https://soursally.co.id/en/partnership/global](https://soursally.co.id/en/partnership/global) — `en`, 166 tokens, 1 env hits — keywords: `energy`×1
7. [https://soursally.co.id/en/sour-sally-group/sour-sally-green](https://soursally.co.id/en/sour-sally-group/sour-sally-green) — `en`, 345 tokens, 1 env hits — keywords: `waterfall`×1
8. [https://soursally.co.id/en](https://soursally.co.id/en) — `en`, 783 tokens, 1 env hits — keywords: `energy`×1
9. [https://soursally.co.id/en/detail-news/sour-sally-big-order](https://soursally.co.id/en/detail-news/sour-sally-big-order) — `en`, 198 tokens, 0 env hits
10. [https://soursally.co.id/en/partnership/indonesia](https://soursally.co.id/en/partnership/indonesia) — `en`, 107 tokens, 0 env hits
11. [https://soursally.co.id/en/sour-sally-group/yogulato](https://soursally.co.id/en/sour-sally-group/yogulato) — `en`, 128 tokens, 0 env hits
12. [https://soursally.co.id/en/detail-news/keseruan-booth-sour-sally-group-di-ifbc-ice-bsd-2025](https://soursally.co.id/en/detail-news/keseruan-booth-sour-sally-group-di-ifbc-ice-bsd-2025) — `en`, 311 tokens, 0 env hits
13. [https://soursally.co.id/en/news](https://soursally.co.id/en/news) — `en`, 166 tokens, 1 env hits — keywords: `energy`×1
14. [https://soursally.co.id/en/merchant](https://soursally.co.id/en/merchant) — `id`, 4,386 tokens, 0 env hits
15. [https://soursally.co.id/en/detail-news/sour-sally-join-restaurant-india-2025-x-hocat-2025](https://soursally.co.id/en/detail-news/sour-sally-join-restaurant-india-2025-x-hocat-2025) — `en`, 299 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `natural` × 6
- `energy` × 5
- `waterfall` × 1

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
