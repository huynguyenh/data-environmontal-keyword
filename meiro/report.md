# Word Count Report: https://www.meiro.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,212
- **env_word_count:** 14
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://meiro.io/](https://meiro.io/)

## Sources cited (pages crawled)

1. [https://meiro.io/](https://meiro.io/) — `en`, 1,169 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
2. [https://meiro.io/about](https://meiro.io/about) — `en`, 687 tokens, 0 env hits
3. [https://meiro.io/webinars/masterclass-crafting-impactful-customer-journeys](https://meiro.io/webinars/masterclass-crafting-impactful-customer-journeys) — `en`, 438 tokens, 0 env hits
4. [https://meiro.io/product/data-collection](https://meiro.io/product/data-collection) — `en`, 1,149 tokens, 1 env hits — keywords: `environment`×1
5. [https://meiro.io/product/smart-segmentation](https://meiro.io/product/smart-segmentation) — `en`, 680 tokens, 1 env hits — keywords: `natural`×1
6. [https://meiro.io/product/mobile-push](https://meiro.io/product/mobile-push) — `en`, 1,048 tokens, 1 env hits — keywords: `environment`×1
7. [https://meiro.io/product/whatsapp-marketing](https://meiro.io/product/whatsapp-marketing) — `en`, 1,006 tokens, 1 env hits — keywords: `environment`×1
8. [https://meiro.io/use-cases/churn-management](https://meiro.io/use-cases/churn-management) — `en`, 533 tokens, 1 env hits — keywords: `wasting`×1
9. [https://meiro.io/product/email](https://meiro.io/product/email) — `en`, 1,080 tokens, 1 env hits — keywords: `environment`×1
10. [https://meiro.io/success-story/der-touristik-leading-travel-company-in-europe-improves-marketing-roi-with-meiro-cdp](https://meiro.io/success-story/der-touristik-leading-travel-company-in-europe-improves-marketing-roi-with-meiro-cdp) — `en`, 1,430 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://meiro.io/industries/banking](https://meiro.io/industries/banking) — `en`, 828 tokens, 0 env hits
12. [https://meiro.io/industries/igaming](https://meiro.io/industries/igaming) — `en`, 1,026 tokens, 3 env hits — keywords: `wasted`×1, `wasting`×1, `environment`×1
13. [https://meiro.io/industries/health-beauty-retail](https://meiro.io/industries/health-beauty-retail) — `en`, 921 tokens, 0 env hits
14. [https://meiro.io/product/personalization](https://meiro.io/product/personalization) — `en`, 1,044 tokens, 1 env hits — keywords: `environment`×1
15. [https://meiro.io/product/customer-journey-orchestration-tool](https://meiro.io/product/customer-journey-orchestration-tool) — `en`, 1,173 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 8
- `wasting` × 2
- `environments` × 1
- `natural` × 1
- `sustainable` × 1
- `wasted` × 1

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
