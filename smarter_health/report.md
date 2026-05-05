# Word Count Report: https://www.smarterhealth.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,074
- **env_word_count:** 12
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://smarterhealth.sg/](https://smarterhealth.sg/)

## Sources cited (pages crawled)

1. [https://smarterhealth.sg/](https://smarterhealth.sg/) — `en`, 995 tokens, 2 env hits — keywords: `waste`×1, `environment`×1
2. [https://smarterhealth.sg/providers](https://smarterhealth.sg/providers) — `en`, 212 tokens, 0 env hits
3. [https://smarterhealth.sg/specialists](https://smarterhealth.sg/specialists) — `en`, 142 tokens, 0 env hits
4. [https://smarterhealth.sg/newsroom](https://smarterhealth.sg/newsroom) — `en`, 311 tokens, 0 env hits
5. [https://smarterhealth.sg/payors](https://smarterhealth.sg/payors) — `en`, 267 tokens, 0 env hits
6. [https://smarterhealth.sg/cdn-cgi/l/email-protection](https://smarterhealth.sg/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
7. [https://smarterhealth.sg/foundation-healthcare-holdings-pte-ltd-enters-hong-kong-market-with-the-implementation-of-smarter-healths-digital-pre-authorisation-platform-for-fwd-hong-kong](https://smarterhealth.sg/foundation-healthcare-holdings-pte-ltd-enters-hong-kong-market-with-the-implementation-of-smarter-healths-digital-pre-authorisation-platform-for-fwd-hong-kong) — `en`, 878 tokens, 1 env hits — keywords: `waste`×1
8. [https://smarterhealth.sg/health-catalyst-partners-smarter-health-transform-payor-market-southeastasia](https://smarterhealth.sg/health-catalyst-partners-smarter-health-transform-payor-market-southeastasia) — `en`, 530 tokens, 2 env hits — keywords: `waste`×2
9. [https://smarterhealth.sg/smarter-health-partners-with-prudential-to-expand-health-offerings-on-pulse-by-prudential](https://smarterhealth.sg/smarter-health-partners-with-prudential-to-expand-health-offerings-on-pulse-by-prudential) — `en`, 659 tokens, 0 env hits
10. [https://smarterhealth.sg/singapore-based-healthtech-startup-smarter-health-raises-5-15-million-sgd-to-transform-healthcare-in-the-region](https://smarterhealth.sg/singapore-based-healthtech-startup-smarter-health-raises-5-15-million-sgd-to-transform-healthcare-in-the-region) — `en`, 864 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://smarterhealth.sg/establishment-of-foundation-healthcare-holdings](https://smarterhealth.sg/establishment-of-foundation-healthcare-holdings) — `en`, 576 tokens, 2 env hits — keywords: `waste`×1, `sustainable`×1
12. [https://smarterhealth.sg/partners](https://smarterhealth.sg/partners) — `en`, 336 tokens, 0 env hits
13. [https://smarterhealth.sg/?ae_global_templates=social-icons](https://smarterhealth.sg/?ae_global_templates=social-icons) — `en`, 995 tokens, 2 env hits — keywords: `waste`×1, `environment`×1
14. [https://smarterhealth.sg/?ae_global_templates=contact-icons](https://smarterhealth.sg/?ae_global_templates=contact-icons) — `en`, 995 tokens, 2 env hits — keywords: `waste`×1, `environment`×1
15. [https://smarterhealth.sg/category/news-press-releases](https://smarterhealth.sg/category/news-press-releases) — `en`, 314 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 7
- `environment` × 3
- `sustainable` × 2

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
