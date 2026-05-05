# Word Count Report: https://www.indiaquotient.in

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,063
- **env_word_count:** 8
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://indiaquotient.in/](https://indiaquotient.in/)

## Sources cited (pages crawled)

1. [https://indiaquotient.in/](https://indiaquotient.in/) — `en`, 604 tokens, 0 env hits
2. [https://indiaquotient.in/founder-resources/startups-that-create-new-capacity-will-likely-be-much-more-valuable-than-aggregators](https://indiaquotient.in/founder-resources/startups-that-create-new-capacity-will-likely-be-much-more-valuable-than-aggregators) — `en`, 759 tokens, 0 env hits
3. [https://indiaquotient.in/aif-registration-details](https://indiaquotient.in/aif-registration-details) — `en`, 146 tokens, 0 env hits
4. [https://indiaquotient.in/community](https://indiaquotient.in/community) — `en`, 1,865 tokens, 2 env hits — keywords: `waterfield`×1, `sustainable`×1
5. [https://indiaquotient.in/founder-resources/what-the-mary-meeker-2016-report-tells-us-about-the-india-opportunity](https://indiaquotient.in/founder-resources/what-the-mary-meeker-2016-report-tells-us-about-the-india-opportunity) — `en`, 1,419 tokens, 0 env hits
6. [https://indiaquotient.in/team](https://indiaquotient.in/team) — `en`, 402 tokens, 0 env hits
7. [https://indiaquotient.in/resources](https://indiaquotient.in/resources) — `en`, 1,865 tokens, 2 env hits — keywords: `waterfield`×1, `sustainable`×1
8. [https://indiaquotient.in/portfolio](https://indiaquotient.in/portfolio) — `en`, 2,328 tokens, 3 env hits — keywords: `solar`×1, `energy`×1, `natural`×1
9. [https://indiaquotient.in/founder-resources/hack-your-fundraise-55909](https://indiaquotient.in/founder-resources/hack-your-fundraise-55909) — `en`, 908 tokens, 0 env hits
10. [https://indiaquotient.in/founder-resources/valuation-myth](https://indiaquotient.in/founder-resources/valuation-myth) — `en`, 916 tokens, 0 env hits
11. [https://indiaquotient.in/founder-resources/accidental-vc-entrepreneur](https://indiaquotient.in/founder-resources/accidental-vc-entrepreneur) — `en`, 928 tokens, 1 env hits — keywords: `environment`×1
12. [https://indiaquotient.in/founder-resources/goli-maar-vc-funding-ko](https://indiaquotient.in/founder-resources/goli-maar-vc-funding-ko) — `en`, 1,044 tokens, 0 env hits
13. [https://indiaquotient.in/founder-resources/timing-is-right-today-for-matchmaking-apps](https://indiaquotient.in/founder-resources/timing-is-right-today-for-matchmaking-apps) — `en`, 431 tokens, 0 env hits
14. [https://indiaquotient.in/founder-resources/10-reasons-why-walmarts-flipkart-acquisition-is-a-big-deal](https://indiaquotient.in/founder-resources/10-reasons-why-walmarts-flipkart-acquisition-is-a-big-deal) — `en`, 648 tokens, 0 env hits
15. [https://indiaquotient.in/founder-resources/the-modern-entrepreneur-is-fearless](https://indiaquotient.in/founder-resources/the-modern-entrepreneur-is-fearless) — `en`, 800 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterfield` × 2
- `sustainable` × 2
- `solar` × 1
- `energy` × 1
- `natural` × 1
- `environment` × 1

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
