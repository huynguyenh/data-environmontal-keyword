# Word Count Report: https://orbitventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,527
- **env_word_count:** 42
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://orbitventures.com/](https://orbitventures.com/)

## Sources cited (pages crawled)

1. [https://orbitventures.com/](https://orbitventures.com/) — `en`, 1,905 tokens, 5 env hits — keywords: `waste`×5
2. [https://orbitventures.com/female-founders-tackling-high-impact-challenges-in-emerging-and-frontier-markets](https://orbitventures.com/female-founders-tackling-high-impact-challenges-in-emerging-and-frontier-markets) — `en`, 1,619 tokens, 0 env hits
3. [https://orbitventures.com/asia-perspectives-by-economist-impact-how-to-invest-in-artificial-intelligence-in-asia-pacific](https://orbitventures.com/asia-perspectives-by-economist-impact-how-to-invest-in-artificial-intelligence-in-asia-pacific) — `en`, 1,412 tokens, 0 env hits
4. [https://orbitventures.com/the-market-people-equation-how-20-years-of-global-expansion-taught-one-operator-the-hard-truths-about-scaling](https://orbitventures.com/the-market-people-equation-how-20-years-of-global-expansion-taught-one-operator-the-hard-truths-about-scaling) — `en`, 2,354 tokens, 2 env hits — keywords: `climate`×2
5. [https://orbitventures.com/company/china-admissions](https://orbitventures.com/company/china-admissions) — `en`, 1,243 tokens, 0 env hits
6. [https://orbitventures.com/company/muta](https://orbitventures.com/company/muta) — `en`, 1,238 tokens, 7 env hits — keywords: `waste`×2, `recycling`×2, `recycled`×1, `recyclables`×1, `sustainability`×1
7. [https://orbitventures.com/startups-portfolio?_trends=sustainability](https://orbitventures.com/startups-portfolio?_trends=sustainability) — `en`, 1,436 tokens, 22 env hits — keywords: `sustainability`×14, `waste`×4, `carbon`×2, `environment`×1, `climate`×1
8. [https://orbitventures.com/tx_trend/sustainability](https://orbitventures.com/tx_trend/sustainability) — `en`, 1,141 tokens, 6 env hits — keywords: `sustainability`×1, `carbon`×1, `energy`×1, `water`×1, `waste`×1, `emissions`×1
9. [https://orbitventures.com/company/videoverse](https://orbitventures.com/company/videoverse) — `en`, 1,368 tokens, 0 env hits
10. [https://orbitventures.com/?post_type=company&p=20184](https://orbitventures.com/?post_type=company&p=20184) — `?`, 0 tokens, 0 env hits
11. [https://orbitventures.com/company/tappytoon](https://orbitventures.com/company/tappytoon) — `en`, 1,392 tokens, 0 env hits
12. [https://orbitventures.com/company/elsa](https://orbitventures.com/company/elsa) — `en`, 1,387 tokens, 0 env hits
13. [https://orbitventures.com/company/dastgyr-technologies](https://orbitventures.com/company/dastgyr-technologies) — `en`, 1,361 tokens, 0 env hits
14. [https://orbitventures.com/company/priceoye](https://orbitventures.com/company/priceoye) — `en`, 1,372 tokens, 0 env hits
15. [https://orbitventures.com/company/voila](https://orbitventures.com/company/voila) — `en`, 1,299 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 16
- `waste` × 12
- `climate` × 3
- `carbon` × 3
- `recycling` × 2
- `recycled` × 1
- `recyclables` × 1
- `environment` × 1
- `energy` × 1
- `water` × 1
- `emissions` × 1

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
