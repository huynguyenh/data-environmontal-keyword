# Word Count Report: https://www.spartan-investors.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,930
- **env_word_count:** 2
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://spartan-investors.com/](https://spartan-investors.com/)

## Sources cited (pages crawled)

1. [https://spartan-investors.com/](https://spartan-investors.com/) — `en`, 2,249 tokens, 0 env hits
2. [https://spartan-investors.com/portfolio-items/pnw-property](https://spartan-investors.com/portfolio-items/pnw-property) — `en`, 744 tokens, 0 env hits
3. [https://spartan-investors.com/portfolio-items/freeup-st-marys-industrial-drive-portfolio](https://spartan-investors.com/portfolio-items/freeup-st-marys-industrial-drive-portfolio) — `en`, 924 tokens, 0 env hits
4. [https://spartan-investors.com/portfolio-items/freeup-storage-white-sulphur-springs](https://spartan-investors.com/portfolio-items/freeup-storage-white-sulphur-springs) — `en`, 693 tokens, 0 env hits
5. [https://spartan-investors.com/portfolio-items/hartland-and-madison-portfolio](https://spartan-investors.com/portfolio-items/hartland-and-madison-portfolio) — `en`, 353 tokens, 0 env hits
6. [https://spartan-investors.com/portfolio-items/hwy-285-rv-park](https://spartan-investors.com/portfolio-items/hwy-285-rv-park) — `en`, 346 tokens, 0 env hits
7. [https://spartan-investors.com/offerings](https://spartan-investors.com/offerings) — `en`, 413 tokens, 1 env hits — keywords: `environment`×1
8. [https://spartan-investors.com/portfolio-items/freeup-storage-lake-stevens](https://spartan-investors.com/portfolio-items/freeup-storage-lake-stevens) — `en`, 733 tokens, 0 env hits
9. [https://spartan-investors.com/debt-fund](https://spartan-investors.com/debt-fund) — `en`, 443 tokens, 1 env hits — keywords: `environment`×1
10. [https://spartan-investors.com/portfolio-items/freeup-storage-phenix-city](https://spartan-investors.com/portfolio-items/freeup-storage-phenix-city) — `en`, 395 tokens, 0 env hits
11. [https://spartan-investors.com/portfolio-items/freeup-storage-boy-scout-road-portfolio](https://spartan-investors.com/portfolio-items/freeup-storage-boy-scout-road-portfolio) — `en`, 340 tokens, 0 env hits
12. [https://spartan-investors.com/portfolio-items/freeup-storage-shelbyville](https://spartan-investors.com/portfolio-items/freeup-storage-shelbyville) — `en`, 354 tokens, 0 env hits
13. [https://spartan-investors.com/portfolio-items/lincoln-portfoltio](https://spartan-investors.com/portfolio-items/lincoln-portfoltio) — `en`, 708 tokens, 0 env hits
14. [https://spartan-investors.com/learn](https://spartan-investors.com/learn) — `en`, 915 tokens, 0 env hits
15. [https://spartan-investors.com/portfolio-items/freeup-longview-gilmer-road](https://spartan-investors.com/portfolio-items/freeup-longview-gilmer-road) — `en`, 320 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2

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
