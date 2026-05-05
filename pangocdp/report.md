# Word Count Report: https://pangocdp.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,910
- **env_word_count:** 4
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://pangocdp.com/en/](https://pangocdp.com/en/)
- `vi` → [https://pangocdp.com/vi/](https://pangocdp.com/vi/)

## Sources cited (pages crawled)

1. [https://pangocdp.com/en](https://pangocdp.com/en) — `en`, 1,080 tokens, 0 env hits
2. [https://pangocdp.com/en/about-us](https://pangocdp.com/en/about-us) — `en`, 442 tokens, 0 env hits
3. [https://pangocdp.com/en/usecase/send-messages-to-your-customers-about-products-theyve-added-to-their-cart](https://pangocdp.com/en/usecase/send-messages-to-your-customers-about-products-theyve-added-to-their-cart) — `en`, 222 tokens, 0 env hits
4. [https://pangocdp.com/en/customer-stories/education-spa-service](https://pangocdp.com/en/customer-stories/education-spa-service) — `en`, 115 tokens, 0 env hits
5. [https://pangocdp.com/en/product](https://pangocdp.com/en/product) — `en`, 1,430 tokens, 1 env hits — keywords: `recharges`×1
6. [https://pangocdp.com/en/product/fmcg](https://pangocdp.com/en/product/fmcg) — `en`, 1,164 tokens, 1 env hits — keywords: `recharges`×1
7. [https://pangocdp.com/en/product/automotive-real-estate](https://pangocdp.com/en/product/automotive-real-estate) — `en`, 956 tokens, 0 env hits
8. [https://pangocdp.com/en/product/edu-spa-service](https://pangocdp.com/en/product/edu-spa-service) — `en`, 997 tokens, 0 env hits
9. [https://pangocdp.com/en/product/retail](https://pangocdp.com/en/product/retail) — `en`, 1,098 tokens, 0 env hits
10. [https://pangocdp.com/en/product/electronic-distribution](https://pangocdp.com/en/product/electronic-distribution) — `en`, 932 tokens, 0 env hits
11. [https://pangocdp.com/en/customer-stories/cellphones-x-pangocdp](https://pangocdp.com/en/customer-stories/cellphones-x-pangocdp) — `en`, 1,037 tokens, 0 env hits
12. [https://pangocdp.com/en/customer-stories/vua-bia-x-the-master-channel](https://pangocdp.com/en/customer-stories/vua-bia-x-the-master-channel) — `en`, 1,542 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://pangocdp.com/en/customer-stories/vus-optimizes-student-enrollment-and-care-on-zalo-4x-increase-in-quality-leads](https://pangocdp.com/en/customer-stories/vus-optimizes-student-enrollment-and-care-on-zalo-4x-increase-in-quality-leads) — `en`, 1,617 tokens, 0 env hits
14. [https://pangocdp.com/en/partners](https://pangocdp.com/en/partners) — `en`, 243 tokens, 0 env hits
15. [https://pangocdp.com/en/customer-stories/nutifood-x-master-channel](https://pangocdp.com/en/customer-stories/nutifood-x-master-channel) — `en`, 1,035 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `recharges` × 2
- `sustainable` × 1
- `sustainability` × 1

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
