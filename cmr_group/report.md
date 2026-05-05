# Word Count Report: https://www.cmr-group.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** fr
- **languages_available:** fr (primary: `fr`)
- **translated:** 0
- **total_word_count:** 9,181
- **env_word_count:** 49
- **env_orientation_raw:** 0.53%

## Multi-language alternates declared by site

- `fr` → [https://cmr-group.com/](https://cmr-group.com/)

## Sources cited (pages crawled)

1. [https://cmr-group.com/](https://cmr-group.com/) — `fr`, 480 tokens, 0 env hits
2. [https://cmr-group.com/chargee-de-missions-marketing-communication-cdi-hf](https://cmr-group.com/chargee-de-missions-marketing-communication-cdi-hf) — `fr`, 811 tokens, 0 env hits
3. [https://cmr-group.com/power-solutions](https://cmr-group.com/power-solutions) — `fr`, 996 tokens, 0 env hits
4. [https://cmr-group.com/hydro](https://cmr-group.com/hydro) — `fr`, 295 tokens, 0 env hits
5. [https://cmr-group.com/rail-transport-commun](https://cmr-group.com/rail-transport-commun) — `fr`, 263 tokens, 0 env hits
6. [https://cmr-group.com/qui-sommes-nous](https://cmr-group.com/qui-sommes-nous) — `fr`, 1,317 tokens, 3 env hits — keywords: `recyclage`×2, `emission`×1
7. [https://cmr-group.com/en/about-us](https://cmr-group.com/en/about-us) — `en`, 1,148 tokens, 31 env hits — keywords: `energy`×10, `sustainable`×7, `environment`×5, `environmental`×2, `carbon`×2, `sustainability`×1, `water`×1, `recycle`×1, `waste`×1, `recycling`×1
8. [https://cmr-group.com/nucleaire](https://cmr-group.com/nucleaire) — `fr`, 428 tokens, 0 env hits
9. [https://cmr-group.com/en](https://cmr-group.com/en) — `en`, 339 tokens, 9 env hits — keywords: `energy`×4, `environment`×1, `carbon`×1, `environments`×1, `sustainable`×1, `sustainability`×1
10. [https://cmr-group.com/en/strengthening-our-commitment-to-sustainability-at-cmr-tunisia](https://cmr-group.com/en/strengthening-our-commitment-to-sustainability-at-cmr-tunisia) — `en`, 201 tokens, 6 env hits — keywords: `sustainability`×4, `sustainable`×1, `environment`×1
11. [https://cmr-group.com/cmr-present-au-salon-asia-pacific-maritime-apm-a-singapour](https://cmr-group.com/cmr-present-au-salon-asia-pacific-maritime-apm-a-singapour) — `fr`, 191 tokens, 0 env hits
12. [https://cmr-group.com/renforcer-notre-engagement-en-faveur-du-developpement-durable-chez-cmr-tunisie](https://cmr-group.com/renforcer-notre-engagement-en-faveur-du-developpement-durable-chez-cmr-tunisie) — `fr`, 249 tokens, 0 env hits
13. [https://cmr-group.com/talents](https://cmr-group.com/talents) — `fr`, 1,516 tokens, 0 env hits
14. [https://cmr-group.com/stanislas-heydenreich-nomme-directeur-cmr-rail-defense](https://cmr-group.com/stanislas-heydenreich-nomme-directeur-cmr-rail-defense) — `fr`, 389 tokens, 0 env hits
15. [https://cmr-group.com/cablage-electrique](https://cmr-group.com/cablage-electrique) — `fr`, 558 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 14
- `sustainable` × 9
- `environment` × 7
- `sustainability` × 6
- `carbon` × 3
- `recyclage` × 2
- `environmental` × 2
- `emission` × 1
- `water` × 1
- `recycle` × 1
- `waste` × 1
- `recycling` × 1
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
