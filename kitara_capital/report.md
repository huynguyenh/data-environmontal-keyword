# Word Count Report: https://www.kitaracapital.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 4,729
- **env_word_count:** 11
- **env_orientation_raw:** 0.23%

## Sources cited (pages crawled)

1. [https://kitaracapital.com/](https://kitaracapital.com/) — `en`, 343 tokens, 0 env hits
2. [https://kitaracapital.com/our-platform-our-strength.html](https://kitaracapital.com/our-platform-our-strength.html) — `en`, 210 tokens, 0 env hits
3. [https://kitaracapital.com/how-we-operate.html](https://kitaracapital.com/how-we-operate.html) — `en`, 384 tokens, 0 env hits
4. [https://kitaracapital.com/holding-and-management-structure.html](https://kitaracapital.com/holding-and-management-structure.html) — `en`, 317 tokens, 0 env hits
5. [https://kitaracapital.com/investment-strategy-and-focus.html](https://kitaracapital.com/investment-strategy-and-focus.html) — `en`, 243 tokens, 0 env hits
6. [https://kitaracapital.com/corporate-governance.html](https://kitaracapital.com/corporate-governance.html) — `en`, 185 tokens, 0 env hits
7. [https://kitaracapital.com/kitara-dna-genesis-of-the-concept.html](https://kitaracapital.com/kitara-dna-genesis-of-the-concept.html) — `en`, 253 tokens, 0 env hits
8. [https://kitaracapital.com/index.html](https://kitaracapital.com/index.html) — `en`, 343 tokens, 0 env hits
9. [https://kitaracapital.com/menu.html](https://kitaracapital.com/menu.html) — `en`, 144 tokens, 0 env hits
10. [https://kitaracapital.com/summary-of-investments.html](https://kitaracapital.com/summary-of-investments.html) — `en`, 1,631 tokens, 11 env hits — keywords: `energy`×4, `carbon`×4, `eco-friendly`×1, `solar`×1, `water`×1
11. [https://kitaracapital.com/board-of-directors.html](https://kitaracapital.com/board-of-directors.html) — `en`, 676 tokens, 0 env hits
12. [https://kitaracapital.com/kitara-team.html](https://kitaracapital.com/kitara-team.html) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `carbon` × 4
- `eco-friendly` × 1
- `solar` × 1
- `water` × 1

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
