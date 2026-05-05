# Word Count Report: https://www.raise.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** fr
- **languages_available:** fr, en (primary: `fr`)
- **translated:** 0
- **total_word_count:** 14,885
- **env_word_count:** 6
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `fr` → [https://www.raise.co](https://www.raise.co)
- `en` → [https://en.raise.co](https://en.raise.co)

## Sources cited (pages crawled)

1. [https://raise.co/](https://raise.co/) — `fr`, 722 tokens, 0 env hits
2. [https://raise.co/esg](https://raise.co/esg) — `fr`, 435 tokens, 0 env hits
3. [https://raise.co/activites/raise-impact](https://raise.co/activites/raise-impact) — `fr`, 1,843 tokens, 3 env hits — keywords: `recharge`×2, `energy`×1
4. [https://raise.co/mission](https://raise.co/mission) — `fr`, 642 tokens, 0 env hits
5. [https://raise.co/about](https://raise.co/about) — `fr`, 901 tokens, 0 env hits
6. [https://raise.co/blog-post/raise-impact-i-nomme-laureat-toutes-categories-fonds-a-impact-de-lannee-aux-private-equity-wire-european-awards-2026](https://raise.co/blog-post/raise-impact-i-nomme-laureat-toutes-categories-fonds-a-impact-de-lannee-aux-private-equity-wire-european-awards-2026) — `fr`, 574 tokens, 0 env hits
7. [https://raise.co/blog-post/le-groupe-oui-care-ouvre-son-capital-a-la-banque-des-territoires-bnp-paribas-developpement-et-raise-impact-pour-repondre-aux-enjeux-du-vieillissement-et-renforcer-son-ancrage-territorial-en-france-comme-a-linternational](https://raise.co/blog-post/le-groupe-oui-care-ouvre-son-capital-a-la-banque-des-territoires-bnp-paribas-developpement-et-raise-impact-pour-repondre-aux-enjeux-du-vieillissement-et-renforcer-son-ancrage-territorial-en-france-comme-a-linternational) — `fr`, 1,406 tokens, 0 env hits
8. [https://raise.co/entites/raise-impact](https://raise.co/entites/raise-impact) — `?`, 0 tokens, 0 env hits
9. [https://raise.co/activites/raise-seed-for-good](https://raise.co/activites/raise-seed-for-good) — `fr`, 1,437 tokens, 2 env hits — keywords: `carbon`×1, `recyclage`×1
10. [https://raise.co/activites/raise-ventures](https://raise.co/activites/raise-ventures) — `fr`, 1,444 tokens, 0 env hits
11. [https://raise.co/activites/raise-invest](https://raise.co/activites/raise-invest) — `fr`, 2,826 tokens, 1 env hits — keywords: `carbon`×1
12. [https://raise.co/gouvernance](https://raise.co/gouvernance) — `fr`, 164 tokens, 0 env hits
13. [https://raise.co/activites/domaine-la-plume](https://raise.co/activites/domaine-la-plume) — `?`, 0 tokens, 0 env hits
14. [https://raise.co/activites/raise-reim](https://raise.co/activites/raise-reim) — `fr`, 2,491 tokens, 0 env hits
15. [https://raise.co/activites/raise-immo-impact](https://raise.co/activites/raise-immo-impact) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `recharge` × 2
- `carbon` × 2
- `energy` × 1
- `recyclage` × 1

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
