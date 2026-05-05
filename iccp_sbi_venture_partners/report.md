# Word Count Report: https://www.iccpventurepartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,594
- **env_word_count:** 7
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://iccpventurepartners.com/](https://iccpventurepartners.com/)

## Sources cited (pages crawled)

1. [https://iccpventurepartners.com/](https://iccpventurepartners.com/) — `en`, 480 tokens, 0 env hits
2. [https://iccpventurepartners.com/about-us](https://iccpventurepartners.com/about-us) — `en`, 352 tokens, 0 env hits
3. [https://iccpventurepartners.com/portfolio](https://iccpventurepartners.com/portfolio) — `en`, 1,051 tokens, 4 env hits — keywords: `environments`×2, `energy`×2
4. [https://iccpventurepartners.com/team-list/miguel-encarnacion](https://iccpventurepartners.com/team-list/miguel-encarnacion) — `en`, 225 tokens, 0 env hits
5. [https://iccpventurepartners.com/team-list/mr-toy](https://iccpventurepartners.com/team-list/mr-toy) — `en`, 221 tokens, 0 env hits
6. [https://iccpventurepartners.com/team-list/lawrence-c-qua](https://iccpventurepartners.com/team-list/lawrence-c-qua) — `en`, 144 tokens, 0 env hits
7. [https://iccpventurepartners.com/join-us](https://iccpventurepartners.com/join-us) — `en`, 5,484 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
8. [https://iccpventurepartners.com/updates](https://iccpventurepartners.com/updates) — `en`, 167 tokens, 0 env hits
9. [https://iccpventurepartners.com/team](https://iccpventurepartners.com/team) — `en`, 135 tokens, 0 env hits
10. [https://iccpventurepartners.com/team-list/mr-lau-phd](https://iccpventurepartners.com/team-list/mr-lau-phd) — `en`, 193 tokens, 0 env hits
11. [https://iccpventurepartners.com/team-list/guillermo-d-luchangco](https://iccpventurepartners.com/team-list/guillermo-d-luchangco) — `en`, 229 tokens, 1 env hits — keywords: `energy`×1
12. [https://iccpventurepartners.com/iccp-sbi-venture-partners-leads-us4-2-m-series-a-for-ai-powered-hiring-solutions-startup](https://iccpventurepartners.com/iccp-sbi-venture-partners-leads-us4-2-m-series-a-for-ai-powered-hiring-solutions-startup) — `en`, 404 tokens, 0 env hits
13. [https://iccpventurepartners.com/investment-approach](https://iccpventurepartners.com/investment-approach) — `en`, 464 tokens, 0 env hits
14. [https://iccpventurepartners.com/portfolio-list/marvell-technology](https://iccpventurepartners.com/portfolio-list/marvell-technology) — `en`, 16 tokens, 0 env hits
15. [https://iccpventurepartners.com/portfolio-list/ambergris-solutions-inc](https://iccpventurepartners.com/portfolio-list/ambergris-solutions-inc) — `en`, 29 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 3
- `environments` × 2
- `environment` × 1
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
