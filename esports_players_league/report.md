# Word Count Report: https://www.espl.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,375
- **env_word_count:** 2
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://espl.co/](https://espl.co/)

## Sources cited (pages crawled)

1. [https://espl.co/](https://espl.co/) — `en`, 180 tokens, 0 env hits
2. [https://espl.co/about-espl](https://espl.co/about-espl) — `en`, 328 tokens, 0 env hits
3. [https://espl.co/covid-19-what-you-need-to-know-about-esports](https://espl.co/covid-19-what-you-need-to-know-about-esports) — `en`, 699 tokens, 0 env hits
4. [https://espl.co/about-espl-2019](https://espl.co/about-espl-2019) — `en`, 562 tokens, 0 env hits
5. [https://espl.co/news](https://espl.co/news) — `en`, 140 tokens, 0 env hits
6. [https://espl.co/our-proposition](https://espl.co/our-proposition) — `en`, 104 tokens, 0 env hits
7. [https://espl.co/500-startups-invests-in-esports-players-league-espl-a-global-esports-tournament-and-platform](https://espl.co/500-startups-invests-in-esports-players-league-espl-a-global-esports-tournament-and-platform) — `en`, 853 tokens, 0 env hits
8. [https://espl.co/a-global-platform-to-build-up-amateur-players-has-launched](https://espl.co/a-global-platform-to-build-up-amateur-players-has-launched) — `en`, 192 tokens, 0 env hits
9. [https://espl.co/esports-players-league-espl-reach-latin-america-with-its-tournament-platform-with-an-announcement-of-new-strategic-partners-in-the-region](https://espl.co/esports-players-league-espl-reach-latin-america-with-its-tournament-platform-with-an-announcement-of-new-strategic-partners-in-the-region) — `en`, 420 tokens, 0 env hits
10. [https://espl.co/grassroot-esports-platform-espl-raises-fresh-funding-from-rightbridge-ventures-genting-ventures-warner-music-asia](https://espl.co/grassroot-esports-platform-espl-raises-fresh-funding-from-rightbridge-ventures-genting-ventures-warner-music-asia) — `en`, 577 tokens, 0 env hits
11. [https://espl.co/espl-partners-with-redtone-digital-services-to-bring-international-esports-to-pakistan](https://espl.co/espl-partners-with-redtone-digital-services-to-bring-international-esports-to-pakistan) — `en`, 568 tokens, 1 env hits — keywords: `environments`×1
12. [https://espl.co/espl-is-at-the-esports-bar-miami](https://espl.co/espl-is-at-the-esports-bar-miami) — `en`, 95 tokens, 0 env hits
13. [https://espl.co/espl-partners-with-egg-for-esports-league](https://espl.co/espl-partners-with-egg-for-esports-league) — `en`, 239 tokens, 0 env hits
14. [https://espl.co/the-ultimate-alliance-egg-network-partners-esports-pro-league-and-axis-esports](https://espl.co/the-ultimate-alliance-egg-network-partners-esports-pro-league-and-axis-esports) — `en`, 252 tokens, 1 env hits — keywords: `natural`×1
15. [https://espl.co/esports-observer-revenues-and-viewers-are-growing-as-is-investor-interest](https://espl.co/esports-observer-revenues-and-viewers-are-growing-as-is-investor-interest) — `en`, 166 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 1
- `natural` × 1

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
