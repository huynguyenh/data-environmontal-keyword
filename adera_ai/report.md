# Word Count Report: https://www.aderaglobal.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,349
- **env_word_count:** 3
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://www.aderaglobal.com/en/](https://www.aderaglobal.com/en/)
- `zh` → [https://www.aderaglobal.com/zh/](https://www.aderaglobal.com/zh/)

## Sources cited (pages crawled)

1. [https://aderaglobal.com/](https://aderaglobal.com/) — `en`, 1,027 tokens, 2 env hits — keywords: `climate`×1, `environment`×1
2. [https://aderaglobal.com/about](https://aderaglobal.com/about) — `en`, 611 tokens, 0 env hits
3. [https://aderaglobal.com/about-adera-global](https://aderaglobal.com/about-adera-global) — `en`, 21 tokens, 0 env hits
4. [https://aderaglobal.com/about-adera-global/corporate-profile](https://aderaglobal.com/about-adera-global/corporate-profile) — `en`, 22 tokens, 0 env hits
5. [https://aderaglobal.com/about-adera-global/adera-group-of-companies](https://aderaglobal.com/about-adera-global/adera-group-of-companies) — `en`, 26 tokens, 0 env hits
6. [https://aderaglobal.com/about-adera-global/milestones](https://aderaglobal.com/about-adera-global/milestones) — `en`, 184 tokens, 0 env hits
7. [https://aderaglobal.com/solutions/digital-e-commerce-ecosystem/digital-e-commerce-suite](https://aderaglobal.com/solutions/digital-e-commerce-ecosystem/digital-e-commerce-suite) — `en`, 362 tokens, 0 env hits
8. [https://aderaglobal.com/by-industry/government/digitization-services](https://aderaglobal.com/by-industry/government/digitization-services) — `en`, 344 tokens, 0 env hits
9. [https://aderaglobal.com/stories/service-never-sleeps](https://aderaglobal.com/stories/service-never-sleeps) — `en`, 356 tokens, 0 env hits
10. [https://aderaglobal.com/solutions/digital-branch-automation/workflow-automation](https://aderaglobal.com/solutions/digital-branch-automation/workflow-automation) — `en`, 342 tokens, 0 env hits
11. [https://aderaglobal.com/solutions/digital-id/unified-biometric-management](https://aderaglobal.com/solutions/digital-id/unified-biometric-management) — `en`, 578 tokens, 0 env hits
12. [https://aderaglobal.com/2021/07/19/adera-and-pcs-indonesia-collaborate-to-provide-ekyc-and-automation-solutions-to-the-indonesian-market](https://aderaglobal.com/2021/07/19/adera-and-pcs-indonesia-collaborate-to-provide-ekyc-and-automation-solutions-to-the-indonesian-market) — `en`, 462 tokens, 0 env hits
13. [https://aderaglobal.com/productsolutions](https://aderaglobal.com/productsolutions) — `en`, 303 tokens, 0 env hits
14. [https://aderaglobal.com/solutions/digital-id/secured-e-kyc](https://aderaglobal.com/solutions/digital-id/secured-e-kyc) — `en`, 298 tokens, 1 env hits — keywords: `watermarks`×1
15. [https://aderaglobal.com/solutions/digital-branch-automation/remote-terminal-management](https://aderaglobal.com/solutions/digital-branch-automation/remote-terminal-management) — `en`, 413 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 1
- `environment` × 1
- `watermarks` × 1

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
