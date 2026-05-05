# Word Count Report: https://qbncapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,220
- **env_word_count:** 6
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://qbncapital.com/](https://qbncapital.com/)

## Sources cited (pages crawled)

1. [https://qbncapital.com/](https://qbncapital.com/) — `en`, 162 tokens, 0 env hits
2. [https://qbncapital.com/support](https://qbncapital.com/support) — `en`, 217 tokens, 0 env hits
3. [https://qbncapital.com/post/des-2024](https://qbncapital.com/post/des-2024) — `en`, 10 tokens, 0 env hits
4. [https://qbncapital.com/post/ilex-closes-us-4-5-million-pre-series-a-round](https://qbncapital.com/post/ilex-closes-us-4-5-million-pre-series-a-round) — `en`, 673 tokens, 0 env hits
5. [https://qbncapital.com/invest](https://qbncapital.com/invest) — `en`, 228 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://qbncapital.com/latest-news](https://qbncapital.com/latest-news) — `en`, 791 tokens, 1 env hits — keywords: `energy`×1
7. [https://qbncapital.com/team-1](https://qbncapital.com/team-1) — `en`, 38 tokens, 0 env hits
8. [https://qbncapital.com/post/cyberport-venture-capital-forum-2025](https://qbncapital.com/post/cyberport-venture-capital-forum-2025) — `en`, 13 tokens, 0 env hits
9. [https://qbncapital.com/portfolio-companies](https://qbncapital.com/portfolio-companies) — `en`, 342 tokens, 0 env hits
10. [https://qbncapital.com/post/navenio-to-provide-location-technology-for-cleveland-clinic-london-s-new-hospital](https://qbncapital.com/post/navenio-to-provide-location-technology-for-cleveland-clinic-london-s-new-hospital) — `en`, 340 tokens, 0 env hits
11. [https://qbncapital.com/post/hkbitex-closes-10m-deal-with-korean-conglomerate-hong-kong-listed-company-and-fintech-vcs](https://qbncapital.com/post/hkbitex-closes-10m-deal-with-korean-conglomerate-hong-kong-listed-company-and-fintech-vcs) — `en`, 545 tokens, 0 env hits
12. [https://qbncapital.com/post/navenio-raises-9m-for-its-hospital-workforce-ai-platform](https://qbncapital.com/post/navenio-raises-9m-for-its-hospital-workforce-ai-platform) — `en`, 414 tokens, 1 env hits — keywords: `environment`×1
13. [https://qbncapital.com/post/amplyfi-lands-usd-5m-for-ai-platform-that-analyses-the-world-s-structured-and-unstructured-data](https://qbncapital.com/post/amplyfi-lands-usd-5m-for-ai-platform-that-analyses-the-world-s-structured-and-unstructured-data) — `en`, 471 tokens, 2 env hits — keywords: `energy`×1, `natural`×1
14. [https://qbncapital.com/post/nowcm-broadens-its-primary-bonds-offering-with-the-addition-of-nivaura-s-digital-technology-solution](https://qbncapital.com/post/nowcm-broadens-its-primary-bonds-offering-with-the-addition-of-nivaura-s-digital-technology-solution) — `en`, 696 tokens, 1 env hits — keywords: `environment`×1
15. [https://qbncapital.com/latest-news/categories/investments](https://qbncapital.com/latest-news/categories/investments) — `en`, 280 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `environment` × 2
- `sustainable` × 1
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
