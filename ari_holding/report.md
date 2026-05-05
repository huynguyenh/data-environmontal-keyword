# Word Count Report: https://ari.ae

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,112
- **env_word_count:** 45
- **env_orientation_raw:** 0.88%

## Multi-language alternates declared by site

- `en` → [https://ari.ae/](https://ari.ae/)

## Sources cited (pages crawled)

1. [https://ari.ae/](https://ari.ae/) — `en`, 119 tokens, 0 env hits
2. [https://ari.ae/who-we-are](https://ari.ae/who-we-are) — `en`, 317 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://ari.ae/sector](https://ari.ae/sector) — `en`, 305 tokens, 7 env hits — keywords: `energy`×4, `sustainability`×1, `climate`×1, `sustainable`×1
4. [https://ari.ae/our_sectors/information-technology](https://ari.ae/our_sectors/information-technology) — `en`, 438 tokens, 7 env hits — keywords: `energy`×4, `sustainability`×1, `climate`×1, `sustainable`×1
5. [https://ari.ae/our_sectors/communication-services](https://ari.ae/our_sectors/communication-services) — `en`, 336 tokens, 14 env hits — keywords: `energy`×10, `sustainable`×2, `environmental`×1, `sustainability`×1
6. [https://ari.ae/2022/02/18/hello-world](https://ari.ae/2022/02/18/hello-world) — `en`, 449 tokens, 0 env hits
7. [https://ari.ae/2022/02/20/blackstone-acquires-majority-stake-in-ask-investment-managers-2](https://ari.ae/2022/02/20/blackstone-acquires-majority-stake-in-ask-investment-managers-2) — `en`, 423 tokens, 0 env hits
8. [https://ari.ae/2022/02/21/fidelity-international-enables-direct-investment-in-bitcoin](https://ari.ae/2022/02/21/fidelity-international-enables-direct-investment-in-bitcoin) — `en`, 411 tokens, 0 env hits
9. [https://ari.ae/2022/02/22/blackstone-acquires-majority-stake-in-ask-investment-managers-3](https://ari.ae/2022/02/22/blackstone-acquires-majority-stake-in-ask-investment-managers-3) — `en`, 446 tokens, 0 env hits
10. [https://ari.ae/2022/02/17/egyptian-investment-app-thndr-nabs-20m-from-tiger-global-prosus-ventures-and-others](https://ari.ae/2022/02/17/egyptian-investment-app-thndr-nabs-20m-from-tiger-global-prosus-ventures-and-others) — `en`, 455 tokens, 0 env hits
11. [https://ari.ae/2022/02/19/blackstone-acquires-majority-stake-in-ask-investment-managers](https://ari.ae/2022/02/19/blackstone-acquires-majority-stake-in-ask-investment-managers) — `en`, 446 tokens, 0 env hits
12. [https://ari.ae/newsletter](https://ari.ae/newsletter) — `da`, 3 tokens, 0 env hits
13. [https://ari.ae/news](https://ari.ae/news) — `mixed`, 190 tokens, 1 env hits — keywords: `energy`×1
14. [https://ari.ae/our_sectors/health-care](https://ari.ae/our_sectors/health-care) — `en`, 421 tokens, 7 env hits — keywords: `energy`×4, `sustainability`×1, `climate`×1, `sustainable`×1
15. [https://ari.ae/our_sectors/media](https://ari.ae/our_sectors/media) — `en`, 353 tokens, 7 env hits — keywords: `energy`×4, `sustainability`×1, `climate`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `energy` × 27
- `sustainable` × 8
- `sustainability` × 5
- `climate` × 4
- `environmental` × 1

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
