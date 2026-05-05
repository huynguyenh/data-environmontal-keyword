# Word Count Report: https://www.carpathiainvestments.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** es
- **languages_available:** es, en (primary: `es`)
- **translated:** 0
- **total_word_count:** 10,730
- **env_word_count:** 5
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `es` → [https://carpathiainvestments.com](https://carpathiainvestments.com)
- `en` → [https://carpathiainvestments.com/en/](https://carpathiainvestments.com/en/)

## Sources cited (pages crawled)

1. [https://carpathiainvestments.com/](https://carpathiainvestments.com/) — `es`, 945 tokens, 1 env hits — keywords: `preservamos`×1
2. [https://carpathiainvestments.com/aviso-legal](https://carpathiainvestments.com/aviso-legal) — `es`, 2,207 tokens, 0 env hits
3. [https://carpathiainvestments.com/en](https://carpathiainvestments.com/en) — `en`, 513 tokens, 3 env hits — keywords: `environmental`×2, `preserving`×1
4. [https://carpathiainvestments.com/participadas/baluard-barceloneta](https://carpathiainvestments.com/participadas/baluard-barceloneta) — `en`, 704 tokens, 0 env hits
5. [https://carpathiainvestments.com/participadas/proyecto-a](https://carpathiainvestments.com/participadas/proyecto-a) — `es`, 880 tokens, 0 env hits
6. [https://carpathiainvestments.com/politica-de-privacidad](https://carpathiainvestments.com/politica-de-privacidad) — `es`, 1,221 tokens, 1 env hits — keywords: `natural`×1
7. [https://carpathiainvestments.com/area-de-inversores](https://carpathiainvestments.com/area-de-inversores) — `en`, 501 tokens, 0 env hits
8. [https://carpathiainvestments.com/politica-de-cookies](https://carpathiainvestments.com/politica-de-cookies) — `es`, 1,276 tokens, 0 env hits
9. [https://carpathiainvestments.com/participadas/monster-sushi](https://carpathiainvestments.com/participadas/monster-sushi) — `en`, 818 tokens, 0 env hits
10. [https://carpathiainvestments.com/en/investor-area](https://carpathiainvestments.com/en/investor-area) — `en`, 160 tokens, 0 env hits
11. [https://carpathiainvestments.com/participadas](https://carpathiainvestments.com/participadas) — `en`, 497 tokens, 0 env hits
12. [https://carpathiainvestments.com/en/portfolio](https://carpathiainvestments.com/en/portfolio) — `en`, 158 tokens, 0 env hits
13. [https://carpathiainvestments.com/en/portfolio/963](https://carpathiainvestments.com/en/portfolio/963) — `en`, 323 tokens, 0 env hits
14. [https://carpathiainvestments.com/en/portfolio/baluard](https://carpathiainvestments.com/en/portfolio/baluard) — `en`, 251 tokens, 0 env hits
15. [https://carpathiainvestments.com/en/portfolio/the-umai-group](https://carpathiainvestments.com/en/portfolio/the-umai-group) — `en`, 276 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 2
- `preservamos` × 1
- `preserving` × 1
- `natural` × 1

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
