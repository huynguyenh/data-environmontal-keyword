# Word Count Report: https://www.una-brands.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,504
- **env_word_count:** 18
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://www.una-brands.com/](https://www.una-brands.com/)
- `id` → [https://id.una-brands.com/](https://id.una-brands.com/)
- `zh` → [https://zh.una-brands.com/](https://zh.una-brands.com/)

## Sources cited (pages crawled)

1. [https://una-brands.com/](https://una-brands.com/) — `en`, 89 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://una-brands.com/home](https://una-brands.com/home) — `en`, 464 tokens, 0 env hits
3. [https://una-brands.com/partners](https://una-brands.com/partners) — `en`, 249 tokens, 0 env hits
4. [https://una-brands.com/archived-post](https://una-brands.com/archived-post) — `en`, 142 tokens, 0 env hits
5. [https://una-brands.com/archived-post/categories/public](https://una-brands.com/archived-post/categories/public) — `en`, 182 tokens, 0 env hits
6. [https://una-brands.com/post/moving-beyond-marketplaces-is-it-time-for-your-own-brand-site](https://una-brands.com/post/moving-beyond-marketplaces-is-it-time-for-your-own-brand-site) — `en`, 1,034 tokens, 0 env hits
7. [https://una-brands.com/post/logistics-in-a-nutshell-for-ecommerce-operations](https://una-brands.com/post/logistics-in-a-nutshell-for-ecommerce-operations) — `en`, 852 tokens, 1 env hits — keywords: `environments`×1
8. [https://una-brands.com/post/thriving-on-the-future-of-digitalization-social-media-marketing-essentials](https://una-brands.com/post/thriving-on-the-future-of-digitalization-social-media-marketing-essentials) — `en`, 1,096 tokens, 0 env hits
9. [https://una-brands.com/post/dtc-ecommerce-2023-keeping-your-lead-amidst-challenges](https://una-brands.com/post/dtc-ecommerce-2023-keeping-your-lead-amidst-challenges) — `en`, 876 tokens, 11 env hits — keywords: `sustainability`×4, `sustainable`×4, `environment`×1, `environmentally-conscious`×1, `environmental`×1
10. [https://una-brands.com/post/influencer-marketing-a-new-wave-of-content-creation](https://una-brands.com/post/influencer-marketing-a-new-wave-of-content-creation) — `en`, 1,128 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://una-brands.com/post/acquire-and-grow-fba-businesses](https://una-brands.com/post/acquire-and-grow-fba-businesses) — `en`, 533 tokens, 0 env hits
12. [https://una-brands.com/post/improve-your-cash-flow](https://una-brands.com/post/improve-your-cash-flow) — `en`, 918 tokens, 1 env hits — keywords: `climate`×1
13. [https://una-brands.com/post/selling-an-online-business](https://una-brands.com/post/selling-an-online-business) — `en`, 483 tokens, 0 env hits
14. [https://una-brands.com/post/top-5-strategies-to-grow-your-e-commerce-brand](https://una-brands.com/post/top-5-strategies-to-grow-your-e-commerce-brand) — `en`, 712 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
15. [https://una-brands.com/post/the-una-brands-acquisition-process-unearthed](https://una-brands.com/post/the-una-brands-acquisition-process-unearthed) — `en`, 746 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `sustainability` × 6
- `environments` × 1
- `environment` × 1
- `environmentally-conscious` × 1
- `environmental` × 1
- `climate` × 1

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
