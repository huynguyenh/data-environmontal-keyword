# Word Count Report: https://nosana.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,015
- **env_word_count:** 14
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://nosana.com/](https://nosana.com/)

## Sources cited (pages crawled)

1. [https://nosana.com/](https://nosana.com/) — `en`, 1,406 tokens, 2 env hits — keywords: `environments`×1, `sustainable`×1
2. [https://nosana.com/about](https://nosana.com/about) — `en`, 507 tokens, 0 env hits
3. [https://nosana.com/events](https://nosana.com/events) — `en`, 770 tokens, 0 env hits
4. [https://nosana.com/nosana-token](https://nosana.com/nosana-token) — `en`, 516 tokens, 1 env hits — keywords: `emissions`×1
5. [https://nosana.com/gpu-providers](https://nosana.com/gpu-providers) — `en`, 950 tokens, 2 env hits — keywords: `solar-powered`×1, `environment`×1
6. [https://nosana.com/brand-assets](https://nosana.com/brand-assets) — `en`, 350 tokens, 0 env hits
7. [https://nosana.com/testimonials](https://nosana.com/testimonials) — `en`, 1,291 tokens, 2 env hits — keywords: `solar-powered`×1, `environment`×1
8. [https://nosana.com/support](https://nosana.com/support) — `en`, 673 tokens, 0 env hits
9. [https://nosana.com/blog](https://nosana.com/blog) — `en`, 2,056 tokens, 3 env hits — keywords: `sustainable`×3
10. [https://nosana.com/gpu-workloads](https://nosana.com/gpu-workloads) — `en`, 736 tokens, 0 env hits
11. [https://nosana.com/grants](https://nosana.com/grants) — `en`, 1,018 tokens, 0 env hits
12. [https://nosana.com/cdn-cgi/l/email-protection](https://nosana.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
13. [https://nosana.com/case-studies](https://nosana.com/case-studies) — `en`, 797 tokens, 0 env hits
14. [https://nosana.com/blog/nosana-monthly-april-edition](https://nosana.com/blog/nosana-monthly-april-edition) — `en`, 2,944 tokens, 4 env hits — keywords: `sustainable`×3, `environments`×1
15. [https://nosana.com/discord](https://nosana.com/discord) — `de`, 1 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `environments` × 2
- `solar-powered` × 2
- `environment` × 2
- `emissions` × 1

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
