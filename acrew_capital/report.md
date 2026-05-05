# Word Count Report: https://www.acrewcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 8,543
- **env_word_count:** 6
- **env_orientation_raw:** 0.07%

## Sources cited (pages crawled)

1. [https://acrewcapital.com/](https://acrewcapital.com/) — `en`, 518 tokens, 0 env hits
2. [https://acrewcapital.com/companies-archive](https://acrewcapital.com/companies-archive) — `en`, 624 tokens, 0 env hits
3. [https://acrewcapital.com/team](https://acrewcapital.com/team) — `en`, 2,939 tokens, 4 env hits — keywords: `energy`×2, `environmental`×1, `eco-friendly`×1
4. [https://acrewcapital.com/perspectives](https://acrewcapital.com/perspectives) — `en`, 2,516 tokens, 2 env hits — keywords: `environments`×1, `climate`×1
5. [https://acrewcapital.com/funds](https://acrewcapital.com/funds) — `en`, 685 tokens, 0 env hits
6. [https://acrewcapital.com/id-verification-form](https://acrewcapital.com/id-verification-form) — `en`, 92 tokens, 0 env hits
7. [https://acrewcapital.com/companies](https://acrewcapital.com/companies) — `en`, 624 tokens, 0 env hits
8. [https://acrewcapital.com/reports](https://acrewcapital.com/reports) — `en`, 10 tokens, 0 env hits
9. [https://acrewcapital.com/team-members/aliisa-rosenthal](https://acrewcapital.com/team-members/aliisa-rosenthal) — `en`, 177 tokens, 0 env hits
10. [https://acrewcapital.com/team-members/andrew-mckinzie](https://acrewcapital.com/team-members/andrew-mckinzie) — `en`, 144 tokens, 0 env hits
11. [https://acrewcapital.com/team-members/angela-azem](https://acrewcapital.com/team-members/angela-azem) — `en`, 13 tokens, 0 env hits
12. [https://acrewcapital.com/team-members/ariel-mccann](https://acrewcapital.com/team-members/ariel-mccann) — `en`, 15 tokens, 0 env hits
13. [https://acrewcapital.com/team-members/asad-khaliq](https://acrewcapital.com/team-members/asad-khaliq) — `en`, 162 tokens, 0 env hits
14. [https://acrewcapital.com/team-members/ashley-morello](https://acrewcapital.com/team-members/ashley-morello) — `en`, 12 tokens, 0 env hits
15. [https://acrewcapital.com/team-members/colby-margosian](https://acrewcapital.com/team-members/colby-margosian) — `en`, 12 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `environmental` × 1
- `eco-friendly` × 1
- `environments` × 1
- `climate` × 1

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
