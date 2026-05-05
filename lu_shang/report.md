# Word Count Report: https://www.lushang.com.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,157
- **env_word_count:** 14
- **env_orientation_raw:** 0.65%

## Multi-language alternates declared by site

- `en` → [https://lushang.com.sg/](https://lushang.com.sg/)

## Sources cited (pages crawled)

1. [https://lushang.com.sg/](https://lushang.com.sg/) — `en`, 268 tokens, 4 env hits — keywords: `pollution`×3, `environmental`×1
2. [https://lushang.com.sg/about-us](https://lushang.com.sg/about-us) — `en`, 190 tokens, 1 env hits — keywords: `environment`×1
3. [https://lushang.com.sg/products](https://lushang.com.sg/products) — `en`, 39 tokens, 0 env hits
4. [https://lushang.com.sg/how-cortec-vpci-works](https://lushang.com.sg/how-cortec-vpci-works) — `en`, 321 tokens, 5 env hits — keywords: `pollution`×2, `environments`×1, `emitting`×1, `water`×1
5. [https://lushang.com.sg/?page_id=434](https://lushang.com.sg/?page_id=434) — `en`, 1,108 tokens, 0 env hits
6. [https://lushang.com.sg/wpfd_file/gullfaks-b-oil-gas-drilling-platform](https://lushang.com.sg/wpfd_file/gullfaks-b-oil-gas-drilling-platform) — `en`, 38 tokens, 0 env hits
7. [https://lushang.com.sg/wpfd_file/vmci-307-powder](https://lushang.com.sg/wpfd_file/vmci-307-powder) — `en`, 21 tokens, 0 env hits
8. [https://lushang.com.sg/wpfd_file/vpci-308-pouch](https://lushang.com.sg/wpfd_file/vpci-308-pouch) — `en`, 21 tokens, 0 env hits
9. [https://lushang.com.sg/wpfd_file/vpci-649-bd](https://lushang.com.sg/wpfd_file/vpci-649-bd) — `en`, 19 tokens, 0 env hits
10. [https://lushang.com.sg/wpfd_file/vpci-111-emitter](https://lushang.com.sg/wpfd_file/vpci-111-emitter) — `en`, 21 tokens, 2 env hits — keywords: `emitter`×2
11. [https://lushang.com.sg/wpfd_file/vpci-105-emitter](https://lushang.com.sg/wpfd_file/vpci-105-emitter) — `en`, 21 tokens, 2 env hits — keywords: `emitter`×2
12. [https://lushang.com.sg/wpfd_file/vpci-101-device](https://lushang.com.sg/wpfd_file/vpci-101-device) — `en`, 21 tokens, 0 env hits
13. [https://lushang.com.sg/wpfd_file/vpci-146-corrosion-inhibiting-paper](https://lushang.com.sg/wpfd_file/vpci-146-corrosion-inhibiting-paper) — `en`, 25 tokens, 0 env hits
14. [https://lushang.com.sg/wpfd_file/vpci-705-concentrate](https://lushang.com.sg/wpfd_file/vpci-705-concentrate) — `en`, 19 tokens, 0 env hits
15. [https://lushang.com.sg/wpfd_file/vpci-309-vpci-309-sf](https://lushang.com.sg/wpfd_file/vpci-309-vpci-309-sf) — `en`, 25 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `pollution` × 5
- `emitter` × 4
- `environmental` × 1
- `environment` × 1
- `environments` × 1
- `emitting` × 1
- `water` × 1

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
