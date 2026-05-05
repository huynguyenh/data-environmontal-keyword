# Word Count Report: https://sequoiacap.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,542
- **env_word_count:** 18
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://sequoiacap.com/](https://sequoiacap.com/)

## Sources cited (pages crawled)

1. [https://sequoiacap.com/](https://sequoiacap.com/) — `en`, 38 tokens, 0 env hits
2. [https://sequoiacap.com/article/partnering-with-clay-on-a-mission-to-grow](https://sequoiacap.com/article/partnering-with-clay-on-a-mission-to-grow) — `en`, 873 tokens, 0 env hits
3. [https://sequoiacap.com/our-history](https://sequoiacap.com/our-history) — `en`, 198 tokens, 0 env hits
4. [https://sequoiacap.com/our-ethos](https://sequoiacap.com/our-ethos) — `en`, 348 tokens, 0 env hits
5. [https://sequoiacap.com/podcasts](https://sequoiacap.com/podcasts) — `en`, 534 tokens, 0 env hits
6. [https://sequoiacap.com/podcast/goldman-sachs-ceo-david-solomon-what-startup-founders-get-wrong-about-the-ceo-job](https://sequoiacap.com/podcast/goldman-sachs-ceo-david-solomon-what-startup-founders-get-wrong-about-the-ceo-job) — `en`, 11,611 tokens, 9 env hits — keywords: `environment`×4, `energy`×2, `air`×1, `waste`×1, `wasted`×1
7. [https://sequoiacap.com/our-companies](https://sequoiacap.com/our-companies) — `en`, 1,476 tokens, 5 env hits — keywords: `carbon`×2, `recycling`×1, `sustainability`×1, `sustainable`×1
8. [https://sequoiacap.com/our-founders](https://sequoiacap.com/our-founders) — `en`, 276 tokens, 1 env hits — keywords: `watershed`×1
9. [https://sequoiacap.com/scge](https://sequoiacap.com/scge) — `?`, 0 tokens, 0 env hits
10. [https://sequoiacap.com/stories](https://sequoiacap.com/stories) — `en`, 532 tokens, 3 env hits — keywords: `climate`×2, `watershed`×1
11. [https://sequoiacap.com/arc](https://sequoiacap.com/arc) — `en`, 1,668 tokens, 0 env hits
12. [https://sequoiacap.com/our-team?_role=seed-early](https://sequoiacap.com/our-team?_role=seed-early) — `en`, 98 tokens, 0 env hits
13. [https://sequoiacap.com/article/partnering-with-dust-llm-powered-productivity](https://sequoiacap.com/article/partnering-with-dust-llm-powered-productivity) — `en`, 769 tokens, 0 env hits
14. [https://sequoiacap.com/article/partnering-with-mach-a-new-generation-of-defense-technology](https://sequoiacap.com/article/partnering-with-mach-a-new-generation-of-defense-technology) — `en`, 570 tokens, 0 env hits
15. [https://sequoiacap.com/article/partnering-with-evy-product-protection-you-can-trust](https://sequoiacap.com/article/partnering-with-evy-product-protection-you-can-trust) — `en`, 551 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4
- `energy` × 2
- `carbon` × 2
- `watershed` × 2
- `climate` × 2
- `air` × 1
- `waste` × 1
- `wasted` × 1
- `recycling` × 1
- `sustainability` × 1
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
