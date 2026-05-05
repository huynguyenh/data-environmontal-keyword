# Word Count Report: https://www.titancapital.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,831
- **env_word_count:** 4
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://titancapital.vc/](https://titancapital.vc/)

## Sources cited (pages crawled)

1. [https://titancapital.vc/](https://titancapital.vc/) — `en`, 1,809 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://titancapital.vc/mission-start-ab](https://titancapital.vc/mission-start-ab) — `en`, 127 tokens, 0 env hits
3. [https://titancapital.vc/about](https://titancapital.vc/about) — `en`, 7 tokens, 0 env hits
4. [https://titancapital.vc/urban-company](https://titancapital.vc/urban-company) — `en`, 103 tokens, 0 env hits
5. [https://titancapital.vc/team](https://titancapital.vc/team) — `en`, 186 tokens, 0 env hits
6. [https://titancapital.vc/loopworm-raises-3-25-mn-in-pre-series-a-round](https://titancapital.vc/loopworm-raises-3-25-mn-in-pre-series-a-round) — `en`, 238 tokens, 3 env hits — keywords: `sustainable`×2, `waterbridge`×1
7. [https://titancapital.vc/ofbusiness](https://titancapital.vc/ofbusiness) — `en`, 119 tokens, 0 env hits
8. [https://titancapital.vc/convin-raises-6-5-million-in-series-a](https://titancapital.vc/convin-raises-6-5-million-in-series-a) — `en`, 496 tokens, 0 env hits
9. [https://titancapital.vc/ola](https://titancapital.vc/ola) — `en`, 140 tokens, 0 env hits
10. [https://titancapital.vc/for-real](https://titancapital.vc/for-real) — `en`, 74 tokens, 0 env hits
11. [https://titancapital.vc/mamaearth](https://titancapital.vc/mamaearth) — `en`, 79 tokens, 0 env hits
12. [https://titancapital.vc/credgenics](https://titancapital.vc/credgenics) — `en`, 107 tokens, 0 env hits
13. [https://titancapital.vc/inprime-finserv-raises-inr-50-crores-in-series-a1-funding](https://titancapital.vc/inprime-finserv-raises-inr-50-crores-in-series-a1-funding) — `en`, 256 tokens, 0 env hits
14. [https://titancapital.vc/giva](https://titancapital.vc/giva) — `en`, 82 tokens, 0 env hits
15. [https://titancapital.vc/partner_investors](https://titancapital.vc/partner_investors) — `en`, 8 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `waterbridge` × 1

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
