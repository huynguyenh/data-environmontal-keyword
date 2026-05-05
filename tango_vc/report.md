# Word Count Report: https://www.tango.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,618
- **env_word_count:** 11
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://tango.vc/](https://tango.vc/)

## Sources cited (pages crawled)

1. [https://tango.vc/](https://tango.vc/) — `en`, 39 tokens, 0 env hits
2. [https://tango.vc/about](https://tango.vc/about) — `en`, 138 tokens, 0 env hits
3. [https://tango.vc/p/how-apple-builds-product-with-daniel-gross](https://tango.vc/p/how-apple-builds-product-with-daniel-gross) — `en`, 327 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://tango.vc/archive](https://tango.vc/archive) — `en`, 305 tokens, 0 env hits
5. [https://tango.vc/p/concentration](https://tango.vc/p/concentration) — `en`, 1,107 tokens, 0 env hits
6. [https://tango.vc/p/lovable-series-b](https://tango.vc/p/lovable-series-b) — `en`, 736 tokens, 0 env hits
7. [https://tango.vc/p/spectrum](https://tango.vc/p/spectrum) — `en`, 850 tokens, 1 env hits — keywords: `environment`×1
8. [https://tango.vc/p/tolerable-arrogance](https://tango.vc/p/tolerable-arrogance) — `en`, 499 tokens, 0 env hits
9. [https://tango.vc/p/introduction-to-tangovc](https://tango.vc/p/introduction-to-tangovc) — `en`, 1,673 tokens, 0 env hits
10. [https://tango.vc/p/ai-and-truth](https://tango.vc/p/ai-and-truth) — `en`, 1,877 tokens, 1 env hits — keywords: `preserving`×1
11. [https://tango.vc/p/deploying-fund-ii](https://tango.vc/p/deploying-fund-ii) — `en`, 1,012 tokens, 3 env hits — keywords: `air`×1, `solar`×1, `climate`×1
12. [https://tango.vc/p/intro-vc](https://tango.vc/p/intro-vc) — `en`, 1,444 tokens, 0 env hits
13. [https://tango.vc/p/why-vc](https://tango.vc/p/why-vc) — `en`, 556 tokens, 4 env hits — keywords: `natural`×1, `water`×1, `fertilizer`×1, `fertilizers`×1
14. [https://tango.vc/p/network-syndicates](https://tango.vc/p/network-syndicates) — `en`, 797 tokens, 0 env hits
15. [https://tango.vc/p/the-lonely-middle-of-the-hard-tech](https://tango.vc/p/the-lonely-middle-of-the-hard-tech) — `en`, 1,258 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `environment` × 1
- `preserving` × 1
- `air` × 1
- `solar` × 1
- `climate` × 1
- `natural` × 1
- `water` × 1
- `fertilizer` × 1
- `fertilizers` × 1
- `energy` × 1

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
