# Word Count Report: https://www.startupchile.org/en

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** es, en (primary: `es`)
- **translated:** 0
- **total_word_count:** 4,052
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `es` → [https://startupchile.org](https://startupchile.org)
- `en` → [https://startupchile.org/en/](https://startupchile.org/en/)

## Sources cited (pages crawled)

1. [https://startupchile.org/en](https://startupchile.org/en) — `en`, 503 tokens, 0 env hits
2. [https://startupchile.org/en/our-impact](https://startupchile.org/en/our-impact) — `en`, 219 tokens, 0 env hits
3. [https://startupchile.org/nuestro-impacto](https://startupchile.org/nuestro-impacto) — `es`, 221 tokens, 0 env hits
4. [https://startupchile.org/en/apply/growth](https://startupchile.org/en/apply/growth) — `en`, 353 tokens, 0 env hits
5. [https://startupchile.org/en/networks/mentores](https://startupchile.org/en/networks/mentores) — `en`, 30 tokens, 0 env hits
6. [https://startupchile.org/en/todas-las-startups](https://startupchile.org/en/todas-las-startups) — `?`, 0 tokens, 0 env hits
7. [https://startupchile.org/en/blog](https://startupchile.org/en/blog) — `en`, 37 tokens, 0 env hits
8. [https://startupchile.org/en/networks/inversionistas](https://startupchile.org/en/networks/inversionistas) — `mixed`, 316 tokens, 0 env hits
9. [https://startupchile.org/en/networks/partners](https://startupchile.org/en/networks/partners) — `en`, 14 tokens, 0 env hits
10. [https://startupchile.org/en/apply/ignite](https://startupchile.org/en/apply/ignite) — `en`, 385 tokens, 0 env hits
11. [https://startupchile.org/](https://startupchile.org/) — `es`, 535 tokens, 0 env hits
12. [https://startupchile.org/en/apply](https://startupchile.org/en/apply) — `en`, 548 tokens, 0 env hits
13. [https://startupchile.org/en/apply/build](https://startupchile.org/en/apply/build) — `en`, 381 tokens, 0 env hits
14. [https://startupchile.org/en/femalefounderfactor](https://startupchile.org/en/femalefounderfactor) — `en`, 387 tokens, 0 env hits
15. [https://startupchile.org/startup-destacadas](https://startupchile.org/startup-destacadas) — `es`, 123 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
