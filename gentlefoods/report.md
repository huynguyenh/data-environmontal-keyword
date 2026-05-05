# Word Count Report: https://www.mygentlefoods.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,428
- **env_word_count:** 37
- **env_orientation_raw:** 0.35%

## Multi-language alternates declared by site

- `en` → [https://mygentlefoods.com/](https://mygentlefoods.com/)
- `zh` → [https://mygentlefoods.com/zh](https://mygentlefoods.com/zh)

## Sources cited (pages crawled)

1. [https://mygentlefoods.com/](https://mygentlefoods.com/) — `en`, 1,014 tokens, 0 env hits
2. [https://mygentlefoods.com/blogs/eating-well/small-bites-big-impact-the-gentlefoods-way](https://mygentlefoods.com/blogs/eating-well/small-bites-big-impact-the-gentlefoods-way) — `en`, 471 tokens, 0 env hits
3. [https://mygentlefoods.com/zh/blogs/eating-well/small-bites-big-impact-the-gentlefoods-way](https://mygentlefoods.com/zh/blogs/eating-well/small-bites-big-impact-the-gentlefoods-way) — `no`, 81 tokens, 0 env hits
4. [https://mygentlefoods.com/products/chicken-bento](https://mygentlefoods.com/products/chicken-bento) — `en`, 808 tokens, 4 env hits — keywords: `water`×4
5. [https://mygentlefoods.com/products/green-apple-and-longan-fruit-puree](https://mygentlefoods.com/products/green-apple-and-longan-fruit-puree) — `en`, 715 tokens, 3 env hits — keywords: `natural`×2, `water`×1
6. [https://mygentlefoods.com/products/green-bean-soup](https://mygentlefoods.com/products/green-bean-soup) — `en`, 712 tokens, 1 env hits — keywords: `water`×1
7. [https://mygentlefoods.com/products/mothers-day-bundle](https://mygentlefoods.com/products/mothers-day-bundle) — `en`, 1,180 tokens, 19 env hits — keywords: `water`×15, `natural`×2, `preservative`×2
8. [https://mygentlefoods.com/products/high-protein-mushroom-soup](https://mygentlefoods.com/products/high-protein-mushroom-soup) — `en`, 818 tokens, 1 env hits — keywords: `water`×1
9. [https://mygentlefoods.com/products/white-bee-hoon](https://mygentlefoods.com/products/white-bee-hoon) — `en`, 756 tokens, 3 env hits — keywords: `water`×3
10. [https://mygentlefoods.com/products/avocado-and-chocolate-pudding](https://mygentlefoods.com/products/avocado-and-chocolate-pudding) — `en`, 680 tokens, 1 env hits — keywords: `natural`×1
11. [https://mygentlefoods.com/products/scrambled-egg](https://mygentlefoods.com/products/scrambled-egg) — `en`, 776 tokens, 3 env hits — keywords: `energy`×1, `preservative`×1, `water`×1
12. [https://mygentlefoods.com/products/red-bean-soup](https://mygentlefoods.com/products/red-bean-soup) — `en`, 689 tokens, 1 env hits — keywords: `water`×1
13. [https://mygentlefoods.com/products/swallow-safe-nourish-well-dysphagia-e-book](https://mygentlefoods.com/products/swallow-safe-nourish-well-dysphagia-e-book) — `en`, 430 tokens, 0 env hits
14. [https://mygentlefoods.com/products/mango-lassi](https://mygentlefoods.com/products/mango-lassi) — `en`, 638 tokens, 0 env hits
15. [https://mygentlefoods.com/products/bandung-and-longan](https://mygentlefoods.com/products/bandung-and-longan) — `en`, 660 tokens, 1 env hits — keywords: `water`×1

## Env-word breakdown (matched, in original language)

- `water` × 28
- `natural` × 5
- `preservative` × 3
- `energy` × 1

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
