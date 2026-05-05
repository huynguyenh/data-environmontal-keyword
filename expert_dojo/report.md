# Word Count Report: https://www.expertdojo.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,066
- **env_word_count:** 31
- **env_orientation_raw:** 0.31%

## Multi-language alternates declared by site

- `en` → [https://expertdojo.com/](https://expertdojo.com/)

## Sources cited (pages crawled)

1. [https://expertdojo.com/](https://expertdojo.com/) — `en`, 703 tokens, 0 env hits
2. [https://expertdojo.com/about-us](https://expertdojo.com/about-us) — `en`, 285 tokens, 0 env hits
3. [https://expertdojo.com/islamic-finance-and-esg-presents-the-next-global-opportunity-for-growth](https://expertdojo.com/islamic-finance-and-esg-presents-the-next-global-opportunity-for-growth) — `en`, 476 tokens, 1 env hits — keywords: `environmental`×1
4. [https://expertdojo.com/expert-dojo-is-impacting](https://expertdojo.com/expert-dojo-is-impacting) — `en`, 797 tokens, 0 env hits
5. [https://expertdojo.com/elude-talks-about-business-development](https://expertdojo.com/elude-talks-about-business-development) — `en`, 396 tokens, 0 env hits
6. [https://expertdojo.com/investment-update-why-were-excited-about-lved-com](https://expertdojo.com/investment-update-why-were-excited-about-lved-com) — `en`, 619 tokens, 0 env hits
7. [https://expertdojo.com/maximize-ltv-through-base-segmentation-the-key-to-sustainable-growth](https://expertdojo.com/maximize-ltv-through-base-segmentation-the-key-to-sustainable-growth) — `en`, 1,545 tokens, 13 env hits — keywords: `sustainable`×9, `sustainability`×4
8. [https://expertdojo.com/expert-dojo-investment-update-backing-unests-mission-to-simplify-family-financial-planning](https://expertdojo.com/expert-dojo-investment-update-backing-unests-mission-to-simplify-family-financial-planning) — `en`, 500 tokens, 0 env hits
9. [https://expertdojo.com/expert-dojo-invests-in-impactablex-pioneering-ai-powered-social-impact-measurement](https://expertdojo.com/expert-dojo-invests-in-impactablex-pioneering-ai-powered-social-impact-measurement) — `en`, 637 tokens, 13 env hits — keywords: `environmental`×6, `sustainable`×2, `sustainability`×2, `carbon`×1, `emission`×1, `energy`×1
10. [https://expertdojo.com/how-does-a-fractional-vp-sales-make-an-impact](https://expertdojo.com/how-does-a-fractional-vp-sales-make-an-impact) — `en`, 1,240 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
11. [https://expertdojo.com/impact-dark-social-lead-generation-business-2025](https://expertdojo.com/impact-dark-social-lead-generation-business-2025) — `en`, 764 tokens, 2 env hits — keywords: `waters`×1, `energy`×1
12. [https://expertdojo.com/featured-in](https://expertdojo.com/featured-in) — `en`, 578 tokens, 0 env hits
13. [https://expertdojo.com/featured_in/ignite-vc-rethinking-venture-capital-ethics-and-impact-with-brian-mac-mahon-of-expert-dojo](https://expertdojo.com/featured_in/ignite-vc-rethinking-venture-capital-ethics-and-impact-with-brian-mac-mahon-of-expert-dojo) — `en`, 218 tokens, 0 env hits
14. [https://expertdojo.com/growth-program](https://expertdojo.com/growth-program) — `?`, 0 tokens, 0 env hits
15. [https://expertdojo.com/scout-program](https://expertdojo.com/scout-program) — `en`, 1,308 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 12
- `environmental` × 7
- `sustainability` × 6
- `energy` × 2
- `carbon` × 1
- `emission` × 1
- `environments` × 1
- `waters` × 1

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
