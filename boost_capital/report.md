# Word Count Report: https://www.boostkh.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,843
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://boostkh.com/](https://boostkh.com/)

## Sources cited (pages crawled)

1. [https://boostkh.com/](https://boostkh.com/) — `en`, 732 tokens, 0 env hits
2. [https://boostkh.com/our-impact-2](https://boostkh.com/our-impact-2) — `en`, 253 tokens, 0 env hits
3. [https://boostkh.com/our-impact](https://boostkh.com/our-impact) — `en`, 19 tokens, 0 env hits
4. [https://boostkh.com/about](https://boostkh.com/about) — `en`, 3 tokens, 0 env hits
5. [https://boostkh.com/external_posts/boost-co-founder-tells-us-about-delivering-financial-education-with-maximum-uptake-and-impact](https://boostkh.com/external_posts/boost-co-founder-tells-us-about-delivering-financial-education-with-maximum-uptake-and-impact) — `en`, 211 tokens, 0 env hits
6. [https://boostkh.com/financial-education](https://boostkh.com/financial-education) — `en`, 167 tokens, 0 env hits
7. [https://boostkh.com/customer-portal](https://boostkh.com/customer-portal) — `en`, 5 tokens, 0 env hits
8. [https://boostkh.com/news](https://boostkh.com/news) — `en`, 1,225 tokens, 1 env hits — keywords: `natural`×1
9. [https://boostkh.com/how-it-works](https://boostkh.com/how-it-works) — `en`, 409 tokens, 0 env hits
10. [https://boostkh.com/b2b2c-offerings](https://boostkh.com/b2b2c-offerings) — `en`, 91 tokens, 0 env hits
11. [https://boostkh.com/2023/08/17/boost-capital-lands-us2-5m-for-its-chat-based-bank-client-onboarding-platform](https://boostkh.com/2023/08/17/boost-capital-lands-us2-5m-for-its-chat-based-bank-client-onboarding-platform) — `en`, 239 tokens, 0 env hits
12. [https://boostkh.com/2024/09/10/new-feature-release-the-power-of-your-data-dashboard](https://boostkh.com/2024/09/10/new-feature-release-the-power-of-your-data-dashboard) — `en`, 458 tokens, 0 env hits
13. [https://boostkh.com/2025/05/05/watch-filipino-entrepreneurs-unboxing-chat-based-financial-services](https://boostkh.com/2025/05/05/watch-filipino-entrepreneurs-unboxing-chat-based-financial-services) — `en`, 903 tokens, 0 env hits
14. [https://boostkh.com/external_posts/mastercard-strive-community-showcases-boosts-knowledge-sharing-on-the-advantages-chat-based-services-have-over-apps](https://boostkh.com/external_posts/mastercard-strive-community-showcases-boosts-knowledge-sharing-on-the-advantages-chat-based-services-have-over-apps) — `en`, 145 tokens, 0 env hits
15. [https://boostkh.com/2023/01/31/boost-partners-with-musoni-core-banking-for-integrated-digital-onboarding](https://boostkh.com/2023/01/31/boost-partners-with-musoni-core-banking-for-integrated-digital-onboarding) — `en`, 983 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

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
