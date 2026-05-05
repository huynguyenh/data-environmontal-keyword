# Word Count Report: https://www.fuel.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,760
- **env_word_count:** 23
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://fuel.ventures/](https://fuel.ventures/)

## Sources cited (pages crawled)

1. [https://fuel.ventures/](https://fuel.ventures/) — `en`, 1,385 tokens, 1 env hits — keywords: `natural`×1
2. [https://fuel.ventures/13m-pre-seed-investment-to-power-theodosians-mission-to-reinvent-cybersecurity-and-tackle-data-breaches](https://fuel.ventures/13m-pre-seed-investment-to-power-theodosians-mission-to-reinvent-cybersecurity-and-tackle-data-breaches) — `en`, 577 tokens, 0 env hits
3. [https://fuel.ventures/leading-discord-ai-insights-platform-levellr-raises-25m-seed-investment-from-fuel-ventures-and-video-games-legends](https://fuel.ventures/leading-discord-ai-insights-platform-levellr-raises-25m-seed-investment-from-fuel-ventures-and-video-games-legends) — `en`, 987 tokens, 0 env hits
4. [https://fuel.ventures/deaku-closes-480k-pre-seed-round-led-to-replace-fragmented-creator-tools-with-one-intelligent-ai-powered-platform](https://fuel.ventures/deaku-closes-480k-pre-seed-round-led-to-replace-fragmented-creator-tools-with-one-intelligent-ai-powered-platform) — `en`, 612 tokens, 1 env hits — keywords: `environment`×1
5. [https://fuel.ventures/16-million-investment-to-transform-decision-making-through-cutting-edge-asset-allocation-technology](https://fuel.ventures/16-million-investment-to-transform-decision-making-through-cutting-edge-asset-allocation-technology) — `en`, 723 tokens, 1 env hits — keywords: `environment`×1
6. [https://fuel.ventures/eis-eligibility-criteria](https://fuel.ventures/eis-eligibility-criteria) — `en`, 405 tokens, 1 env hits — keywords: `energy`×1
7. [https://fuel.ventures/our-portfolio](https://fuel.ventures/our-portfolio) — `en`, 2,677 tokens, 6 env hits — keywords: `sustainable`×2, `sustainability`×1, `energy`×1, `carbon`×1, `emissions`×1
8. [https://fuel.ventures/press](https://fuel.ventures/press) — `en`, 1,081 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://fuel.ventures/building-value-in-the-next-phase-of-the-economy](https://fuel.ventures/building-value-in-the-next-phase-of-the-economy) — `en`, 4,936 tokens, 7 env hits — keywords: `environment`×3, `energy`×3, `environments`×1
10. [https://fuel.ventures/news](https://fuel.ventures/news) — `en`, 1,444 tokens, 4 env hits — keywords: `energy`×2, `solar`×2
11. [https://fuel.ventures/risk-warning](https://fuel.ventures/risk-warning) — `en`, 437 tokens, 0 env hits
12. [https://fuel.ventures/advisers](https://fuel.ventures/advisers) — `en`, 1,024 tokens, 0 env hits
13. [https://fuel.ventures/seis-tax-relief-guide](https://fuel.ventures/seis-tax-relief-guide) — `en`, 401 tokens, 0 env hits
14. [https://fuel.ventures/our-team](https://fuel.ventures/our-team) — `en`, 1,593 tokens, 1 env hits — keywords: `energy`×1
15. [https://fuel.ventures/submit-pitch](https://fuel.ventures/submit-pitch) — `en`, 478 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 8
- `environment` × 5
- `sustainable` × 3
- `solar` × 2
- `natural` × 1
- `sustainability` × 1
- `carbon` × 1
- `emissions` × 1
- `environments` × 1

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
