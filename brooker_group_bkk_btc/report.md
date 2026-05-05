# Word Count Report: https://www.brookergroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, th (primary: `en`)
- **translated:** 0
- **total_word_count:** 22,239
- **env_word_count:** 55
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://www.brookergroup.com/](https://www.brookergroup.com/)
- `th` → [https://www.brookergroup.com/th/](https://www.brookergroup.com/th/)

## Sources cited (pages crawled)

1. [https://brookergroup.com/](https://brookergroup.com/) — `en`, 1,064 tokens, 1 env hits — keywords: `environmental`×1
2. [https://brookergroup.com/about-us](https://brookergroup.com/about-us) — `en`, 2,724 tokens, 6 env hits — keywords: `environmentally`×2, `water`×2, `environment`×1, `sustainable`×1
3. [https://brookergroup.com/corporate-social-responsiblities](https://brookergroup.com/corporate-social-responsiblities) — `en`, 2,737 tokens, 30 env hits — keywords: `water`×11, `environment`×7, `sustainability`×3, `conservation`×2, `natural`×2, `energy`×2, `environmental`×2, `solar`×1
4. [https://brookergroup.com/brook-esg](https://brookergroup.com/brook-esg) — `en`, 607 tokens, 8 env hits — keywords: `carbon`×5, `environmental`×1, `sustainable`×1, `climate`×1
5. [https://brookergroup.com/th/about-us-th](https://brookergroup.com/th/about-us-th) — `th`, 632 tokens, 0 env hits
6. [https://brookergroup.com/th/brook-esg-th](https://brookergroup.com/th/brook-esg-th) — `en`, 520 tokens, 5 env hits — keywords: `carbon`×4, `climate`×1
7. [https://brookergroup.com/our_services](https://brookergroup.com/our_services) — `en`, 1,064 tokens, 1 env hits — keywords: `environmental`×1
8. [https://brookergroup.com/our-services](https://brookergroup.com/our-services) — `en`, 1,213 tokens, 1 env hits — keywords: `environments`×1
9. [https://brookergroup.com/brook-digital-asset/medai-coverage-en](https://brookergroup.com/brook-digital-asset/medai-coverage-en) — `en`, 1,685 tokens, 1 env hits — keywords: `environmental`×1
10. [https://brookergroup.com/shareholder-information](https://brookergroup.com/shareholder-information) — `en`, 5,315 tokens, 0 env hits
11. [https://brookergroup.com/investor-relations](https://brookergroup.com/investor-relations) — `en`, 804 tokens, 1 env hits — keywords: `environment`×1
12. [https://brookergroup.com/brookai](https://brookergroup.com/brookai) — `en`, 1,328 tokens, 0 env hits
13. [https://brookergroup.com/financial-information](https://brookergroup.com/financial-information) — `en`, 954 tokens, 0 env hits
14. [https://brookergroup.com/th](https://brookergroup.com/th) — `th`, 615 tokens, 0 env hits
15. [https://brookergroup.com/intellectual-property](https://brookergroup.com/intellectual-property) — `en`, 977 tokens, 1 env hits — keywords: `preserved`×1

## Env-word breakdown (matched, in original language)

- `water` × 13
- `environment` × 9
- `carbon` × 9
- `environmental` × 6
- `sustainability` × 3
- `sustainable` × 2
- `environmentally` × 2
- `conservation` × 2
- `natural` × 2
- `energy` × 2
- `climate` × 2
- `solar` × 1
- `environments` × 1
- `preserved` × 1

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
