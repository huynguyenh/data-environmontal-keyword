# Word Count Report: https://www.iglooinsure.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id, th, ms, vn, ph, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,953
- **env_word_count:** 22
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://iglooinsure.com/ph/](https://iglooinsure.com/ph/)
- `id` → [https://iglooinsure.com/id/](https://iglooinsure.com/id/)
- `th` → [https://iglooinsure.com/th/](https://iglooinsure.com/th/)
- `ms` → [https://iglooinsure.com/my/](https://iglooinsure.com/my/)
- `vn` → [https://iglooinsure.com/vn/](https://iglooinsure.com/vn/)
- `ph` → _(location unknown)_
- `vi` → _(location unknown)_

## Sources cited (pages crawled)

1. [https://iglooinsure.com/](https://iglooinsure.com/) — `en`, 606 tokens, 0 env hits
2. [https://iglooinsure.com/about-us](https://iglooinsure.com/about-us) — `en`, 1,502 tokens, 0 env hits
3. [https://iglooinsure.com/sustainable-development-goals-contribution](https://iglooinsure.com/sustainable-development-goals-contribution) — `en`, 563 tokens, 7 env hits — keywords: `sustainable`×7
4. [https://iglooinsure.com/th/about-us](https://iglooinsure.com/th/about-us) — `th`, 272 tokens, 0 env hits
5. [https://iglooinsure.com/ph/about-us](https://iglooinsure.com/ph/about-us) — `en`, 1,502 tokens, 0 env hits
6. [https://iglooinsure.com/ph/sustainable-development-goals-contribution](https://iglooinsure.com/ph/sustainable-development-goals-contribution) — `en`, 563 tokens, 7 env hits — keywords: `sustainable`×7
7. [https://iglooinsure.com/my/sustainable-development-goals-contribution](https://iglooinsure.com/my/sustainable-development-goals-contribution) — `en`, 563 tokens, 7 env hits — keywords: `sustainable`×7
8. [https://iglooinsure.com/my/about-us](https://iglooinsure.com/my/about-us) — `en`, 1,426 tokens, 0 env hits
9. [https://iglooinsure.com/products/mobile-phone-insurance](https://iglooinsure.com/products/mobile-phone-insurance) — `en`, 713 tokens, 1 env hits — keywords: `water`×1
10. [https://iglooinsure.com/our-technology](https://iglooinsure.com/our-technology) — `en`, 378 tokens, 0 env hits
11. [https://iglooinsure.com/tech-solutions/agency-management-solution](https://iglooinsure.com/tech-solutions/agency-management-solution) — `en`, 1,057 tokens, 0 env hits
12. [https://iglooinsure.com/tech-solutions/partner-sales-solution](https://iglooinsure.com/tech-solutions/partner-sales-solution) — `en`, 528 tokens, 0 env hits
13. [https://iglooinsure.com/products/cyber-security](https://iglooinsure.com/products/cyber-security) — `en`, 302 tokens, 0 env hits
14. [https://iglooinsure.com/products/loan-protection](https://iglooinsure.com/products/loan-protection) — `en`, 486 tokens, 0 env hits
15. [https://iglooinsure.com/products/automobile-insurance](https://iglooinsure.com/products/automobile-insurance) — `en`, 492 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 21
- `water` × 1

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
