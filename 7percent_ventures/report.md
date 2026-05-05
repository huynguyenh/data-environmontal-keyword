# Word Count Report: https://www.7pc.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,208
- **env_word_count:** 16
- **env_orientation_raw:** 0.31%

## Multi-language alternates declared by site

- `en` → [https://7pc.vc/](https://7pc.vc/)

## Sources cited (pages crawled)

1. [https://7pc.vc/](https://7pc.vc/) — `en`, 560 tokens, 1 env hits — keywords: `air`×1
2. [https://7pc.vc/old-home-2](https://7pc.vc/old-home-2) — `en`, 433 tokens, 0 env hits
3. [https://7pc.vc/7percent-manifesto](https://7pc.vc/7percent-manifesto) — `en`, 2,069 tokens, 10 env hits — keywords: `climate`×3, `energy`×3, `environmentally`×1, `water`×1, `environment`×1, `environmental`×1
4. [https://7pc.vc/blog](https://7pc.vc/blog) — `en`, 155 tokens, 0 env hits
5. [https://7pc.vc/how-we-invest](https://7pc.vc/how-we-invest) — `en`, 670 tokens, 0 env hits
6. [https://7pc.vc/investor/7evn](https://7pc.vc/investor/7evn) — `en`, 59 tokens, 0 env hits
7. [https://7pc.vc/team](https://7pc.vc/team) — `en`, 323 tokens, 0 env hits
8. [https://7pc.vc/portfolio](https://7pc.vc/portfolio) — `en`, 78 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://7pc.vc/investmentsold](https://7pc.vc/investmentsold) — `en`, 75 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://7pc.vc/blog?c530ae2d_page=2](https://7pc.vc/blog?c530ae2d_page=2) — `en`, 150 tokens, 0 env hits
11. [https://7pc.vc/investor/andrewjscott](https://7pc.vc/investor/andrewjscott) — `en`, 176 tokens, 1 env hits — keywords: `air`×1
12. [https://7pc.vc/investor/grant-shapps](https://7pc.vc/investor/grant-shapps) — `en`, 189 tokens, 1 env hits — keywords: `energy`×1
13. [https://7pc.vc/investor/dylan-bourguignon](https://7pc.vc/investor/dylan-bourguignon) — `en`, 47 tokens, 0 env hits
14. [https://7pc.vc/investor/harrymorgan](https://7pc.vc/investor/harrymorgan) — `en`, 126 tokens, 1 env hits — keywords: `energy`×1
15. [https://7pc.vc/investor/josebonchristiano](https://7pc.vc/investor/josebonchristiano) — `en`, 98 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `climate` × 3
- `air` × 2
- `sustainable` × 2
- `environmentally` × 1
- `water` × 1
- `environment` × 1
- `environmental` × 1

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
