# Word Count Report: https://www.thoughtfull.world

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,534
- **env_word_count:** 47
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://thoughtfull.world/](https://thoughtfull.world/)

## Sources cited (pages crawled)

1. [https://thoughtfull.world/](https://thoughtfull.world/) — `en`, 1,714 tokens, 2 env hits — keywords: `energy`×2
2. [https://thoughtfull.world/about-us](https://thoughtfull.world/about-us) — `en`, 689 tokens, 0 env hits
3. [https://thoughtfull.world/product/all-about-parents-emotionally-conscious-and-flexible-parenting](https://thoughtfull.world/product/all-about-parents-emotionally-conscious-and-flexible-parenting) — `en`, 214 tokens, 0 env hits
4. [https://thoughtfull.world/product/better-together-everyday-interactions-lasting-impact-part-1](https://thoughtfull.world/product/better-together-everyday-interactions-lasting-impact-part-1) — `en`, 212 tokens, 0 env hits
5. [https://thoughtfull.world/product/effective-communications-mastering-the-art-of-impactful-connection](https://thoughtfull.world/product/effective-communications-mastering-the-art-of-impactful-connection) — `en`, 215 tokens, 0 env hits
6. [https://thoughtfull.world/product/new-digital-environments-decluttering-the-online-world](https://thoughtfull.world/product/new-digital-environments-decluttering-the-online-world) — `en`, 226 tokens, 6 env hits — keywords: `environments`×2, `sustainable`×2, `environmental`×1, `energy`×1
7. [https://thoughtfull.world/product/new-sustainable-living-small-steps-big-impact](https://thoughtfull.world/product/new-sustainable-living-small-steps-big-impact) — `en`, 228 tokens, 9 env hits — keywords: `sustainable`×4, `environmental`×3, `environment`×1, `sustainability`×1
8. [https://thoughtfull.world/product/new-the-ripple-effect-how-your-environment-shapes-your-wellbeing](https://thoughtfull.world/product/new-the-ripple-effect-how-your-environment-shapes-your-wellbeing) — `en`, 246 tokens, 10 env hits — keywords: `environmental`×3, `energy`×3, `environment`×2, `environments`×2
9. [https://thoughtfull.world/product/quality-into-action-setting-values-in-motion](https://thoughtfull.world/product/quality-into-action-setting-values-in-motion) — `en`, 215 tokens, 0 env hits
10. [https://thoughtfull.world/solutions/corporate-wellness-program](https://thoughtfull.world/solutions/corporate-wellness-program) — `en`, 1,613 tokens, 2 env hits — keywords: `energy`×2
11. [https://thoughtfull.world/solutions/organisational-mental-wellness-assessment](https://thoughtfull.world/solutions/organisational-mental-wellness-assessment) — `en`, 1,136 tokens, 11 env hits — keywords: `sustainable`×6, `environments`×2, `erode`×1, `energy`×1, `environment`×1
12. [https://thoughtfull.world/platform/insights-dashboard](https://thoughtfull.world/platform/insights-dashboard) — `en`, 1,449 tokens, 2 env hits — keywords: `energy`×2
13. [https://thoughtfull.world/platform/therapists](https://thoughtfull.world/platform/therapists) — `en`, 13,864 tokens, 0 env hits
14. [https://thoughtfull.world/platform/text-based-coaching-therapy](https://thoughtfull.world/platform/text-based-coaching-therapy) — `en`, 1,725 tokens, 3 env hits — keywords: `energy`×2, `environment`×1
15. [https://thoughtfull.world/solutions/mhfrw](https://thoughtfull.world/solutions/mhfrw) — `en`, 788 tokens, 2 env hits — keywords: `environment`×1, `environments`×1

## Env-word breakdown (matched, in original language)

- `energy` × 13
- `sustainable` × 12
- `environments` × 7
- `environmental` × 7
- `environment` × 6
- `sustainability` × 1
- `erode` × 1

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
