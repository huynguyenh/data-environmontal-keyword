# Word Count Report: https://www.capitalfactory.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,256
- **env_word_count:** 7
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://capitalfactory.com/](https://capitalfactory.com/)

## Sources cited (pages crawled)

1. [https://capitalfactory.com/](https://capitalfactory.com/) — `en`, 857 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
2. [https://capitalfactory.com/company-overview](https://capitalfactory.com/company-overview) — `en`, 299 tokens, 0 env hits
3. [https://capitalfactory.com/event/tech-tequila-meetup-3](https://capitalfactory.com/event/tech-tequila-meetup-3) — `en`, 330 tokens, 0 env hits
4. [https://capitalfactory.com/partnerships](https://capitalfactory.com/partnerships) — `?`, 0 tokens, 0 env hits
5. [https://capitalfactory.com/event/ai-automation-and-marketing-meetup-3](https://capitalfactory.com/event/ai-automation-and-marketing-meetup-3) — `en`, 338 tokens, 0 env hits
6. [https://capitalfactory.com/fellowship-fund](https://capitalfactory.com/fellowship-fund) — `en`, 364 tokens, 0 env hits
7. [https://capitalfactory.com/all-access-fund](https://capitalfactory.com/all-access-fund) — `en`, 465 tokens, 0 env hits
8. [https://capitalfactory.com/ask](https://capitalfactory.com/ask) — `en`, 66 tokens, 0 env hits
9. [https://capitalfactory.com/in-person](https://capitalfactory.com/in-person) — `en`, 807 tokens, 1 env hits — keywords: `energy`×1
10. [https://capitalfactory.com/event/out-in-tech-austin-meetup-2](https://capitalfactory.com/event/out-in-tech-austin-meetup-2) — `en`, 288 tokens, 0 env hits
11. [https://capitalfactory.com/funding](https://capitalfactory.com/funding) — `en`, 277 tokens, 0 env hits
12. [https://capitalfactory.com/mentors](https://capitalfactory.com/mentors) — `en`, 1,583 tokens, 4 env hits — keywords: `solar`×1, `energy`×1, `waters`×1, `air`×1
13. [https://capitalfactory.com/event/swan-q1-2026-pitch-event](https://capitalfactory.com/event/swan-q1-2026-pitch-event) — `en`, 271 tokens, 0 env hits
14. [https://capitalfactory.com/event/byte-club-meetup-2](https://capitalfactory.com/event/byte-club-meetup-2) — `en`, 311 tokens, 0 env hits
15. [https://capitalfactory.com/?page_id=72](https://capitalfactory.com/?page_id=72) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `natural` × 1
- `environment` × 1
- `solar` × 1
- `waters` × 1
- `air` × 1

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
