# Word Count Report: https://www.xendit.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id, zh, th (primary: `en`)
- **translated:** 0
- **total_word_count:** 28,708
- **env_word_count:** 7
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://www.xendit.co/en-sg/](https://www.xendit.co/en-sg/)
- `id` → [https://www.xendit.co/id/](https://www.xendit.co/id/)
- `zh` → [https://www.xendit.co/zh-h5/](https://www.xendit.co/zh-h5/)
- `th` → [https://www.xendit.co/th/](https://www.xendit.co/th/)

## Sources cited (pages crawled)

1. [https://xendit.co/en](https://xendit.co/en) — `en`, 1,584 tokens, 0 env hits
2. [https://xendit.co/en/products/cross-border-payments](https://xendit.co/en/products/cross-border-payments) — `en`, 713 tokens, 0 env hits
3. [https://xendit.co/en/products/subscriptions](https://xendit.co/en/products/subscriptions) — `en`, 1,226 tokens, 1 env hits — keywords: `water`×1
4. [https://xendit.co/en/investment-services-solutions](https://xendit.co/en/investment-services-solutions) — `en`, 1,009 tokens, 0 env hits
5. [https://xendit.co/en/insurance-solutions](https://xendit.co/en/insurance-solutions) — `en`, 1,346 tokens, 1 env hits — keywords: `erode`×1
6. [https://xendit.co/en/products/xenplatform](https://xendit.co/en/products/xenplatform) — `en`, 1,159 tokens, 0 env hits
7. [https://xendit.co/en/products/early-settlement](https://xendit.co/en/products/early-settlement) — `en`, 817 tokens, 0 env hits
8. [https://xendit.co/en/products/all-payment-methods](https://xendit.co/en/products/all-payment-methods) — `en`, 1,712 tokens, 0 env hits
9. [https://xendit.co/en/products/expense-management](https://xendit.co/en/products/expense-management) — `en`, 725 tokens, 0 env hits
10. [https://xendit.co/en/company/xendit-licenses](https://xendit.co/en/company/xendit-licenses) — `en`, 641 tokens, 0 env hits
11. [https://xendit.co/en/products/fraud-detection](https://xendit.co/en/products/fraud-detection) — `en`, 898 tokens, 1 env hits — keywords: `environment`×1
12. [https://xendit.co/en/products/e-money-as-a-service](https://xendit.co/en/products/e-money-as-a-service) — `en`, 796 tokens, 0 env hits
13. [https://xendit.co/en/outsourcing-solutions](https://xendit.co/en/outsourcing-solutions) — `en`, 923 tokens, 0 env hits
14. [https://xendit.co/en/xendit-service-agreement](https://xendit.co/en/xendit-service-agreement) — `en`, 14,184 tokens, 3 env hits — keywords: `natural`×2, `environment`×1
15. [https://xendit.co/en/products/xenpayout](https://xendit.co/en/products/xenpayout) — `en`, 975 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `natural` × 2
- `water` × 1
- `erode` × 1
- `energy` × 1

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
