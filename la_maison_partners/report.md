# Word Count Report: https://www.lamaisonpartners.fr

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** fr
- **languages_available:** fr, en (primary: `fr`)
- **translated:** 0
- **total_word_count:** 4,705
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `fr` → [https://www.lamaisonpartners.fr/](https://www.lamaisonpartners.fr/)
- `en` → [https://www.lamaisonpartners.fr/en/](https://www.lamaisonpartners.fr/en/)

## Sources cited (pages crawled)

1. [https://lamaisonpartners.fr/](https://lamaisonpartners.fr/) — `fr`, 298 tokens, 0 env hits
2. [https://lamaisonpartners.fr/organox-leve-142-millions-de-dollars-pour-transformer-la-transplantation-dorganes](https://lamaisonpartners.fr/organox-leve-142-millions-de-dollars-pour-transformer-la-transplantation-dorganes) — `fr`, 283 tokens, 1 env hits — keywords: `conservation`×1
3. [https://lamaisonpartners.fr/venture-capital](https://lamaisonpartners.fr/venture-capital) — `fr`, 223 tokens, 0 env hits
4. [https://lamaisonpartners.fr/fonds](https://lamaisonpartners.fr/fonds) — `fr`, 148 tokens, 0 env hits
5. [https://lamaisonpartners.fr/la-maison-nextgen-reunit-eric-trappier-gilles-keppel-et-jean-christophe-collin](https://lamaisonpartners.fr/la-maison-nextgen-reunit-eric-trappier-gilles-keppel-et-jean-christophe-collin) — `fr`, 565 tokens, 0 env hits
6. [https://lamaisonpartners.fr/growth-lbo](https://lamaisonpartners.fr/growth-lbo) — `fr`, 213 tokens, 0 env hits
7. [https://lamaisonpartners.fr/strategies/fonds](https://lamaisonpartners.fr/strategies/fonds) — `fr`, 148 tokens, 0 env hits
8. [https://lamaisonpartners.fr/nos-actus](https://lamaisonpartners.fr/nos-actus) — `fr`, 268 tokens, 0 env hits
9. [https://lamaisonpartners.fr/strategies/venture-capital](https://lamaisonpartners.fr/strategies/venture-capital) — `fr`, 223 tokens, 0 env hits
10. [https://lamaisonpartners.fr/via-sintroduit-en-bourse-a-new-york](https://lamaisonpartners.fr/via-sintroduit-en-bourse-a-new-york) — `fr`, 276 tokens, 0 env hits
11. [https://lamaisonpartners.fr/la-maison-partners-renforce-son-capital-avec-lentree-du-management-et-dactionnaires-strategiques-pour-accelerer-sa-croissance](https://lamaisonpartners.fr/la-maison-partners-renforce-son-capital-avec-lentree-du-management-et-dactionnaires-strategiques-pour-accelerer-sa-croissance) — `fr`, 1,061 tokens, 0 env hits
12. [https://lamaisonpartners.fr/en](https://lamaisonpartners.fr/en) — `en`, 243 tokens, 0 env hits
13. [https://lamaisonpartners.fr/a-propos](https://lamaisonpartners.fr/a-propos) — `fr`, 281 tokens, 0 env hits
14. [https://lamaisonpartners.fr/i-tracing-et-bridewell-unissent-leurs-forces-pour-creer-un-leader-independant-de-la-cybersecurite-en-europe](https://lamaisonpartners.fr/i-tracing-et-bridewell-unissent-leurs-forces-pour-creer-un-leader-independant-de-la-cybersecurite-en-europe) — `fr`, 262 tokens, 0 env hits
15. [https://lamaisonpartners.fr/strategies/growth-lbo](https://lamaisonpartners.fr/strategies/growth-lbo) — `fr`, 213 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `conservation` × 1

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
