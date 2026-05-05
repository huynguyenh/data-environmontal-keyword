# Word Count Report: https://www.levelonefund.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,633
- **env_word_count:** 9
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://levelonefund.com/](https://levelonefund.com/)

## Sources cited (pages crawled)

1. [https://levelonefund.com/](https://levelonefund.com/) — `en`, 512 tokens, 1 env hits — keywords: `climate`×1
2. [https://levelonefund.com/our-philosophy](https://levelonefund.com/our-philosophy) — `en`, 344 tokens, 1 env hits — keywords: `recycling`×1
3. [https://levelonefund.com/portfolio?sectors=fintech](https://levelonefund.com/portfolio?sectors=fintech) — `en`, 94 tokens, 0 env hits
4. [https://levelonefund.com/perspectives](https://levelonefund.com/perspectives) — `en`, 415 tokens, 1 env hits — keywords: `climate`×1
5. [https://levelonefund.com/portfolio?sectors=consumer](https://levelonefund.com/portfolio?sectors=consumer) — `en`, 270 tokens, 0 env hits
6. [https://levelonefund.com/portfolio?sectors=foodtech](https://levelonefund.com/portfolio?sectors=foodtech) — `en`, 78 tokens, 0 env hits
7. [https://levelonefund.com/get-in-touch](https://levelonefund.com/get-in-touch) — `en`, 22 tokens, 0 env hits
8. [https://levelonefund.com/portfolio](https://levelonefund.com/portfolio) — `en`, 325 tokens, 0 env hits
9. [https://levelonefund.com/our-team](https://levelonefund.com/our-team) — `en`, 72 tokens, 0 env hits
10. [https://levelonefund.com/navigating-the-highs-and-lows-of-growth](https://levelonefund.com/navigating-the-highs-and-lows-of-growth) — `en`, 643 tokens, 0 env hits
11. [https://levelonefund.com/to-give-or-not-to-give-how-much-equity-should-i-offer](https://levelonefund.com/to-give-or-not-to-give-how-much-equity-should-i-offer) — `en`, 1,121 tokens, 0 env hits
12. [https://levelonefund.com/shaking-up-food-tech-with-endless-west](https://levelonefund.com/shaking-up-food-tech-with-endless-west) — `en`, 1,225 tokens, 6 env hits — keywords: `natural`×1, `environment`×1, `water`×1, `carbon`×1, `emissions`×1, `waste`×1
13. [https://levelonefund.com/investing-in-greenbits](https://levelonefund.com/investing-in-greenbits) — `en`, 371 tokens, 0 env hits
14. [https://levelonefund.com/science-corp-raises-230m-as-it-races-to-bring-its-brain-implant-to-market](https://levelonefund.com/science-corp-raises-230m-as-it-races-to-bring-its-brain-implant-to-market) — `en`, 38 tokens, 0 env hits
15. [https://levelonefund.com/portfolio/endless-west](https://levelonefund.com/portfolio/endless-west) — `en`, 103 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 2
- `recycling` × 1
- `natural` × 1
- `environment` × 1
- `water` × 1
- `carbon` × 1
- `emissions` × 1
- `waste` × 1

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
