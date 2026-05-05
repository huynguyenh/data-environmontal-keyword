# Word Count Report: https://cimaasesoreseaf.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 6
- **language_detected:** es
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,170
- **env_word_count:** 6
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://cimaasesoreseaf.com/](https://cimaasesoreseaf.com/)

## Sources cited (pages crawled)

1. [https://cimaasesoreseaf.com/](https://cimaasesoreseaf.com/) — `es`, 673 tokens, 2 env hits — keywords: `preservar`×2
2. [https://cimaasesoreseaf.com/blog.html](https://cimaasesoreseaf.com/blog.html) — `?`, 0 tokens, 0 env hits
3. [https://cimaasesoreseaf.com/publicaciones.php](https://cimaasesoreseaf.com/publicaciones.php) — `es`, 613 tokens, 0 env hits
4. [https://cimaasesoreseaf.com/filosofia.php](https://cimaasesoreseaf.com/filosofia.php) — `es`, 834 tokens, 0 env hits
5. [https://cimaasesoreseaf.com/blog-details.html](https://cimaasesoreseaf.com/blog-details.html) — `?`, 0 tokens, 0 env hits
6. [https://cimaasesoreseaf.com/index.php](https://cimaasesoreseaf.com/index.php) — `es`, 673 tokens, 2 env hits — keywords: `preservar`×2
7. [https://cimaasesoreseaf.com/nosotros.php](https://cimaasesoreseaf.com/nosotros.php) — `es`, 631 tokens, 2 env hits — keywords: `preservar`×2
8. [https://cimaasesoreseaf.com/blog-grid.html](https://cimaasesoreseaf.com/blog-grid.html) — `?`, 0 tokens, 0 env hits
9. [https://cimaasesoreseaf.com/privacidad.php](https://cimaasesoreseaf.com/privacidad.php) — `es`, 746 tokens, 0 env hits
10. [https://cimaasesoreseaf.com/cdn-cgi/l/email-protection](https://cimaasesoreseaf.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
11. [https://cimaasesoreseaf.com/filosofia](https://cimaasesoreseaf.com/filosofia) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preservar` × 6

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
