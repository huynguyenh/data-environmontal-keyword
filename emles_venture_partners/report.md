# Word Count Report: https://emlesventure.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,934
- **env_word_count:** 16
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://emlesventure.com/](https://emlesventure.com/)

## Sources cited (pages crawled)

1. [https://emlesventure.com/](https://emlesventure.com/) — `en`, 156 tokens, 1 env hits — keywords: `natural`×1
2. [https://emlesventure.com/about](https://emlesventure.com/about) — `en`, 350 tokens, 0 env hits
3. [https://emlesventure.com/featured](https://emlesventure.com/featured) — `en`, 477 tokens, 2 env hits — keywords: `natural`×1, `toxic`×1
4. [https://emlesventure.com/insight/expanding-the-market-for-cannabis-products](https://emlesventure.com/insight/expanding-the-market-for-cannabis-products) — `en`, 1,528 tokens, 3 env hits — keywords: `natural`×2, `environment`×1
5. [https://emlesventure.com/insight/teaching-the-world-one-text-at-a-time](https://emlesventure.com/insight/teaching-the-world-one-text-at-a-time) — `en`, 1,171 tokens, 0 env hits
6. [https://emlesventure.com/people](https://emlesventure.com/people) — `en`, 74 tokens, 0 env hits
7. [https://emlesventure.com/portfolio](https://emlesventure.com/portfolio) — `en`, 176 tokens, 0 env hits
8. [https://emlesventure.com/insight/unlocking-the-magic-of-proteins](https://emlesventure.com/insight/unlocking-the-magic-of-proteins) — `en`, 969 tokens, 6 env hits — keywords: `sustainable`×2, `sustainability`×1, `environmental`×1, `climate`×1, `natural`×1
9. [https://emlesventure.com/insight/disrupting-the-pharmaceutical-drug-discovery-process](https://emlesventure.com/insight/disrupting-the-pharmaceutical-drug-discovery-process) — `en`, 1,152 tokens, 0 env hits
10. [https://emlesventure.com/insight/transforming-surgery-with-mixed-reality-and-robotics](https://emlesventure.com/insight/transforming-surgery-with-mixed-reality-and-robotics) — `en`, 1,090 tokens, 1 env hits — keywords: `environments`×1
11. [https://emlesventure.com/insight/capway-bringing-banking-services](https://emlesventure.com/insight/capway-bringing-banking-services) — `en`, 1,440 tokens, 0 env hits
12. [https://emlesventure.com/featured//page/2](https://emlesventure.com/featured//page/2) — `en`, 474 tokens, 0 env hits
13. [https://emlesventure.com/featured//page/3](https://emlesventure.com/featured//page/3) — `en`, 330 tokens, 0 env hits
14. [https://emlesventure.com/insight/commons-expanding-the-market-for-cannabis-products](https://emlesventure.com/insight/commons-expanding-the-market-for-cannabis-products) — `en`, 1,528 tokens, 3 env hits — keywords: `natural`×2, `environment`×1
15. [https://emlesventure.com/2021/06/07/success-requires-getting-up-every-day-and-doing-the-right-thing-consistently](https://emlesventure.com/2021/06/07/success-requires-getting-up-every-day-and-doing-the-right-thing-consistently) — `en`, 19 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 7
- `environment` × 2
- `sustainable` × 2
- `toxic` × 1
- `sustainability` × 1
- `environmental` × 1
- `climate` × 1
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
