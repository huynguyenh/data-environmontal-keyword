# Word Count Report: https://www.volopay.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id (primary: `en`)
- **translated:** 0
- **total_word_count:** 21,774
- **env_word_count:** 6
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://www.volopay.com/ca/](https://www.volopay.com/ca/)
- `id` → [https://www.volopay.com/id-id/](https://www.volopay.com/id-id/)

## Sources cited (pages crawled)

1. [https://volopay.com/](https://volopay.com/) — `en`, 1,197 tokens, 0 env hits
2. [https://volopay.com/about](https://volopay.com/about) — `en`, 175 tokens, 0 env hits
3. [https://volopay.com/about/press-kit](https://volopay.com/about/press-kit) — `en`, 178 tokens, 0 env hits
4. [https://volopay.com/sg/about/credit-terms](https://volopay.com/sg/about/credit-terms) — `en`, 7,495 tokens, 2 env hits — keywords: `preservation`×1, `natural`×1
5. [https://volopay.com/responsible-vulnerability-disclosure-program](https://volopay.com/responsible-vulnerability-disclosure-program) — `en`, 802 tokens, 0 env hits
6. [https://volopay.com/product](https://volopay.com/product) — `en`, 220 tokens, 0 env hits
7. [https://volopay.com/industries](https://volopay.com/industries) — `en`, 172 tokens, 0 env hits
8. [https://volopay.com/business-money-transfer](https://volopay.com/business-money-transfer) — `en`, 2,295 tokens, 2 env hits — keywords: `waste`×1, `environments`×1
9. [https://volopay.com/uk](https://volopay.com/uk) — `en`, 1,094 tokens, 0 env hits
10. [https://volopay.com/invoice-management](https://volopay.com/invoice-management) — `en`, 1,635 tokens, 0 env hits
11. [https://volopay.com/accounting-automation](https://volopay.com/accounting-automation) — `en`, 638 tokens, 0 env hits
12. [https://volopay.com/employee-reimbursement](https://volopay.com/employee-reimbursement) — `en`, 2,336 tokens, 0 env hits
13. [https://volopay.com/zohobooks-with-volopay](https://volopay.com/zohobooks-with-volopay) — `en`, 471 tokens, 1 env hits — keywords: `wasted`×1
14. [https://volopay.com/customer/millennium-hotels](https://volopay.com/customer/millennium-hotels) — `en`, 430 tokens, 0 env hits
15. [https://volopay.com/virtual-cards](https://volopay.com/virtual-cards) — `en`, 2,636 tokens, 1 env hits — keywords: `waste`×1

## Env-word breakdown (matched, in original language)

- `waste` × 2
- `preservation` × 1
- `natural` × 1
- `environments` × 1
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
