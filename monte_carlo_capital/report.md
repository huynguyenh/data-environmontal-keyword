# Word Count Report: https://www.montecarlocap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,860
- **env_word_count:** 36
- **env_orientation_raw:** 0.74%

## Multi-language alternates declared by site

- `en` → [https://montecarlocap.com/](https://montecarlocap.com/)

## Sources cited (pages crawled)

1. [https://montecarlocap.com/](https://montecarlocap.com/) — `en`, 436 tokens, 0 env hits
2. [https://montecarlocap.com/portfolio-company-news-starcloud-raises-170m-series-a](https://montecarlocap.com/portfolio-company-news-starcloud-raises-170m-series-a) — `en`, 460 tokens, 5 env hits — keywords: `energy`×4, `solar`×1
3. [https://montecarlocap.com/new-fund-investment-samara](https://montecarlocap.com/new-fund-investment-samara) — `en`, 523 tokens, 5 env hits — keywords: `emissions`×2, `air`×2, `solar`×1
4. [https://montecarlocap.com/investor-information](https://montecarlocap.com/investor-information) — `en`, 344 tokens, 0 env hits
5. [https://montecarlocap.com/pitch-us](https://montecarlocap.com/pitch-us) — `en`, 7 tokens, 0 env hits
6. [https://montecarlocap.com/companies](https://montecarlocap.com/companies) — `de`, 93 tokens, 0 env hits
7. [https://montecarlocap.com/sfdr-disclosures](https://montecarlocap.com/sfdr-disclosures) — `en`, 832 tokens, 23 env hits — keywords: `sustainability`×18, `environmental`×3, `sustainable`×2
8. [https://montecarlocap.com/news](https://montecarlocap.com/news) — `en`, 739 tokens, 0 env hits
9. [https://montecarlocap.com/ai-and-autonomy-at-the-centre-of-modern-defense](https://montecarlocap.com/ai-and-autonomy-at-the-centre-of-modern-defense) — `en`, 521 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
10. [https://montecarlocap.com/ian](https://montecarlocap.com/ian) — `en`, 173 tokens, 0 env hits
11. [https://montecarlocap.com/portfolio-company-news-assetwatch-raises-75-mio-series-c](https://montecarlocap.com/portfolio-company-news-assetwatch-raises-75-mio-series-c) — `en`, 473 tokens, 1 env hits — keywords: `wasting`×1
12. [https://montecarlocap.com/company/born-2](https://montecarlocap.com/company/born-2) — `en`, 47 tokens, 0 env hits
13. [https://montecarlocap.com/company/chaiz](https://montecarlocap.com/company/chaiz) — `en`, 82 tokens, 0 env hits
14. [https://montecarlocap.com/company/corflow](https://montecarlocap.com/company/corflow) — `en`, 70 tokens, 0 env hits
15. [https://montecarlocap.com/company/direto-tech](https://montecarlocap.com/company/direto-tech) — `en`, 60 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 18
- `energy` × 4
- `environmental` × 3
- `solar` × 2
- `emissions` × 2
- `air` × 2
- `sustainable` × 2
- `natural` × 1
- `environment` × 1
- `wasting` × 1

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
