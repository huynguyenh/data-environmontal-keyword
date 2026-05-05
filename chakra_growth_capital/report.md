# Word Count Report: https://chakragrowthcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,871
- **env_word_count:** 32
- **env_orientation_raw:** 1.71%

## Multi-language alternates declared by site

- `en` → [https://chakragrowthcapital.com/](https://chakragrowthcapital.com/)

## Sources cited (pages crawled)

1. [https://chakragrowthcapital.com/](https://chakragrowthcapital.com/) — `en`, 1,743 tokens, 30 env hits — keywords: `energy`×12, `sustainable`×4, `environments`×3, `climate`×2, `emissions`×2, `air`×2, `waste`×1, `sustainability`×1, `environmental`×1, `recycle`×1, `conservation`×1
2. [https://chakragrowthcapital.com/index.php/sample-page](https://chakragrowthcapital.com/index.php/sample-page) — `en`, 16 tokens, 0 env hits
3. [https://chakragrowthcapital.com/index.php/chakras/mobility-electrification](https://chakragrowthcapital.com/index.php/chakras/mobility-electrification) — `en`, 10 tokens, 0 env hits
4. [https://chakragrowthcapital.com/index.php/chakras/energy-electrification](https://chakragrowthcapital.com/index.php/chakras/energy-electrification) — `en`, 10 tokens, 2 env hits — keywords: `energy`×2
5. [https://chakragrowthcapital.com/index.php/chakras/mobility-electrification-2](https://chakragrowthcapital.com/index.php/chakras/mobility-electrification-2) — `en`, 10 tokens, 0 env hits
6. [https://chakragrowthcapital.com/index.php/chakras/buildings-digitization](https://chakragrowthcapital.com/index.php/chakras/buildings-digitization) — `en`, 10 tokens, 0 env hits
7. [https://chakragrowthcapital.com/index.php/risos/serhn](https://chakragrowthcapital.com/index.php/risos/serhn) — `en`, 8 tokens, 0 env hits
8. [https://chakragrowthcapital.com/index.php/risos/enterprise](https://chakragrowthcapital.com/index.php/risos/enterprise) — `en`, 8 tokens, 0 env hits
9. [https://chakragrowthcapital.com/index.php/risos/enterprise-2](https://chakragrowthcapital.com/index.php/risos/enterprise-2) — `en`, 8 tokens, 0 env hits
10. [https://chakragrowthcapital.com/index.php/risos/fintech](https://chakragrowthcapital.com/index.php/risos/fintech) — `en`, 8 tokens, 0 env hits
11. [https://chakragrowthcapital.com/index.php/risos/cleantech](https://chakragrowthcapital.com/index.php/risos/cleantech) — `en`, 8 tokens, 0 env hits
12. [https://chakragrowthcapital.com/index.php/risos/cleantech-2](https://chakragrowthcapital.com/index.php/risos/cleantech-2) — `en`, 8 tokens, 0 env hits
13. [https://chakragrowthcapital.com/index.php/risos/healthtech](https://chakragrowthcapital.com/index.php/risos/healthtech) — `en`, 8 tokens, 0 env hits
14. [https://chakragrowthcapital.com/index.php/risos/enterprise-3](https://chakragrowthcapital.com/index.php/risos/enterprise-3) — `en`, 8 tokens, 0 env hits
15. [https://chakragrowthcapital.com/index.php/risos/cleantech-3](https://chakragrowthcapital.com/index.php/risos/cleantech-3) — `en`, 8 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 14
- `sustainable` × 4
- `environments` × 3
- `climate` × 2
- `emissions` × 2
- `air` × 2
- `waste` × 1
- `sustainability` × 1
- `environmental` × 1
- `recycle` × 1
- `conservation` × 1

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
