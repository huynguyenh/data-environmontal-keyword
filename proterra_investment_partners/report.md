# Word Count Report: https://www.proterrapartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,106
- **env_word_count:** 77
- **env_orientation_raw:** 1.08%

## Multi-language alternates declared by site

- `en` → [https://proterrapartners.com/](https://proterrapartners.com/)

## Sources cited (pages crawled)

1. [https://proterrapartners.com/](https://proterrapartners.com/) — `en`, 506 tokens, 6 env hits — keywords: `sustainable`×5, `waste`×1
2. [https://proterrapartners.com/sustainable-agriculture](https://proterrapartners.com/sustainable-agriculture) — `en`, 614 tokens, 23 env hits — keywords: `sustainable`×15, `waste`×2, `energy`×1, `environmental`×1, `emissions`×1, `natural`×1, `fertilizer`×1, `environments`×1
3. [https://proterrapartners.com/growth-equity](https://proterrapartners.com/growth-equity) — `en`, 472 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://proterrapartners.com/net-lease](https://proterrapartners.com/net-lease) — `en`, 730 tokens, 5 env hits — keywords: `sustainable`×1, `preserving`×1, `waste`×1, `fertilizers`×1, `sustainability`×1
5. [https://proterrapartners.com/california-residents-ccpa](https://proterrapartners.com/california-residents-ccpa) — `en`, 535 tokens, 0 env hits
6. [https://proterrapartners.com/disclosures/mifidpru-8](https://proterrapartners.com/disclosures/mifidpru-8) — `en`, 810 tokens, 0 env hits
7. [https://proterrapartners.com/proterra-credit](https://proterrapartners.com/proterra-credit) — `en`, 490 tokens, 2 env hits — keywords: `sustainable`×2
8. [https://proterrapartners.com/disclosures/sfdr](https://proterrapartners.com/disclosures/sfdr) — `en`, 897 tokens, 23 env hits — keywords: `sustainability`×18, `sustainable`×4, `environmental`×1
9. [https://proterrapartners.com/proterra-farmland](https://proterrapartners.com/proterra-farmland) — `en`, 423 tokens, 6 env hits — keywords: `sustainable`×3, `environmental`×2, `sustainability`×1
10. [https://proterrapartners.com/proterra-asia](https://proterrapartners.com/proterra-asia) — `en`, 179 tokens, 2 env hits — keywords: `environmental`×2
11. [https://proterrapartners.com/proterra-value-investors](https://proterrapartners.com/proterra-value-investors) — `en`, 65 tokens, 0 env hits
12. [https://proterrapartners.com/team](https://proterrapartners.com/team) — `en`, 675 tokens, 7 env hits — keywords: `sustainable`×5, `sustainability`×2
13. [https://proterrapartners.com/press](https://proterrapartners.com/press) — `en`, 126 tokens, 0 env hits
14. [https://proterrapartners.com/navigating-a-divided-food-consumer](https://proterrapartners.com/navigating-a-divided-food-consumer) — `en`, 506 tokens, 2 env hits — keywords: `erosion`×1, `environmentwill`×1
15. [https://proterrapartners.com/teams/aaron-mosentine](https://proterrapartners.com/teams/aaron-mosentine) — `en`, 78 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 36
- `sustainability` × 22
- `environmental` × 6
- `waste` × 4
- `energy` × 1
- `emissions` × 1
- `natural` × 1
- `fertilizer` × 1
- `environments` × 1
- `preserving` × 1
- `fertilizers` × 1
- `erosion` × 1
- `environmentwill` × 1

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
