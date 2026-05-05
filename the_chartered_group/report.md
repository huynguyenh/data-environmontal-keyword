# Word Count Report: https://www.charteredgroup.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,193
- **env_word_count:** 2
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://www.charteredgroup.com/](https://www.charteredgroup.com/)
- `ja` → [https://www.charteredgroup.com/ja](https://www.charteredgroup.com/ja)

## Sources cited (pages crawled)

1. [https://charteredgroup.com/](https://charteredgroup.com/) — `en`, 725 tokens, 0 env hits
2. [https://charteredgroup.com/about](https://charteredgroup.com/about) — `?`, 0 tokens, 0 env hits
3. [https://charteredgroup.com/what-we-do/chartered-hospitality](https://charteredgroup.com/what-we-do/chartered-hospitality) — `en`, 188 tokens, 0 env hits
4. [https://charteredgroup.com/what-we-do/chartered-securities](https://charteredgroup.com/what-we-do/chartered-securities) — `en`, 173 tokens, 1 env hits — keywords: `preserve`×1
5. [https://charteredgroup.com/what-we-do/chartered-capital](https://charteredgroup.com/what-we-do/chartered-capital) — `en`, 179 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://charteredgroup.com/what-we-do/chartered-technology](https://charteredgroup.com/what-we-do/chartered-technology) — `en`, 169 tokens, 0 env hits
7. [https://charteredgroup.com/leaders](https://charteredgroup.com/leaders) — `en`, 152 tokens, 0 env hits
8. [https://charteredgroup.com/news](https://charteredgroup.com/news) — `en`, 113 tokens, 0 env hits
9. [https://charteredgroup.com/ja](https://charteredgroup.com/ja) — `ja`, 199 tokens, 0 env hits
10. [https://charteredgroup.com/ja/what-we-do/chartered-hospitality](https://charteredgroup.com/ja/what-we-do/chartered-hospitality) — `en`, 73 tokens, 0 env hits
11. [https://charteredgroup.com/ja/what-we-do/chartered-securities](https://charteredgroup.com/ja/what-we-do/chartered-securities) — `en`, 74 tokens, 0 env hits
12. [https://charteredgroup.com/ja/what-we-do/chartered-capital](https://charteredgroup.com/ja/what-we-do/chartered-capital) — `en`, 79 tokens, 0 env hits
13. [https://charteredgroup.com/ja/what-we-do/chartered-technology](https://charteredgroup.com/ja/what-we-do/chartered-technology) — `en`, 69 tokens, 0 env hits
14. [https://charteredgroup.com/what-we-do/linkedin.com/company/amai-proteins](https://charteredgroup.com/what-we-do/linkedin.com/company/amai-proteins) — `?`, 0 tokens, 0 env hits
15. [https://charteredgroup.com/what-we-do/linkedin.com/company/momentick?originalSubdomain=il](https://charteredgroup.com/what-we-do/linkedin.com/company/momentick?originalSubdomain=il) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 1
- `sustainable` × 1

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
