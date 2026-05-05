# Word Count Report: https://www.linear.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,324
- **env_word_count:** 55
- **env_orientation_raw:** 0.38%

## Multi-language alternates declared by site

- `en` → [https://linear.vc/](https://linear.vc/)

## Sources cited (pages crawled)

1. [https://linear.vc/](https://linear.vc/) — `en`, 1,287 tokens, 3 env hits — keywords: `energy`×2, `environment`×1
2. [https://linear.vc/about](https://linear.vc/about) — `en`, 509 tokens, 1 env hits — keywords: `energy`×1
3. [https://linear.vc/about-cn](https://linear.vc/about-cn) — `zh-cn`, 38 tokens, 0 env hits
4. [https://linear.vc/newsletter](https://linear.vc/newsletter) — `en`, 181 tokens, 0 env hits
5. [https://linear.vc/home-cn](https://linear.vc/home-cn) — `zh-cn`, 232 tokens, 0 env hits
6. [https://linear.vc/portfolio](https://linear.vc/portfolio) — `en`, 7,254 tokens, 42 env hits — keywords: `energy`×14, `air`×6, `sustainable`×4, `environment`×3, `waste`×3, `carbon`×3, `natural`×2, `solar`×2, `eco-friendly`×1, `water`×1, `environmental`×1, `recycling`×1, `biogas`×1
7. [https://linear.vc/team](https://linear.vc/team) — `en`, 1,532 tokens, 7 env hits — keywords: `natural`×2, `energy`×2, `climate`×2, `sustainability`×1
8. [https://linear.vc/news](https://linear.vc/news) — `en`, 1,905 tokens, 2 env hits — keywords: `energy`×2
9. [https://linear.vc/team-cn](https://linear.vc/team-cn) — `zh-cn`, 164 tokens, 0 env hits
10. [https://linear.vc/news-cn](https://linear.vc/news-cn) — `zh-cn`, 211 tokens, 0 env hits
11. [https://linear.vc/portfolio-cn](https://linear.vc/portfolio-cn) — `zh-cn`, 892 tokens, 0 env hits
12. [https://linear.vc/team/harry-wang](https://linear.vc/team/harry-wang) — `en`, 119 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 21
- `air` × 6
- `environment` × 4
- `natural` × 4
- `sustainable` × 4
- `waste` × 3
- `carbon` × 3
- `solar` × 2
- `climate` × 2
- `eco-friendly` × 1
- `water` × 1
- `environmental` × 1
- `recycling` × 1
- `biogas` × 1
- `sustainability` × 1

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
