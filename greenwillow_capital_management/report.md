# Word Count Report: https://www.greenwillow.com.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,669
- **env_word_count:** 12
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://greenwillow.com.sg/](https://greenwillow.com.sg/)
- `zh` → [https://greenwillow.com.sg/zh/home-cn/](https://greenwillow.com.sg/zh/home-cn/)

## Sources cited (pages crawled)

1. [https://greenwillow.com.sg/](https://greenwillow.com.sg/) — `en`, 610 tokens, 0 env hits
2. [https://greenwillow.com.sg/about-us](https://greenwillow.com.sg/about-us) — `en`, 815 tokens, 6 env hits — keywords: `environment`×3, `sustainable`×2, `energy`×1
3. [https://greenwillow.com.sg/zi-care-secures-series-a-interest-to-be-led-by-the-oriza-greenwillow-technology-fund](https://greenwillow.com.sg/zi-care-secures-series-a-interest-to-be-led-by-the-oriza-greenwillow-technology-fund) — `en`, 629 tokens, 0 env hits
4. [https://greenwillow.com.sg/slingshot-2022](https://greenwillow.com.sg/slingshot-2022) — `en`, 276 tokens, 2 env hits — keywords: `environment`×1, `energy`×1
5. [https://greenwillow.com.sg/zh/home-cn](https://greenwillow.com.sg/zh/home-cn) — `mixed`, 117 tokens, 0 env hits
6. [https://greenwillow.com.sg/venture-capital](https://greenwillow.com.sg/venture-capital) — `en`, 469 tokens, 0 env hits
7. [https://greenwillow.com.sg/?page=2](https://greenwillow.com.sg/?page=2) — `en`, 610 tokens, 0 env hits
8. [https://greenwillow.com.sg/?page_id=72](https://greenwillow.com.sg/?page_id=72) — `?`, 0 tokens, 0 env hits
9. [https://greenwillow.com.sg/real-estate](https://greenwillow.com.sg/real-estate) — `en`, 233 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://greenwillow.com.sg/2022-jinji-lake-competition-singapore-finals-drafted](https://greenwillow.com.sg/2022-jinji-lake-competition-singapore-finals-drafted) — `en`, 210 tokens, 0 env hits
11. [https://greenwillow.com.sg/microtube-technologies](https://greenwillow.com.sg/microtube-technologies) — `en`, 557 tokens, 1 env hits — keywords: `environments`×1
12. [https://greenwillow.com.sg/willowmore](https://greenwillow.com.sg/willowmore) — `en`, 904 tokens, 2 env hits — keywords: `waste`×1, `water`×1
13. [https://greenwillow.com.sg/profileprint](https://greenwillow.com.sg/profileprint) — `en`, 886 tokens, 0 env hits
14. [https://greenwillow.com.sg/applications-2022-jinji-lake-competition](https://greenwillow.com.sg/applications-2022-jinji-lake-competition) — `en`, 283 tokens, 0 env hits
15. [https://greenwillow.com.sg/zh/microtube-technologies-2](https://greenwillow.com.sg/zh/microtube-technologies-2) — `zh-cn`, 70 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `sustainable` × 2
- `energy` × 2
- `sustainability` × 1
- `environments` × 1
- `waste` × 1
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
