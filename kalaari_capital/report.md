# Word Count Report: https://www.kalaari.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,455
- **env_word_count:** 66
- **env_orientation_raw:** 0.53%

## Multi-language alternates declared by site

- `en` → [https://kalaari.com/](https://kalaari.com/)

## Sources cited (pages crawled)

1. [https://kalaari.com/](https://kalaari.com/) — `en`, 926 tokens, 1 env hits — keywords: `environments`×1
2. [https://kalaari.com/the-imperative-of-security-in-iot-environments](https://kalaari.com/the-imperative-of-security-in-iot-environments) — `en`, 2,393 tokens, 8 env hits — keywords: `environments`×4, `environment`×4
3. [https://kalaari.com/reports/wired-for-impact-women-in-indai-report](https://kalaari.com/reports/wired-for-impact-women-in-indai-report) — `en`, 156 tokens, 0 env hits
4. [https://kalaari.com/myths-about-success-do-we-really-know-it-all](https://kalaari.com/myths-about-success-do-we-really-know-it-all) — `en`, 1,486 tokens, 2 env hits — keywords: `environment`×1, `erodes`×1
5. [https://kalaari.com/from-working-with-social-impact-startups-to-venture-capital](https://kalaari.com/from-working-with-social-impact-startups-to-venture-capital) — `en`, 644 tokens, 2 env hits — keywords: `climate`×1, `water`×1
6. [https://kalaari.com/wired-for-impact-women-in-indai-report](https://kalaari.com/wired-for-impact-women-in-indai-report) — `en`, 156 tokens, 0 env hits
7. [https://kalaari.com/company](https://kalaari.com/company) — `en`, 738 tokens, 0 env hits
8. [https://kalaari.com/why-we-invested-in-nudgebee](https://kalaari.com/why-we-invested-in-nudgebee) — `en`, 1,720 tokens, 3 env hits — keywords: `wasted`×2, `environments`×1
9. [https://kalaari.com/reports/india-alpha-the-techade-of-opportunity](https://kalaari.com/reports/india-alpha-the-techade-of-opportunity) — `en`, 421 tokens, 1 env hits — keywords: `energy`×1
10. [https://kalaari.com/investor-relations](https://kalaari.com/investor-relations) — `en`, 278 tokens, 0 env hits
11. [https://kalaari.com/why-we-invested-in-hirebound](https://kalaari.com/why-we-invested-in-hirebound) — `en`, 1,425 tokens, 1 env hits — keywords: `natural`×1
12. [https://kalaari.com/reports/saas-from-scratch-founder-playbook-2026-edition](https://kalaari.com/reports/saas-from-scratch-founder-playbook-2026-edition) — `en`, 124 tokens, 0 env hits
13. [https://kalaari.com/deconstruct-raises-8-million-series-a](https://kalaari.com/deconstruct-raises-8-million-series-a) — `en`, 580 tokens, 0 env hits
14. [https://kalaari.com/pitch](https://kalaari.com/pitch) — `en`, 315 tokens, 0 env hits
15. [https://kalaari.com/why-we-invested-in-resilience-ai](https://kalaari.com/why-we-invested-in-resilience-ai) — `en`, 1,093 tokens, 48 env hits — keywords: `climate`×36, `sustainability`×6, `sustainable`×3, `environment`×2, `ecological`×1

## Env-word breakdown (matched, in original language)

- `climate` × 37
- `environment` × 7
- `environments` × 6
- `sustainability` × 6
- `sustainable` × 3
- `wasted` × 2
- `erodes` × 1
- `water` × 1
- `energy` × 1
- `natural` × 1
- `ecological` × 1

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
