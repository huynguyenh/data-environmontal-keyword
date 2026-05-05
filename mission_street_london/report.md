# Word Count Report: https://www.mission-property.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,590
- **env_word_count:** 8
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://mission-property.com/](https://mission-property.com/)

## Sources cited (pages crawled)

1. [https://mission-property.com/](https://mission-property.com/) — `en`, 300 tokens, 1 env hits — keywords: `environments`×1
2. [https://mission-property.com/about](https://mission-property.com/about) — `en`, 603 tokens, 1 env hits — keywords: `environments`×1
3. [https://mission-property.com/news](https://mission-property.com/news) — `en`, 317 tokens, 0 env hits
4. [https://mission-property.com/projects/fabrica](https://mission-property.com/projects/fabrica) — `en`, 245 tokens, 0 env hits
5. [https://mission-property.com/projects/the-press](https://mission-property.com/projects/the-press) — `en`, 288 tokens, 0 env hits
6. [https://mission-property.com/projects/district-east](https://mission-property.com/projects/district-east) — `en`, 243 tokens, 0 env hits
7. [https://mission-property.com/projects/projekt](https://mission-property.com/projects/projekt) — `en`, 247 tokens, 0 env hits
8. [https://mission-property.com/?home](https://mission-property.com/?home) — `en`, 300 tokens, 1 env hits — keywords: `environments`×1
9. [https://mission-property.com/projects/sycamore-house](https://mission-property.com/projects/sycamore-house) — `en`, 90 tokens, 0 env hits
10. [https://mission-property.com/the-team](https://mission-property.com/the-team) — `en`, 1,915 tokens, 2 env hits — keywords: `waterloo`×1, `natural`×1
11. [https://mission-property.com/projects/inventa](https://mission-property.com/projects/inventa) — `en`, 241 tokens, 0 env hits
12. [https://mission-property.com/projects](https://mission-property.com/projects) — `en`, 313 tokens, 1 env hits — keywords: `environments`×1
13. [https://mission-property.com/mission-street-tops-out-65000-sq-ft-inventa-scheme-in-central-oxford-4](https://mission-property.com/mission-street-tops-out-65000-sq-ft-inventa-scheme-in-central-oxford-4) — `en`, 857 tokens, 0 env hits
14. [https://mission-property.com/bidwells-creating-a-scientific-superpower-conference-3](https://mission-property.com/bidwells-creating-a-scientific-superpower-conference-3) — `en`, 353 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
15. [https://mission-property.com/mission-street-contributes-to-the-radical-capital-report](https://mission-property.com/mission-street-contributes-to-the-radical-capital-report) — `en`, 278 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 4
- `waterloo` × 1
- `natural` × 1
- `sustainability` × 1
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
