# Word Count Report: https://www.aimazing.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,458
- **env_word_count:** 5
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://aimazing.co/](https://aimazing.co/)

## Sources cited (pages crawled)

1. [https://aimazing.co/](https://aimazing.co/) — `en`, 182 tokens, 0 env hits
2. [https://aimazing.co/about](https://aimazing.co/about) — `en`, 135 tokens, 0 env hits
3. [https://aimazing.co/post/power-plant-mall-sees-over-40-increase-in-participants-in-digital-raffle-campaign-with-aimazing](https://aimazing.co/post/power-plant-mall-sees-over-40-increase-in-participants-in-digital-raffle-campaign-with-aimazing) — `en`, 647 tokens, 0 env hits
4. [https://aimazing.co/blog](https://aimazing.co/blog) — `en`, 214 tokens, 0 env hits
5. [https://aimazing.co/resources](https://aimazing.co/resources) — `en`, 224 tokens, 0 env hits
6. [https://aimazing.co/malls](https://aimazing.co/malls) — `en`, 241 tokens, 0 env hits
7. [https://aimazing.co/post/shkp-the-point-launches-instant-earn](https://aimazing.co/post/shkp-the-point-launches-instant-earn) — `en`, 367 tokens, 0 env hits
8. [https://aimazing.co/podcast](https://aimazing.co/podcast) — `en`, 44 tokens, 0 env hits
9. [https://aimazing.co/post/moneyfm-interview-why-it-matters-singapore-retail-tech-company-launches-retail-data-analytics-to](https://aimazing.co/post/moneyfm-interview-why-it-matters-singapore-retail-tech-company-launches-retail-data-analytics-to) — `en`, 76 tokens, 0 env hits
10. [https://aimazing.co/post/breathing-life-through-omnichannel-philippines-retail-market-with-chris-fong-episode-15](https://aimazing.co/post/breathing-life-through-omnichannel-philippines-retail-market-with-chris-fong-episode-15) — `en`, 5,721 tokens, 0 env hits
11. [https://aimazing.co/post/can-tenants-and-landlords-ever-win-together-with-lim-ming-yan-episode-1](https://aimazing.co/post/can-tenants-and-landlords-ever-win-together-with-lim-ming-yan-episode-1) — `en`, 4,050 tokens, 3 env hits — keywords: `environment`×2, `natural`×1
12. [https://aimazing.co/post/rockwell-s-power-plant-mall-and-aimazing-launches-the-philippines-first-digital-christmas-giveaway](https://aimazing.co/post/rockwell-s-power-plant-mall-and-aimazing-launches-the-philippines-first-digital-christmas-giveaway) — `en`, 485 tokens, 0 env hits
13. [https://aimazing.co/post/building-the-digital-bridge-in-brick-and-mortar-with-keith-chen-episode-16](https://aimazing.co/post/building-the-digital-bridge-in-brick-and-mortar-with-keith-chen-episode-16) — `en`, 4,306 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://aimazing.co/post/malaysia-s-lockdown-retail-apocalypse-or-opportunity-with-darren-chin-episode-5](https://aimazing.co/post/malaysia-s-lockdown-retail-apocalypse-or-opportunity-with-darren-chin-episode-5) — `en`, 2,805 tokens, 1 env hits — keywords: `environment`×1
15. [https://aimazing.co/post/enabling-data-driven-digital-precincts-of-the-future-with-siti-fairuz-episode-9](https://aimazing.co/post/enabling-data-driven-digital-precincts-of-the-future-with-siti-fairuz-episode-9) — `en`, 4,961 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `natural` × 1
- `sustainable` × 1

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
