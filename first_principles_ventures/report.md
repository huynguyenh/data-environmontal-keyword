# Word Count Report: https://www.firstprinciplesvc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,549
- **env_word_count:** 11
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://firstprinciplesvc.com/](https://firstprinciplesvc.com/)

## Sources cited (pages crawled)

1. [https://firstprinciplesvc.com/](https://firstprinciplesvc.com/) — `en`, 280 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
2. [https://firstprinciplesvc.com/about](https://firstprinciplesvc.com/about) — `en`, 406 tokens, 0 env hits
3. [https://firstprinciplesvc.com/b2brain](https://firstprinciplesvc.com/b2brain) — `en`, 209 tokens, 0 env hits
4. [https://firstprinciplesvc.com/nikiai-1](https://firstprinciplesvc.com/nikiai-1) — `en`, 269 tokens, 1 env hits — keywords: `natural`×1
5. [https://firstprinciplesvc.com/sharespost](https://firstprinciplesvc.com/sharespost) — `en`, 87 tokens, 0 env hits
6. [https://firstprinciplesvc.com/ocean-1](https://firstprinciplesvc.com/ocean-1) — `en`, 106 tokens, 0 env hits
7. [https://firstprinciplesvc.com/chingari](https://firstprinciplesvc.com/chingari) — `en`, 90 tokens, 0 env hits
8. [https://firstprinciplesvc.com/stayqrious](https://firstprinciplesvc.com/stayqrious) — `en`, 96 tokens, 0 env hits
9. [https://firstprinciplesvc.com/news](https://firstprinciplesvc.com/news) — `en`, 3,591 tokens, 3 env hits — keywords: `climate`×2, `contamination`×1
10. [https://firstprinciplesvc.com/themes](https://firstprinciplesvc.com/themes) — `en`, 751 tokens, 2 env hits — keywords: `eco-friendly`×1, `sustainability`×1
11. [https://firstprinciplesvc.com/repute](https://firstprinciplesvc.com/repute) — `en`, 135 tokens, 0 env hits
12. [https://firstprinciplesvc.com/arweave](https://firstprinciplesvc.com/arweave) — `en`, 114 tokens, 0 env hits
13. [https://firstprinciplesvc.com/terrado](https://firstprinciplesvc.com/terrado) — `en`, 131 tokens, 3 env hits — keywords: `climate`×3
14. [https://firstprinciplesvc.com/sleepy-owl](https://firstprinciplesvc.com/sleepy-owl) — `en`, 74 tokens, 0 env hits
15. [https://firstprinciplesvc.com/third-wave](https://firstprinciplesvc.com/third-wave) — `en`, 210 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 5
- `sustainability` × 2
- `sustainable` × 1
- `natural` × 1
- `contamination` × 1
- `eco-friendly` × 1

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
