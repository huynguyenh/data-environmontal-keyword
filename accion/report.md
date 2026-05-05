# Word Count Report: https://www.accion.org

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,104
- **env_word_count:** 33
- **env_orientation_raw:** 0.33%

## Multi-language alternates declared by site

- `en` → [https://accion.org/](https://accion.org/)

## Sources cited (pages crawled)

1. [https://accion.org/](https://accion.org/) — `en`, 377 tokens, 3 env hits — keywords: `solar`×2, `climate`×1
2. [https://accion.org/how-we-work/investment-strategies/accion-impact-management/accion-digital-transformation](https://accion.org/how-we-work/investment-strategies/accion-impact-management/accion-digital-transformation) — `en`, 291 tokens, 0 env hits
3. [https://accion.org/how-we-work/investment-strategies/accion-impact-management/accion-ventures](https://accion.org/how-we-work/investment-strategies/accion-impact-management/accion-ventures) — `en`, 735 tokens, 1 env hits — keywords: `energy`×1
4. [https://accion.org/our-impact](https://accion.org/our-impact) — `en`, 439 tokens, 0 env hits
5. [https://accion.org/about-accion/leadership](https://accion.org/about-accion/leadership) — `en`, 87 tokens, 0 env hits
6. [https://accion.org/about-accion/our-history](https://accion.org/about-accion/our-history) — `en`, 588 tokens, 1 env hits — keywords: `climate`×1
7. [https://accion.org/about-accion/financials](https://accion.org/about-accion/financials) — `en`, 83 tokens, 0 env hits
8. [https://accion.org/about-accion/board-of-directors](https://accion.org/about-accion/board-of-directors) — `en`, 4,981 tokens, 18 env hits — keywords: `sustainable`×6, `energy`×6, `solar`×3, `emission`×1, `sustainability`×1, `solar-powered`×1
9. [https://accion.org/about-accion/history](https://accion.org/about-accion/history) — `en`, 588 tokens, 1 env hits — keywords: `climate`×1
10. [https://accion.org/about-accion](https://accion.org/about-accion) — `en`, 963 tokens, 4 env hits — keywords: `climate`×4
11. [https://accion.org/how-we-work/investment-strategies/accion-impact-management](https://accion.org/how-we-work/investment-strategies/accion-impact-management) — `en`, 199 tokens, 1 env hits — keywords: `climate`×1
12. [https://accion.org/our-impact/our-approach-to-impact](https://accion.org/our-impact/our-approach-to-impact) — `en`, 773 tokens, 4 env hits — keywords: `sustainable`×3, `solar`×1
13. [https://accion.org/how-we-work/investment-strategies/accion-impact-management/www.gangkhar.com](https://accion.org/how-we-work/investment-strategies/accion-impact-management/www.gangkhar.com) — `?`, 0 tokens, 0 env hits
14. [https://accion.org/how-we-work/investment-strategies/accion-impact-management/backchannel.com.br](https://accion.org/how-we-work/investment-strategies/accion-impact-management/backchannel.com.br) — `?`, 0 tokens, 0 env hits
15. [https://accion.org/how-we-work/investment-strategies/accion-impact-management/startcoral.com](https://accion.org/how-we-work/investment-strategies/accion-impact-management/startcoral.com) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 9
- `climate` × 8
- `energy` × 7
- `solar` × 6
- `emission` × 1
- `sustainability` × 1
- `solar-powered` × 1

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
