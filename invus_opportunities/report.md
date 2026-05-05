# Word Count Report: https://www.invusopportunities.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,825
- **env_word_count:** 4
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://invus.com/invus-opportunities](https://invus.com/invus-opportunities)

## Sources cited (pages crawled)

1. [https://invus.com/invus-opportunities](https://invus.com/invus-opportunities) — `en`, 348 tokens, 0 env hits
2. [https://invus.com/](https://invus.com/) — `en`, 243 tokens, 0 env hits
3. [https://invus.com/who-we-are](https://invus.com/who-we-are) — `en`, 1,044 tokens, 0 env hits
4. [https://invus.com/asia/meet-our-team](https://invus.com/asia/meet-our-team) — `en`, 944 tokens, 1 env hits — keywords: `environment`×1
5. [https://invus.com/europe/meet-our-team](https://invus.com/europe/meet-our-team) — `en`, 944 tokens, 1 env hits — keywords: `environment`×1
6. [https://invus.com/home](https://invus.com/home) — `en`, 243 tokens, 0 env hits
7. [https://invus.com/meet-our-team](https://invus.com/meet-our-team) — `en`, 944 tokens, 1 env hits — keywords: `environment`×1
8. [https://invus.com/north-america/meet-our-team](https://invus.com/north-america/meet-our-team) — `en`, 944 tokens, 1 env hits — keywords: `environment`×1
9. [https://invus.com/what-we-look-for](https://invus.com/what-we-look-for) — `en`, 592 tokens, 0 env hits
10. [https://invus.com/invus-opportunities/team/david-kahane](https://invus.com/invus-opportunities/team/david-kahane) — `en`, 96 tokens, 0 env hits
11. [https://invus.com/invus-opportunities/team/bryan-kim](https://invus.com/invus-opportunities/team/bryan-kim) — `en`, 81 tokens, 0 env hits
12. [https://invus.com/invus-opportunities/team/rachel-merluza](https://invus.com/invus-opportunities/team/rachel-merluza) — `en`, 121 tokens, 0 env hits
13. [https://invus.com/invus-opportunities/team/sacha-lainovic](https://invus.com/invus-opportunities/team/sacha-lainovic) — `en`, 123 tokens, 0 env hits
14. [https://invus.com/invus-opportunities/team/benjamin-tsai](https://invus.com/invus-opportunities/team/benjamin-tsai) — `en`, 81 tokens, 0 env hits
15. [https://invus.com/invus-opportunities/team/leticia-bombieri](https://invus.com/invus-opportunities/team/leticia-bombieri) — `en`, 77 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4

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
