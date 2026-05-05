# Word Count Report: https://www.gaiaimpact.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** fr
- **languages_available:** fr, en (primary: `fr`)
- **translated:** 0
- **total_word_count:** 6,925
- **env_word_count:** 24
- **env_orientation_raw:** 0.35%

## Multi-language alternates declared by site

- `fr` → [https://gaiaimpact.com/](https://gaiaimpact.com/)
- `en` → [https://gaiaimpact.com/en/](https://gaiaimpact.com/en/)

## Sources cited (pages crawled)

1. [https://gaiaimpact.com/](https://gaiaimpact.com/) — `fr`, 457 tokens, 0 env hits
2. [https://gaiaimpact.com/nos-engagements](https://gaiaimpact.com/nos-engagements) — `fr`, 2,002 tokens, 2 env hits — keywords: `energy`×1, `solar`×1
3. [https://gaiaimpact.com/nous-rejoindre](https://gaiaimpact.com/nous-rejoindre) — `fr`, 85 tokens, 0 env hits
4. [https://gaiaimpact.com/actualites](https://gaiaimpact.com/actualites) — `fr`, 258 tokens, 2 env hits — keywords: `solar`×1, `energy`×1
5. [https://gaiaimpact.com/en](https://gaiaimpact.com/en) — `en`, 397 tokens, 8 env hits — keywords: `energy`×5, `sustainable`×2, `climate`×1
6. [https://gaiaimpact.com/notre-ecosysteme](https://gaiaimpact.com/notre-ecosysteme) — `fr`, 781 tokens, 3 env hits — keywords: `sustainable`×1, `sustainability`×1, `climate`×1
7. [https://gaiaimpact.com/credits](https://gaiaimpact.com/credits) — `fr`, 54 tokens, 0 env hits
8. [https://gaiaimpact.com/mentions-legales](https://gaiaimpact.com/mentions-legales) — `fr`, 570 tokens, 0 env hits
9. [https://gaiaimpact.com/gaia-impact](https://gaiaimpact.com/gaia-impact) — `fr`, 1,338 tokens, 2 env hits — keywords: `energy`×2
10. [https://gaiaimpact.com/gaia-impact-fund-a-conference-annuelle-de-levpa](https://gaiaimpact.com/gaia-impact-fund-a-conference-annuelle-de-levpa) — `fr`, 113 tokens, 0 env hits
11. [https://gaiaimpact.com/gaia-impact-fund-participe-a-la-conference-annuelle-gogla](https://gaiaimpact.com/gaia-impact-fund-participe-a-la-conference-annuelle-gogla) — `fr`, 77 tokens, 0 env hits
12. [https://gaiaimpact.com/gaia-impact-fund-investit-chez-solaris-tanzanie](https://gaiaimpact.com/gaia-impact-fund-investit-chez-solaris-tanzanie) — `fr`, 115 tokens, 3 env hits — keywords: `solaris`×3
13. [https://gaiaimpact.com/gaia-soutien-le-developpement-upowa](https://gaiaimpact.com/gaia-soutien-le-developpement-upowa) — `fr`, 255 tokens, 1 env hits — keywords: `solar`×1
14. [https://gaiaimpact.com/gaia-impact-fund-present-au-forum-convergences](https://gaiaimpact.com/gaia-impact-fund-present-au-forum-convergences) — `fr`, 186 tokens, 0 env hits
15. [https://gaiaimpact.com/retour-de-mission-aux-philippines-projet-hybride-solutions](https://gaiaimpact.com/retour-de-mission-aux-philippines-projet-hybride-solutions) — `fr`, 237 tokens, 3 env hits — keywords: `solar`×3

## Env-word breakdown (matched, in original language)

- `energy` × 9
- `solar` × 6
- `sustainable` × 3
- `solaris` × 3
- `climate` × 2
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
