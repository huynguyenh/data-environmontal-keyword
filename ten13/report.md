# Word Count Report: https://www.ten13.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,266
- **env_word_count:** 16
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://ten13.vc/](https://ten13.vc/)

## Sources cited (pages crawled)

1. [https://ten13.vc/](https://ten13.vc/) — `en`, 579 tokens, 0 env hits
2. [https://ten13.vc/get-in-touch](https://ten13.vc/get-in-touch) — `en`, 63 tokens, 0 env hits
3. [https://ten13.vc/submit-your-pitch](https://ten13.vc/submit-your-pitch) — `en`, 58 tokens, 0 env hits
4. [https://ten13.vc/founders](https://ten13.vc/founders) — `en`, 302 tokens, 0 env hits
5. [https://ten13.vc/spotlight-series](https://ten13.vc/spotlight-series) — `en`, 10 tokens, 0 env hits
6. [https://ten13.vc/investment-notes](https://ten13.vc/investment-notes) — `en`, 10 tokens, 0 env hits
7. [https://ten13.vc/investors](https://ten13.vc/investors) — `en`, 325 tokens, 0 env hits
8. [https://ten13.vc/scout-program](https://ten13.vc/scout-program) — `en`, 270 tokens, 0 env hits
9. [https://ten13.vc/conflicts-policy](https://ten13.vc/conflicts-policy) — `en`, 1,536 tokens, 0 env hits
10. [https://ten13.vc/post/ama-with-founders-kim-teo-holly-cardew](https://ten13.vc/post/ama-with-founders-kim-teo-holly-cardew) — `?`, 0 tokens, 0 env hits
11. [https://ten13.vc/post/ten13-wins-qic-mandate](https://ten13.vc/post/ten13-wins-qic-mandate) — `en`, 499 tokens, 0 env hits
12. [https://ten13.vc/post/dom-pym](https://ten13.vc/post/dom-pym) — `en`, 10,798 tokens, 14 env hits — keywords: `air`×5, `climate`×4, `energy`×2, `environmental`×1, `water`×1, `environment`×1
13. [https://ten13.vc/portfolio](https://ten13.vc/portfolio) — `en`, 701 tokens, 1 env hits — keywords: `solar`×1
14. [https://ten13.vc/resources](https://ten13.vc/resources) — `en`, 9 tokens, 0 env hits
15. [https://ten13.vc/post/our-investment-in-appetise---building-the-intelligence-layer-for-fmcg-marketers](https://ten13.vc/post/our-investment-in-appetise---building-the-intelligence-layer-for-fmcg-marketers) — `en`, 1,106 tokens, 1 env hits — keywords: `wasted`×1

## Env-word breakdown (matched, in original language)

- `air` × 5
- `climate` × 4
- `energy` × 2
- `environmental` × 1
- `water` × 1
- `environment` × 1
- `solar` × 1
- `wasted` × 1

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
