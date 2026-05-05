# Word Count Report: https://www.soundventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,920
- **env_word_count:** 4
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `en` → [https://soundventures.com/](https://soundventures.com/)

## Sources cited (pages crawled)

1. [https://soundventures.com/](https://soundventures.com/) — `en`, 242 tokens, 0 env hits
2. [https://soundventures.com/team](https://soundventures.com/team) — `en`, 88 tokens, 0 env hits
3. [https://soundventures.com/portfolio](https://soundventures.com/portfolio) — `en`, 165 tokens, 0 env hits
4. [https://soundventures.com/team-bios/jill-puente](https://soundventures.com/team-bios/jill-puente) — `en`, 160 tokens, 3 env hits — keywords: `sustainability`×1, `climate`×1, `energy`×1
5. [https://soundventures.com/team-bios/kristin-reilly](https://soundventures.com/team-bios/kristin-reilly) — `en`, 147 tokens, 0 env hits
6. [https://soundventures.com/team-bios/robert-yue](https://soundventures.com/team-bios/robert-yue) — `en`, 92 tokens, 0 env hits
7. [https://soundventures.com/team-bios/eder-rocha](https://soundventures.com/team-bios/eder-rocha) — `en`, 98 tokens, 0 env hits
8. [https://soundventures.com/team-bios/zach-gronfein](https://soundventures.com/team-bios/zach-gronfein) — `en`, 62 tokens, 0 env hits
9. [https://soundventures.com/team-bios/liz-eavey](https://soundventures.com/team-bios/liz-eavey) — `en`, 127 tokens, 0 env hits
10. [https://soundventures.com/team-bios/lexi-burbey](https://soundventures.com/team-bios/lexi-burbey) — `en`, 117 tokens, 0 env hits
11. [https://soundventures.com/team-bios/juliette-bolea](https://soundventures.com/team-bios/juliette-bolea) — `en`, 80 tokens, 0 env hits
12. [https://soundventures.com/team-bios/guy-oseary](https://soundventures.com/team-bios/guy-oseary) — `en`, 191 tokens, 0 env hits
13. [https://soundventures.com/team-bios/effie-epstein](https://soundventures.com/team-bios/effie-epstein) — `en`, 188 tokens, 1 env hits — keywords: `energy`×1
14. [https://soundventures.com/team-bios/ashton-kutcher](https://soundventures.com/team-bios/ashton-kutcher) — `en`, 163 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `sustainability` × 1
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
