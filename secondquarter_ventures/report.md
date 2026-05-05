# Word Count Report: https://www.secondquarter.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,027
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://secondquarter.vc/](https://secondquarter.vc/)

## Sources cited (pages crawled)

1. [https://secondquarter.vc/](https://secondquarter.vc/) — `en`, 4,463 tokens, 0 env hits
2. [https://secondquarter.vc/approach](https://secondquarter.vc/approach) — `en`, 676 tokens, 0 env hits
3. [https://secondquarter.vc/media](https://secondquarter.vc/media) — `en`, 2,183 tokens, 0 env hits
4. [https://secondquarter.vc/portfolio](https://secondquarter.vc/portfolio) — `en`, 366 tokens, 0 env hits
5. [https://secondquarter.vc/people](https://secondquarter.vc/people) — `en`, 497 tokens, 0 env hits
6. [https://secondquarter.vc/media/australia-s-secondquarter-raising-third-fund-targeting-2-6-billion-opportunity](https://secondquarter.vc/media/australia-s-secondquarter-raising-third-fund-targeting-2-6-billion-opportunity) — `en`, 283 tokens, 0 env hits
7. [https://secondquarter.vc/media/secondquarter-raising-third-fund-targeting-4b-demand-from-venture-backed-companies](https://secondquarter.vc/media/secondquarter-raising-third-fund-targeting-4b-demand-from-venture-backed-companies) — `en`, 279 tokens, 0 env hits
8. [https://secondquarter.vc/media/secondaries-investor-secondquarter-ventures-launches-new-fund-to-tap-4-billion-liquidity-demand](https://secondquarter.vc/media/secondaries-investor-secondquarter-ventures-launches-new-fund-to-tap-4-billion-liquidity-demand) — `en`, 291 tokens, 0 env hits
9. [https://secondquarter.vc/media/secondquarter-wants-super-funds](https://secondquarter.vc/media/secondquarter-wants-super-funds) — `en`, 291 tokens, 0 env hits
10. [https://secondquarter.vc/media/private-equity-secondaries](https://secondquarter.vc/media/private-equity-secondaries) — `en`, 287 tokens, 0 env hits
11. [https://secondquarter.vc/media/rokt-soars-to-5-6b](https://secondquarter.vc/media/rokt-soars-to-5-6b) — `en`, 287 tokens, 0 env hits
12. [https://secondquarter.vc/media/digital-debt-collector](https://secondquarter.vc/media/digital-debt-collector) — `en`, 275 tokens, 0 env hits
13. [https://secondquarter.vc/media/mega-vc-deals](https://secondquarter.vc/media/mega-vc-deals) — `en`, 275 tokens, 0 env hits
14. [https://secondquarter.vc/media/a-pivot-from-retail-to-aged-care-helped-this-start-up-raise-10m](https://secondquarter.vc/media/a-pivot-from-retail-to-aged-care-helped-this-start-up-raise-10m) — `en`, 287 tokens, 0 env hits
15. [https://secondquarter.vc/media/forrest-s-minderoo-joins-bevy](https://secondquarter.vc/media/forrest-s-minderoo-joins-bevy) — `en`, 287 tokens, 0 env hits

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
