# Word Count Report: https://www.eprventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,712
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://eprventures.com/](https://eprventures.com/)

## Sources cited (pages crawled)

1. [https://eprventures.com/](https://eprventures.com/) — `en`, 1,482 tokens, 0 env hits
2. [https://eprventures.com/about](https://eprventures.com/about) — `en`, 1,943 tokens, 0 env hits
3. [https://eprventures.com/portfolio](https://eprventures.com/portfolio) — `en`, 1,984 tokens, 0 env hits
4. [https://eprventures.com/blog](https://eprventures.com/blog) — `en`, 1,337 tokens, 0 env hits
5. [https://eprventures.com/submit-your-idea](https://eprventures.com/submit-your-idea) — `en`, 1,233 tokens, 0 env hits
6. [https://eprventures.com/ventures](https://eprventures.com/ventures) — `en`, 1,652 tokens, 0 env hits
7. [https://eprventures.com/learning-lab](https://eprventures.com/learning-lab) — `en`, 1,568 tokens, 0 env hits
8. [https://eprventures.com/a-virtual-response-to-covid](https://eprventures.com/a-virtual-response-to-covid) — `en`, 1,443 tokens, 0 env hits
9. [https://eprventures.com/3d-printing-ppe](https://eprventures.com/3d-printing-ppe) — `en`, 1,398 tokens, 0 env hits
10. [https://eprventures.com/faq](https://eprventures.com/faq) — `en`, 1,523 tokens, 0 env hits
11. [https://eprventures.com/category/3d-printing](https://eprventures.com/category/3d-printing) — `en`, 1,263 tokens, 0 env hits
12. [https://eprventures.com/category/startups](https://eprventures.com/category/startups) — `en`, 1,320 tokens, 0 env hits
13. [https://eprventures.com/category/innovation](https://eprventures.com/category/innovation) — `en`, 1,320 tokens, 0 env hits
14. [https://eprventures.com/author/eastpostuser](https://eprventures.com/author/eastpostuser) — `en`, 1,246 tokens, 0 env hits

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
