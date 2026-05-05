# Word Count Report: https://www.spectrum-impact.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** zxx (primary: `zxx`)
- **translated:** 0
- **total_word_count:** 3,673
- **env_word_count:** 92
- **env_orientation_raw:** 2.50%

## Multi-language alternates declared by site

- `zxx` → [https://spectrum-impact.org/](https://spectrum-impact.org/)

## Sources cited (pages crawled)

1. [https://spectrum-impact.org/](https://spectrum-impact.org/) — `en`, 2,257 tokens, 65 env hits — keywords: `energy`×15, `climate`×14, `carbon`×7, `water`×6, `waste`×5, `sustainable`×4, `environment`×3, `solar`×3, `sustainability`×2, `environmental`×1, `recycling`×1, `environments`×1, `air`×1, `pollution`×1, `natural`×1
2. [https://spectrum-impact.org/emrod.php](https://spectrum-impact.org/emrod.php) — `en`, 143 tokens, 4 env hits — keywords: `energy`×3, `natural`×1
3. [https://spectrum-impact.org/higher-orbit-agritech.php](https://spectrum-impact.org/higher-orbit-agritech.php) — `en`, 120 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://spectrum-impact.org/climatescience.php](https://spectrum-impact.org/climatescience.php) — `en`, 82 tokens, 1 env hits — keywords: `climate`×1
5. [https://spectrum-impact.org/steamax.php](https://spectrum-impact.org/steamax.php) — `en`, 97 tokens, 2 env hits — keywords: `energy`×2
6. [https://spectrum-impact.org/sajeevan.php](https://spectrum-impact.org/sajeevan.php) — `en`, 131 tokens, 4 env hits — keywords: `natural`×1, `sustainability`×1, `ecologically`×1, `sustainable`×1
7. [https://spectrum-impact.org/rmi.php](https://spectrum-impact.org/rmi.php) — `en`, 51 tokens, 0 env hits
8. [https://spectrum-impact.org/gti.php](https://spectrum-impact.org/gti.php) — `en`, 88 tokens, 1 env hits — keywords: `environmental`×1
9. [https://spectrum-impact.org/amyah.php](https://spectrum-impact.org/amyah.php) — `en`, 104 tokens, 3 env hits — keywords: `sustainability`×1, `natural`×1, `sustainable`×1
10. [https://spectrum-impact.org/cityflo.php](https://spectrum-impact.org/cityflo.php) — `en`, 90 tokens, 1 env hits — keywords: `emissions`×1
11. [https://spectrum-impact.org/copenhagen-atomics.php](https://spectrum-impact.org/copenhagen-atomics.php) — `en`, 68 tokens, 0 env hits
12. [https://spectrum-impact.org/ipsmf.php](https://spectrum-impact.org/ipsmf.php) — `en`, 139 tokens, 0 env hits
13. [https://spectrum-impact.org/binbag.php](https://spectrum-impact.org/binbag.php) — `en`, 127 tokens, 3 env hits — keywords: `recycling`×2, `waste`×1
14. [https://spectrum-impact.org/ashaya.php](https://spectrum-impact.org/ashaya.php) — `en`, 84 tokens, 3 env hits — keywords: `waste`×2, `recycling`×1
15. [https://spectrum-impact.org/terra-do.php](https://spectrum-impact.org/terra-do.php) — `en`, 92 tokens, 4 env hits — keywords: `climate`×4

## Env-word breakdown (matched, in original language)

- `energy` × 20
- `climate` × 19
- `waste` × 8
- `carbon` × 7
- `sustainable` × 7
- `water` × 6
- `recycling` × 4
- `sustainability` × 4
- `natural` × 4
- `environment` × 3
- `solar` × 3
- `environmental` × 2
- `environments` × 1
- `air` × 1
- `pollution` × 1
- `ecologically` × 1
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
