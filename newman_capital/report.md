# Word Count Report: https://www.newmancapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 119
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://newmancapital.com/](https://newmancapital.com/)

## Sources cited (pages crawled)

1. [https://newmancapital.com/](https://newmancapital.com/) — `en`, 10 tokens, 0 env hits
2. [https://newmancapital.com/about-newman](https://newmancapital.com/about-newman) — `en`, 6 tokens, 0 env hits
3. [https://newmancapital.com/newman-research-a-brief-primer-on-ethereums-scaling-solutions](https://newmancapital.com/newman-research-a-brief-primer-on-ethereums-scaling-solutions) — `en`, 12 tokens, 0 env hits
4. [https://newmancapital.com/newman-research-eigenlayer-hyperscaling-ethereum](https://newmancapital.com/newman-research-eigenlayer-hyperscaling-ethereum) — `en`, 7 tokens, 0 env hits
5. [https://newmancapital.com/logo](https://newmancapital.com/logo) — `tl`, 3 tokens, 0 env hits
6. [https://newmancapital.com/portfolios](https://newmancapital.com/portfolios) — `mixed`, 3 tokens, 0 env hits
7. [https://newmancapital.com/news](https://newmancapital.com/news) — `en`, 3 tokens, 0 env hits
8. [https://newmancapital.com/telegram-tap-to-earn-research](https://newmancapital.com/telegram-tap-to-earn-research) — `en`, 15 tokens, 0 env hits
9. [https://newmancapital.com/newsletter](https://newmancapital.com/newsletter) — `en`, 7 tokens, 0 env hits
10. [https://newmancapital.com/podcasts](https://newmancapital.com/podcasts) — `en`, 3 tokens, 0 env hits
11. [https://newmancapital.com/newman-research-investing-in-orb-labs-scaling-web3-efficiently](https://newmancapital.com/newman-research-investing-in-orb-labs-scaling-web3-efficiently) — `en`, 11 tokens, 0 env hits
12. [https://newmancapital.com/blog](https://newmancapital.com/blog) — `en`, 8 tokens, 0 env hits
13. [https://newmancapital.com/newman-capital-exploring-bitcoins-evolution-and-defi-horizons](https://newmancapital.com/newman-capital-exploring-bitcoins-evolution-and-defi-horizons) — `en`, 11 tokens, 0 env hits
14. [https://newmancapital.com/get-funding](https://newmancapital.com/get-funding) — `mixed`, 4 tokens, 0 env hits
15. [https://newmancapital.com/supercharging-consumer-adoption-newman-group-and-complex-chinese-unite-to-bridge-web2-and-web3](https://newmancapital.com/supercharging-consumer-adoption-newman-group-and-complex-chinese-unite-to-bridge-web2-and-web3) — `en`, 16 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
