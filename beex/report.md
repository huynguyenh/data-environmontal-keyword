# Word Count Report: https://www.beex.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,703
- **env_word_count:** 33
- **env_orientation_raw:** 0.49%

## Multi-language alternates declared by site

- `en` → [https://beex.sg/](https://beex.sg/)

## Sources cited (pages crawled)

1. [https://beex.sg/](https://beex.sg/) — `en`, 519 tokens, 2 env hits — keywords: `emissions`×1, `ecologist`×1
2. [https://beex.sg/about-us](https://beex.sg/about-us) — `en`, 626 tokens, 1 env hits — keywords: `climate`×1
3. [https://beex.sg/services](https://beex.sg/services) — `en`, 315 tokens, 4 env hits — keywords: `energy`×1, `environments`×1, `solar`×1, `water`×1
4. [https://beex.sg/blogs](https://beex.sg/blogs) — `en`, 32 tokens, 0 env hits
5. [https://beex.sg/sambal](https://beex.sg/sambal) — `en`, 203 tokens, 0 env hits
6. [https://beex.sg/betta](https://beex.sg/betta) — `en`, 253 tokens, 0 env hits
7. [https://beex.sg/a-ikanbilis](https://beex.sg/a-ikanbilis) — `en`, 430 tokens, 3 env hits — keywords: `energy`×1, `environmental`×1, `environments`×1
8. [https://beex.sg/in-the-press](https://beex.sg/in-the-press) — `en`, 419 tokens, 5 env hits — keywords: `solar`×2, `energy`×2, `water`×1
9. [https://beex.sg/software-terms](https://beex.sg/software-terms) — `en`, 13 tokens, 0 env hits
10. [https://beex.sg/blogs/levels-of-autonomy-in-uuvs](https://beex.sg/blogs/levels-of-autonomy-in-uuvs) — `en`, 1,797 tokens, 9 env hits — keywords: `water`×3, `environments`×2, `environment`×2, `environmental`×2
11. [https://beex.sg/in-the-press/beex-and-elwave-strategic-partnership](https://beex.sg/in-the-press/beex-and-elwave-strategic-partnership) — `en`, 540 tokens, 5 env hits — keywords: `environment`×2, `waters`×1, `natural`×1, `environments`×1
12. [https://beex.sg/in-the-press/beex-raises-the-tide-8-figure-series-a-fuels-global-push-in-autonomous-underwater-vehicles](https://beex.sg/in-the-press/beex-raises-the-tide-8-figure-series-a-fuels-global-push-in-autonomous-underwater-vehicles) — `en`, 435 tokens, 0 env hits
13. [https://beex.sg/in-the-press/singapores-beex-secures-landmark-defense-acquisition-contract-signaling-strong-growth-ahead](https://beex.sg/in-the-press/singapores-beex-secures-landmark-defense-acquisition-contract-signaling-strong-growth-ahead) — `en`, 343 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
14. [https://beex.sg/in-the-press/singapores-beex-secures-landmark-defense-acquisition-contract-signaling-strong-growth-ahead/%20](https://beex.sg/in-the-press/singapores-beex-secures-landmark-defense-acquisition-contract-signaling-strong-growth-ahead/%20) — `en`, 343 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
15. [https://beex.sg/in-the-press/BeeX-Raises-the-Tide-8-Figure-Series-A-Fuels-Global-Push-in-Autonomous-Underwater-Vehicles%20](https://beex.sg/in-the-press/BeeX-Raises-the-Tide-8-Figure-Series-A-Fuels-Global-Push-in-Autonomous-Underwater-Vehicles%20) — `en`, 435 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 7
- `environment` × 6
- `water` × 5
- `energy` × 4
- `solar` × 3
- `environmental` × 3
- `emissions` × 1
- `ecologist` × 1
- `climate` × 1
- `waters` × 1
- `natural` × 1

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
