# Word Count Report: https://www.informedventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,626
- **env_word_count:** 1
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://informedventures.com/](https://informedventures.com/)

## Sources cited (pages crawled)

1. [https://informedventures.com/](https://informedventures.com/) — `en`, 893 tokens, 0 env hits
2. [https://informedventures.com/pulse/gigsafe-raises-additional-4-75m-to-power-growth-for-ambitious-delivery-providers](https://informedventures.com/pulse/gigsafe-raises-additional-4-75m-to-power-growth-for-ambitious-delivery-providers) — `en`, 404 tokens, 0 env hits
3. [https://informedventures.com/pulse/glimpse-secures-10m-to-automate-deduction-management-for-cpg-brands](https://informedventures.com/pulse/glimpse-secures-10m-to-automate-deduction-management-for-cpg-brands) — `en`, 554 tokens, 0 env hits
4. [https://informedventures.com/pulse](https://informedventures.com/pulse) — `en`, 93 tokens, 0 env hits
5. [https://informedventures.com/portfolio](https://informedventures.com/portfolio) — `en`, 442 tokens, 0 env hits
6. [https://informedventures.com/blog](https://informedventures.com/blog) — `?`, 0 tokens, 0 env hits
7. [https://informedventures.com/pulse/autopoiesis-science-research-breakthrough-in-model-reasoning-and-new-funding-led-by-informed-ventures](https://informedventures.com/pulse/autopoiesis-science-research-breakthrough-in-model-reasoning-and-new-funding-led-by-informed-ventures) — `en`, 249 tokens, 0 env hits
8. [https://informedventures.com/team](https://informedventures.com/team) — `en`, 152 tokens, 0 env hits
9. [https://informedventures.com/pulse/fintern-featured-as-1-software-company](https://informedventures.com/pulse/fintern-featured-as-1-software-company) — `en`, 139 tokens, 0 env hits
10. [https://informedventures.com/pulse/venteur-secures-20m-series-a-to-transform-health-insurance-through-ai-powered-choice](https://informedventures.com/pulse/venteur-secures-20m-series-a-to-transform-health-insurance-through-ai-powered-choice) — `en`, 395 tokens, 0 env hits
11. [https://informedventures.com/pulse/portfolio-category](https://informedventures.com/pulse/portfolio-category) — `?`, 0 tokens, 0 env hits
12. [https://informedventures.com/pulse/team-author](https://informedventures.com/pulse/team-author) — `?`, 0 tokens, 0 env hits
13. [https://informedventures.com/portfolio/evereden](https://informedventures.com/portfolio/evereden) — `en`, 27 tokens, 0 env hits
14. [https://informedventures.com/team/sunny-kumar](https://informedventures.com/team/sunny-kumar) — `en`, 248 tokens, 1 env hits — keywords: `natural`×1
15. [https://informedventures.com/team-author?id=2650](https://informedventures.com/team-author?id=2650) — `en`, 30 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 1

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
