# Word Count Report: https://www.saniel.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,183
- **env_word_count:** 2
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://saniel.vc/](https://saniel.vc/)

## Sources cited (pages crawled)

1. [https://saniel.vc/](https://saniel.vc/) — `en`, 226 tokens, 0 env hits
2. [https://saniel.vc/about](https://saniel.vc/about) — `en`, 254 tokens, 0 env hits
3. [https://saniel.vc/about-scaleup-scrapes-scars](https://saniel.vc/about-scaleup-scrapes-scars) — `en`, 456 tokens, 0 env hits
4. [https://saniel.vc/video/second-time-founder-permission-to-make-mistakes](https://saniel.vc/video/second-time-founder-permission-to-make-mistakes) — `en`, 335 tokens, 0 env hits
5. [https://saniel.vc/portfolio-items/deep-blue-company](https://saniel.vc/portfolio-items/deep-blue-company) — `en`, 110 tokens, 0 env hits
6. [https://saniel.vc/portfolio-items/cuttable](https://saniel.vc/portfolio-items/cuttable) — `en`, 76 tokens, 0 env hits
7. [https://saniel.vc/portfolio-items/style-sourcebook](https://saniel.vc/portfolio-items/style-sourcebook) — `en`, 68 tokens, 0 env hits
8. [https://saniel.vc/portfolio-items/leonardo-ai](https://saniel.vc/portfolio-items/leonardo-ai) — `en`, 52 tokens, 0 env hits
9. [https://saniel.vc/portfolio-items/grow-inc](https://saniel.vc/portfolio-items/grow-inc) — `en`, 66 tokens, 0 env hits
10. [https://saniel.vc/portfolio-items/equiem](https://saniel.vc/portfolio-items/equiem) — `en`, 79 tokens, 0 env hits
11. [https://saniel.vc/portfolio-items/plexus](https://saniel.vc/portfolio-items/plexus) — `en`, 84 tokens, 0 env hits
12. [https://saniel.vc/portfolio-items/honey-insurance](https://saniel.vc/portfolio-items/honey-insurance) — `en`, 100 tokens, 0 env hits
13. [https://saniel.vc/portfolio-items/matrak](https://saniel.vc/portfolio-items/matrak) — `en`, 63 tokens, 0 env hits
14. [https://saniel.vc/portfolio-items/safety-culture](https://saniel.vc/portfolio-items/safety-culture) — `en`, 58 tokens, 0 env hits
15. [https://saniel.vc/engineering-the-sales-machine-next-creating-customer-segments](https://saniel.vc/engineering-the-sales-machine-next-creating-customer-segments) — `en`, 1,156 tokens, 2 env hits — keywords: `waste`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `waste` × 1
- `sustainable` × 1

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
