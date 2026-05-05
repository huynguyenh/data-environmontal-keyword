# Word Count Report: https://www.axisnow.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,437
- **env_word_count:** 10
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://www.axisnow.io/](https://www.axisnow.io/)
- `zh` → [https://www.axisnow.io/zh](https://www.axisnow.io/zh)

## Sources cited (pages crawled)

1. [https://axisnow.io/](https://axisnow.io/) — `en`, 411 tokens, 1 env hits — keywords: `environments`×1
2. [https://axisnow.io/about](https://axisnow.io/about) — `en`, 204 tokens, 1 env hits — keywords: `ecological`×1
3. [https://axisnow.io/zh/about](https://axisnow.io/zh/about) — `en`, 62 tokens, 0 env hits
4. [https://axisnow.io/use-cases/redundancy-availability](https://axisnow.io/use-cases/redundancy-availability) — `en`, 162 tokens, 0 env hits
5. [https://axisnow.io/use-cases/build-your-own-cdn](https://axisnow.io/use-cases/build-your-own-cdn) — `en`, 418 tokens, 1 env hits — keywords: `environment`×1
6. [https://axisnow.io/products/private-edge](https://axisnow.io/products/private-edge) — `en`, 312 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
7. [https://axisnow.io/use-cases/native-mobile-apps-sdk-suite](https://axisnow.io/use-cases/native-mobile-apps-sdk-suite) — `en`, 329 tokens, 1 env hits — keywords: `environment`×1
8. [https://axisnow.io/products/multi-edge](https://axisnow.io/products/multi-edge) — `en`, 167 tokens, 0 env hits
9. [https://axisnow.io/use-cases/automatic-https-ssl](https://axisnow.io/use-cases/automatic-https-ssl) — `en`, 240 tokens, 1 env hits — keywords: `environment`×1
10. [https://axisnow.io/use-cases/global-traffic-management](https://axisnow.io/use-cases/global-traffic-management) — `en`, 248 tokens, 1 env hits — keywords: `environment`×1
11. [https://axisnow.io/pricing](https://axisnow.io/pricing) — `en`, 390 tokens, 1 env hits — keywords: `environments`×1
12. [https://axisnow.io/zh](https://axisnow.io/zh) — `zh-cn`, 55 tokens, 0 env hits
13. [https://axisnow.io/?r=0](https://axisnow.io/?r=0) — `en`, 411 tokens, 1 env hits — keywords: `environments`×1
14. [https://axisnow.io/blog](https://axisnow.io/blog) — `en`, 28 tokens, 0 env hits
15. [https://axisnow.io/home/home-1](https://axisnow.io/home/home-1) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `environments` × 4
- `ecological` × 1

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
