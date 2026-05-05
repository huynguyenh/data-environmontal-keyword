# Word Count Report: https://www.validusgrp.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,146
- **env_word_count:** 7
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://validusgrp.com/](https://validusgrp.com/)

## Sources cited (pages crawled)

1. [https://validusgrp.com/](https://validusgrp.com/) — `en`, 602 tokens, 0 env hits
2. [https://validusgrp.com/business-hub/beginners-guide-all-you-need-to-know-about-business-loans](https://validusgrp.com/business-hub/beginners-guide-all-you-need-to-know-about-business-loans) — `en`, 1,001 tokens, 1 env hits — keywords: `environment`×1
3. [https://validusgrp.com/business-hub/about-news-details.html](https://validusgrp.com/business-hub/about-news-details.html) — `?`, 0 tokens, 0 env hits
4. [https://validusgrp.com/who-we-are](https://validusgrp.com/who-we-are) — `en`, 312 tokens, 0 env hits
5. [https://validusgrp.com/news-insights](https://validusgrp.com/news-insights) — `en`, 309 tokens, 0 env hits
6. [https://validusgrp.com/resources/news](https://validusgrp.com/resources/news) — `en`, 279 tokens, 0 env hits
7. [https://validusgrp.com/cdn-cgi/l/email-protection](https://validusgrp.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
8. [https://validusgrp.com/business-hub/invoice-purchase-order-financing-solutions-for-stronger-supply-chain](https://validusgrp.com/business-hub/invoice-purchase-order-financing-solutions-for-stronger-supply-chain) — `en`, 950 tokens, 3 env hits — keywords: `climate`×1, `sustainable`×1, `environment`×1
9. [https://validusgrp.com/business-hub/supply-chain-financing-a-tech-fuelled-solution-for-driving-sme-growth](https://validusgrp.com/business-hub/supply-chain-financing-a-tech-fuelled-solution-for-driving-sme-growth) — `en`, 1,119 tokens, 2 env hits — keywords: `environment`×1, `conserve`×1
10. [https://validusgrp.com/executive-insights/msmes-vn-struggle-capital-solutions-validus-ceo-investor-conference-2024](https://validusgrp.com/executive-insights/msmes-vn-struggle-capital-solutions-validus-ceo-investor-conference-2024) — `en`, 936 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://validusgrp.com/executive-insights/how-the-regulatory-framework-for-crowdfunding-platforms-in-southeast-asia-will-benefit-smes-and-investors](https://validusgrp.com/executive-insights/how-the-regulatory-framework-for-crowdfunding-platforms-in-southeast-asia-will-benefit-smes-and-investors) — `en`, 135 tokens, 0 env hits
12. [https://validusgrp.com/product/invoice-financing](https://validusgrp.com/product/invoice-financing) — `en`, 71 tokens, 0 env hits
13. [https://validusgrp.com/product/purchase-order-financing](https://validusgrp.com/product/purchase-order-financing) — `en`, 71 tokens, 0 env hits
14. [https://validusgrp.com/product/working-capital-financing-2](https://validusgrp.com/product/working-capital-financing-2) — `en`, 71 tokens, 0 env hits
15. [https://validusgrp.com/job_cat/technology](https://validusgrp.com/job_cat/technology) — `en`, 290 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `sustainable` × 2
- `climate` × 1
- `conserve` × 1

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
