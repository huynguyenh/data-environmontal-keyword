# Word Count Report: https://www.peachscore.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,875
- **env_word_count:** 10
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://peachscore.com/](https://peachscore.com/)

## Sources cited (pages crawled)

1. [https://peachscore.com/](https://peachscore.com/) — `en`, 98 tokens, 0 env hits
2. [https://peachscore.com/about/our-history](https://peachscore.com/about/our-history) — `en`, 634 tokens, 0 env hits
3. [https://peachscore.com/about/partners](https://peachscore.com/about/partners) — `en`, 452 tokens, 1 env hits — keywords: `environments`×1
4. [https://peachscore.com/enterprise-overview](https://peachscore.com/enterprise-overview) — `en`, 1,329 tokens, 0 env hits
5. [https://peachscore.com/peachscore-data-driven-accelerator-program](https://peachscore.com/peachscore-data-driven-accelerator-program) — `en`, 2,011 tokens, 1 env hits — keywords: `environment`×1
6. [https://peachscore.com/accelerator-benefits](https://peachscore.com/accelerator-benefits) — `en`, 2,424 tokens, 1 env hits — keywords: `environment`×1
7. [https://peachscore.com/startup-testimonials](https://peachscore.com/startup-testimonials) — `en`, 876 tokens, 1 env hits — keywords: `energy`×1
8. [https://peachscore.com/portfolio](https://peachscore.com/portfolio) — `en`, 215 tokens, 0 env hits
9. [https://peachscore.com/enterprise/why-peachscore-enterprise](https://peachscore.com/enterprise/why-peachscore-enterprise) — `en`, 746 tokens, 0 env hits
10. [https://peachscore.com/enterprise/intelligence-insights](https://peachscore.com/enterprise/intelligence-insights) — `en`, 443 tokens, 0 env hits
11. [https://peachscore.com/enterprise/global-data](https://peachscore.com/enterprise/global-data) — `en`, 653 tokens, 3 env hits — keywords: `climate`×1, `energy`×1, `sustainability`×1
12. [https://peachscore.com/enterprise/predictive-engagement-intelligence](https://peachscore.com/enterprise/predictive-engagement-intelligence) — `en`, 386 tokens, 0 env hits
13. [https://peachscore.com/enterprise/government](https://peachscore.com/enterprise/government) — `en`, 1,598 tokens, 3 env hits — keywords: `sustainable`×2, `climate`×1
14. [https://peachscore.com/enterprise/corporates](https://peachscore.com/enterprise/corporates) — `en`, 1,488 tokens, 0 env hits
15. [https://peachscore.com/enterprise/universities](https://peachscore.com/enterprise/universities) — `en`, 1,522 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `energy` × 2
- `climate` × 2
- `sustainable` × 2
- `environments` × 1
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
