# Word Count Report: https://www.peaq.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,631
- **env_word_count:** 60
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://peaq.xyz/](https://peaq.xyz/)

## Sources cited (pages crawled)

1. [https://peaq.xyz/](https://peaq.xyz/) — `en`, 338 tokens, 1 env hits — keywords: `climate`×1
2. [https://peaq.xyz/learn/community-hub](https://peaq.xyz/learn/community-hub) — `en`, 265 tokens, 0 env hits
3. [https://peaq.xyz/test/build-on-peaq](https://peaq.xyz/test/build-on-peaq) — `en`, 522 tokens, 0 env hits
4. [https://peaq.xyz/learn/peaqos](https://peaq.xyz/learn/peaqos) — `en`, 417 tokens, 0 env hits
5. [https://peaq.xyz/test/grant-program](https://peaq.xyz/test/grant-program) — `en`, 284 tokens, 0 env hits
6. [https://peaq.xyz/learn/media](https://peaq.xyz/learn/media) — `en`, 147 tokens, 0 env hits
7. [https://peaq.xyz/learn/ecosystem](https://peaq.xyz/learn/ecosystem) — `en`, 1,139 tokens, 18 env hits — keywords: `air`×3, `sustainable`×2, `water`×2, `energy`×2, `sustainability`×2, `carbon`×2, `purifiers`×1, `pollution`×1, `solar`×1, `environment`×1, `natural`×1
8. [https://peaq.xyz/learn/blog](https://peaq.xyz/learn/blog) — `en`, 400 tokens, 0 env hits
9. [https://peaq.xyz/test/join-peaq](https://peaq.xyz/test/join-peaq) — `en`, 94 tokens, 0 env hits
10. [https://peaq.xyz/test/robotics](https://peaq.xyz/test/robotics) — `en`, 428 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
11. [https://peaq.xyz/test/developers](https://peaq.xyz/test/developers) — `en`, 534 tokens, 0 env hits
12. [https://peaq.xyz/launch/machine-markets](https://peaq.xyz/launch/machine-markets) — `en`, 379 tokens, 0 env hits
13. [https://peaq.xyz/launch/launch-guide](https://peaq.xyz/launch/launch-guide) — `en`, 314 tokens, 0 env hits
14. [https://peaq.xyz/launch/machine-financing](https://peaq.xyz/launch/machine-financing) — `en`, 169 tokens, 0 env hits
15. [https://peaq.xyz/purple-paper](https://peaq.xyz/purple-paper) — `en`, 15,201 tokens, 39 env hits — keywords: `energy`×11, `environment`×9, `environments`×8, `environmental`×2, `preserve`×2, `preserves`×2, `emissions`×2, `natural`×1, `sustainable`×1, `ecology`×1

## Env-word breakdown (matched, in original language)

- `energy` × 14
- `environment` × 11
- `environments` × 8
- `air` × 3
- `sustainable` × 3
- `water` × 2
- `sustainability` × 2
- `carbon` × 2
- `natural` × 2
- `environmental` × 2
- `preserve` × 2
- `preserves` × 2
- `emissions` × 2
- `climate` × 1
- `purifiers` × 1
- `pollution` × 1
- `solar` × 1
- `ecology` × 1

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
