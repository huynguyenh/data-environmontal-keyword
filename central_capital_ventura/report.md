# Word Count Report: https://www.centralcapital.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** mixed
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,291
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://centralcapital.vc/](https://centralcapital.vc/)

## Sources cited (pages crawled)

1. [https://centralcapital.vc/](https://centralcapital.vc/) — `id`, 247 tokens, 0 env hits
2. [https://centralcapital.vc/copy-of-lkb](https://centralcapital.vc/copy-of-lkb) — `mixed`, 18 tokens, 0 env hits
3. [https://centralcapital.vc/lkb](https://centralcapital.vc/lkb) — `id`, 43 tokens, 0 env hits
4. [https://centralcapital.vc/news/external](https://centralcapital.vc/news/external) — `en`, 19 tokens, 0 env hits
5. [https://centralcapital.vc/news](https://centralcapital.vc/news) — `en`, 168 tokens, 0 env hits
6. [https://centralcapital.vc/news/lorem-ipsum](https://centralcapital.vc/news/lorem-ipsum) — `en`, 22 tokens, 0 env hits
7. [https://centralcapital.vc/news/ccv-news-hello-world](https://centralcapital.vc/news/ccv-news-hello-world) — `ca`, 267 tokens, 0 env hits
8. [https://centralcapital.vc/news/title-lorem-ipsum-central-capital-ventura-lorem-ipsum](https://centralcapital.vc/news/title-lorem-ipsum-central-capital-ventura-lorem-ipsum) — `en`, 34 tokens, 0 env hits
9. [https://centralcapital.vc/news/title-lorem-ipsum](https://centralcapital.vc/news/title-lorem-ipsum) — `ca`, 264 tokens, 0 env hits
10. [https://centralcapital.vc/news/abc-raised-seed-round-%2445mn-led-by-ccv-a-very-long-title-lorem-ipsum-dolor](https://centralcapital.vc/news/abc-raised-seed-round-%2445mn-led-by-ccv-a-very-long-title-lorem-ipsum-dolor) — `en`, 162 tokens, 0 env hits
11. [https://centralcapital.vc/portfolio/railsr](https://centralcapital.vc/portfolio/railsr) — `en`, 9 tokens, 0 env hits
12. [https://centralcapital.vc/portfolio/miyahealth](https://centralcapital.vc/portfolio/miyahealth) — `en`, 9 tokens, 0 env hits
13. [https://centralcapital.vc/portfolio/jutsoo](https://centralcapital.vc/portfolio/jutsoo) — `en`, 9 tokens, 0 env hits
14. [https://centralcapital.vc/portfolio/prime-trust](https://centralcapital.vc/portfolio/prime-trust) — `en`, 11 tokens, 0 env hits
15. [https://centralcapital.vc/portfolio/paxel](https://centralcapital.vc/portfolio/paxel) — `en`, 9 tokens, 0 env hits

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
