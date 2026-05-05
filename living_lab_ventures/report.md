# Word Count Report: https://www.livinglab.ventures

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,354
- **env_word_count:** 3
- **env_orientation_raw:** 0.13%

## Sources cited (pages crawled)

1. [https://livinglab.ventures/](https://livinglab.ventures/) — `en`, 672 tokens, 2 env hits — keywords: `sustainable`×2
2. [https://livinglab.ventures/team](https://livinglab.ventures/team) — `en`, 112 tokens, 0 env hits
3. [https://livinglab.ventures/livingx](https://livinglab.ventures/livingx) — `en`, 884 tokens, 0 env hits
4. [https://livinglab.ventures/portfolio](https://livinglab.ventures/portfolio) — `en`, 58 tokens, 0 env hits
5. [https://livinglab.ventures/cdn-cgi/l/email-protection](https://livinglab.ventures/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
6. [https://livinglab.ventures/portfolio/traveloka](https://livinglab.ventures/portfolio/traveloka) — `en`, 59 tokens, 0 env hits
7. [https://livinglab.ventures/portfolio/dana](https://livinglab.ventures/portfolio/dana) — `en`, 65 tokens, 0 env hits
8. [https://livinglab.ventures/portfolio/sirclo](https://livinglab.ventures/portfolio/sirclo) — `en`, 63 tokens, 0 env hits
9. [https://livinglab.ventures/portfolio/open-in](https://livinglab.ventures/portfolio/open-in) — `en`, 53 tokens, 0 env hits
10. [https://livinglab.ventures/portfolio/gowork](https://livinglab.ventures/portfolio/gowork) — `en`, 62 tokens, 1 env hits — keywords: `environment`×1
11. [https://livinglab.ventures/portfolio/jendela360](https://livinglab.ventures/portfolio/jendela360) — `en`, 78 tokens, 0 env hits
12. [https://livinglab.ventures/portfolio/onesmile](https://livinglab.ventures/portfolio/onesmile) — `en`, 61 tokens, 0 env hits
13. [https://livinglab.ventures/portfolio/e-catalog](https://livinglab.ventures/portfolio/e-catalog) — `en`, 65 tokens, 0 env hits
14. [https://livinglab.ventures/portfolio/flokq](https://livinglab.ventures/portfolio/flokq) — `en`, 59 tokens, 0 env hits
15. [https://livinglab.ventures/portfolio/pashouses](https://livinglab.ventures/portfolio/pashouses) — `en`, 63 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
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
