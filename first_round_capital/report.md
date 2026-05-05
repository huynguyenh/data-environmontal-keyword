# Word Count Report: https://www.firstround.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,832
- **env_word_count:** 17
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://firstround.com/](https://firstround.com/)

## Sources cited (pages crawled)

1. [https://firstround.com/](https://firstround.com/) — `en`, 1,325 tokens, 3 env hits — keywords: `carbon`×1, `emissions`×1, `watered-down`×1
2. [https://firstround.com/companies/notion](https://firstround.com/companies/notion) — `en`, 999 tokens, 0 env hits
3. [https://firstround.com/pmf](https://firstround.com/pmf) — `en`, 1,461 tokens, 1 env hits — keywords: `watered-down`×1
4. [https://firstround.com/companies?category=all&q=rillet](https://firstround.com/companies?category=all&q=rillet) — `en`, 50 tokens, 0 env hits
5. [https://firstround.com/companies?category=all&q=serval](https://firstround.com/companies?category=all&q=serval) — `en`, 45 tokens, 0 env hits
6. [https://firstround.com/who-we-back](https://firstround.com/who-we-back) — `en`, 2,211 tokens, 2 env hits — keywords: `carbon`×1, `emissions`×1
7. [https://firstround.com/companies/roblox](https://firstround.com/companies/roblox) — `en`, 1,051 tokens, 1 env hits — keywords: `natural`×1
8. [https://firstround.com/team](https://firstround.com/team) — `en`, 413 tokens, 0 env hits
9. [https://firstround.com/how-we-work](https://firstround.com/how-we-work) — `en`, 1,244 tokens, 1 env hits — keywords: `environment`×1
10. [https://firstround.com/companies?category=all&q=parallel](https://firstround.com/companies?category=all&q=parallel) — `en`, 47 tokens, 0 env hits
11. [https://firstround.com/companies](https://firstround.com/companies) — `en`, 764 tokens, 0 env hits
12. [https://firstround.com/companies/clay](https://firstround.com/companies/clay) — `en`, 530 tokens, 1 env hits — keywords: `environment`×1
13. [https://firstround.com/companies?category=all&q=square](https://firstround.com/companies?category=all&q=square) — `en`, 46 tokens, 0 env hits
14. [https://firstround.com/angel-track](https://firstround.com/angel-track) — `en`, 1,094 tokens, 2 env hits — keywords: `carbon`×2
15. [https://firstround.com/levels](https://firstround.com/levels) — `en`, 13,552 tokens, 6 env hits — keywords: `watered-down`×1, `wasted`×1, `waste`×1, `sustainable`×1, `waters`×1, `water`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 4
- `watered-down` × 3
- `emissions` × 2
- `environment` × 2
- `natural` × 1
- `wasted` × 1
- `waste` × 1
- `sustainable` × 1
- `waters` × 1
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
