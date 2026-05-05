# Word Count Report: https://www.codesurance.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,882
- **env_word_count:** 9
- **env_orientation_raw:** 0.31%

## Multi-language alternates declared by site

- `en` → [https://codesurance.com/](https://codesurance.com/)

## Sources cited (pages crawled)

1. [https://codesurance.com/](https://codesurance.com/) — `en`, 523 tokens, 3 env hits — keywords: `climate`×1, `energy`×1, `sustainability`×1
2. [https://codesurance.com/about](https://codesurance.com/about) — `en`, 207 tokens, 0 env hits
3. [https://codesurance.com/industries](https://codesurance.com/industries) — `en`, 342 tokens, 6 env hits — keywords: `climate`×2, `energy`×2, `sustainability`×1, `emissions`×1
4. [https://codesurance.com/what-we-do](https://codesurance.com/what-we-do) — `en`, 339 tokens, 0 env hits
5. [https://codesurance.com/partner-with-us](https://codesurance.com/partner-with-us) — `en`, 173 tokens, 0 env hits
6. [https://codesurance.com/assurance](https://codesurance.com/assurance) — `en`, 200 tokens, 0 env hits
7. [https://codesurance.com/insights](https://codesurance.com/insights) — `en`, 154 tokens, 0 env hits
8. [https://codesurance.com/investor](https://codesurance.com/investor) — `en`, 139 tokens, 0 env hits
9. [https://codesurance.com/investor/room](https://codesurance.com/investor/room) — `en`, 43 tokens, 0 env hits
10. [https://codesurance.com/case-studies](https://codesurance.com/case-studies) — `en`, 318 tokens, 0 env hits
11. [https://codesurance.com/insights/audit-trails](https://codesurance.com/insights/audit-trails) — `en`, 111 tokens, 0 env hits
12. [https://codesurance.com/insights/agent-evals](https://codesurance.com/insights/agent-evals) — `en`, 111 tokens, 0 env hits
13. [https://codesurance.com/insights/reference-stack-2026](https://codesurance.com/insights/reference-stack-2026) — `en`, 110 tokens, 0 env hits
14. [https://codesurance.com/insights/sector-bets-2026](https://codesurance.com/insights/sector-bets-2026) — `en`, 112 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 3
- `energy` × 3
- `sustainability` × 2
- `emissions` × 1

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
