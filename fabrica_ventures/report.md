# Word Count Report: https://www.fabricaventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,132
- **env_word_count:** 5
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://fabricaventures.com/](https://fabricaventures.com/)

## Sources cited (pages crawled)

1. [https://fabricaventures.com/](https://fabricaventures.com/) — `en`, 130 tokens, 0 env hits
2. [https://fabricaventures.com/building-to-the-mission-not-to-spec](https://fabricaventures.com/building-to-the-mission-not-to-spec) — `en`, 541 tokens, 1 env hits — keywords: `air`×1
3. [https://fabricaventures.com/team](https://fabricaventures.com/team) — `en`, 264 tokens, 0 env hits
4. [https://fabricaventures.com/selection-criteria](https://fabricaventures.com/selection-criteria) — `en`, 47 tokens, 0 env hits
5. [https://fabricaventures.com/why-late-stage-vc](https://fabricaventures.com/why-late-stage-vc) — `en`, 476 tokens, 0 env hits
6. [https://fabricaventures.com/portfolio](https://fabricaventures.com/portfolio) — `en`, 34 tokens, 0 env hits
7. [https://fabricaventures.com/the-most-powerful-technology-law-in-history](https://fabricaventures.com/the-most-powerful-technology-law-in-history) — `en`, 944 tokens, 2 env hits — keywords: `watershed`×1, `environment`×1
8. [https://fabricaventures.com/ai-ml-platforms](https://fabricaventures.com/ai-ml-platforms) — `en`, 457 tokens, 0 env hits
9. [https://fabricaventures.com/the-intelligent-content-platform](https://fabricaventures.com/the-intelligent-content-platform) — `en`, 425 tokens, 0 env hits
10. [https://fabricaventures.com/tokens-as-a-service-taas](https://fabricaventures.com/tokens-as-a-service-taas) — `en`, 454 tokens, 0 env hits
11. [https://fabricaventures.com/servicetitan-the-operating-system-that-powers-the-trade](https://fabricaventures.com/servicetitan-the-operating-system-that-powers-the-trade) — `en`, 492 tokens, 1 env hits — keywords: `landscaping`×1
12. [https://fabricaventures.com/one-integrated-physical-security-platform](https://fabricaventures.com/one-integrated-physical-security-platform) — `en`, 413 tokens, 1 env hits — keywords: `environmental`×1
13. [https://fabricaventures.com/everything-is-technology](https://fabricaventures.com/everything-is-technology) — `en`, 801 tokens, 0 env hits
14. [https://fabricaventures.com/our-most-valuable-portfolio-company-yet](https://fabricaventures.com/our-most-valuable-portfolio-company-yet) — `en`, 442 tokens, 0 env hits
15. [https://fabricaventures.com/fabrica-ventures-featured-in-cb-insights-case-study](https://fabricaventures.com/fabrica-ventures-featured-in-cb-insights-case-study) — `en`, 212 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 1
- `watershed` × 1
- `environment` × 1
- `landscaping` × 1
- `environmental` × 1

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
