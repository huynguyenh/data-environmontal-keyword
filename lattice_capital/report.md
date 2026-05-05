# Word Count Report: https://www.lattice.fund

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,773
- **env_word_count:** 18
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://lattice.fund/](https://lattice.fund/)

## Sources cited (pages crawled)

1. [https://lattice.fund/](https://lattice.fund/) — `en`, 57 tokens, 0 env hits
2. [https://lattice.fund/about-us](https://lattice.fund/about-us) — `en`, 283 tokens, 1 env hits — keywords: `energy`×1
3. [https://lattice.fund/portfolio](https://lattice.fund/portfolio) — `en`, 7 tokens, 0 env hits
4. [https://lattice.fund/writing-and-press](https://lattice.fund/writing-and-press) — `en`, 81 tokens, 0 env hits
5. [https://lattice.fund/writing-and-press/investing-in-takenos](https://lattice.fund/writing-and-press/investing-in-takenos) — `en`, 413 tokens, 0 env hits
6. [https://lattice.fund/writing-and-press/2023-seed-stage-retrospective](https://lattice.fund/writing-and-press/2023-seed-stage-retrospective) — `en`, 2,886 tokens, 4 env hits — keywords: `environment`×4
7. [https://lattice.fund/writing-and-press/investing-in-kairos](https://lattice.fund/writing-and-press/investing-in-kairos) — `en`, 514 tokens, 1 env hits — keywords: `natural`×1
8. [https://lattice.fund/2021-seed-report-data](https://lattice.fund/2021-seed-report-data) — `en`, 7 tokens, 0 env hits
9. [https://lattice.fund/writing-and-press/2021-seed-stage-retrospective](https://lattice.fund/writing-and-press/2021-seed-stage-retrospective) — `en`, 2,362 tokens, 2 env hits — keywords: `environment`×2
10. [https://lattice.fund/writing-and-press/2022-seed-stage-retrospective](https://lattice.fund/writing-and-press/2022-seed-stage-retrospective) — `en`, 2,960 tokens, 1 env hits — keywords: `preserving`×1
11. [https://lattice.fund/writing-and-press/a-notional-thesis](https://lattice.fund/writing-and-press/a-notional-thesis) — `en`, 1,734 tokens, 0 env hits
12. [https://lattice.fund/writing-and-press/exploring-the-limits-of-decentralized-governance](https://lattice.fund/writing-and-press/exploring-the-limits-of-decentralized-governance) — `en`, 3,403 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
13. [https://lattice.fund/writing-and-press/how-coala-pay-and-crypto-benefit-international-aid](https://lattice.fund/writing-and-press/how-coala-pay-and-crypto-benefit-international-aid) — `en`, 2,034 tokens, 6 env hits — keywords: `erode`×2, `environments`×1, `preserved`×1, `preserving`×1, `water`×1
14. [https://lattice.fund/writing-and-press/how-hashflow-used-project-galaxy-to-turbo-charge-to-600m-of-trading-volume](https://lattice.fund/writing-and-press/how-hashflow-used-project-galaxy-to-turbo-charge-to-600m-of-trading-volume) — `en`, 1,100 tokens, 0 env hits
15. [https://lattice.fund/writing-and-press/how-layer3-is-onboarding-the-next-million-dao-contributors](https://lattice.fund/writing-and-press/how-layer3-is-onboarding-the-next-million-dao-contributors) — `en`, 932 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `energy` × 2
- `preserving` × 2
- `erode` × 2
- `natural` × 1
- `sustainable` × 1
- `environments` × 1
- `preserved` × 1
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
