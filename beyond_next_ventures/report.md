# Word Count Report: https://www.beyondnextventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,902
- **env_word_count:** 21
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://beyondnextventures.com/](https://beyondnextventures.com/)
- `ja` → [https://beyondnextventures.com/jp/](https://beyondnextventures.com/jp/)

## Sources cited (pages crawled)

1. [https://beyondnextventures.com/](https://beyondnextventures.com/) — `en`, 405 tokens, 1 env hits — keywords: `climate`×1
2. [https://beyondnextventures.com/esg-policy](https://beyondnextventures.com/esg-policy) — `en`, 460 tokens, 13 env hits — keywords: `sustainable`×6, `environmental`×4, `climate`×1, `conservation`×1, `environment`×1
3. [https://beyondnextventures.com/about](https://beyondnextventures.com/about) — `en`, 497 tokens, 0 env hits
4. [https://beyondnextventures.com/recruit](https://beyondnextventures.com/recruit) — `en`, 202 tokens, 0 env hits
5. [https://beyondnextventures.com/jp](https://beyondnextventures.com/jp) — `ja`, 139 tokens, 0 env hits
6. [https://beyondnextventures.com/jp/about](https://beyondnextventures.com/jp/about) — `ja`, 97 tokens, 0 env hits
7. [https://beyondnextventures.com/jp/esg-policy](https://beyondnextventures.com/jp/esg-policy) — `ja`, 32 tokens, 0 env hits
8. [https://beyondnextventures.com/compliance](https://beyondnextventures.com/compliance) — `ja`, 10 tokens, 0 env hits
9. [https://beyondnextventures.com/portfolio](https://beyondnextventures.com/portfolio) — `en`, 785 tokens, 4 env hits — keywords: `environmental`×1, `environment`×1, `carbon`×1, `energy`×1
10. [https://beyondnextventures.com/incubation](https://beyondnextventures.com/incubation) — `en`, 252 tokens, 0 env hits
11. [https://beyondnextventures.com/team](https://beyondnextventures.com/team) — `en`, 1,857 tokens, 2 env hits — keywords: `sustainability`×1, `natural`×1
12. [https://beyondnextventures.com/investment](https://beyondnextventures.com/investment) — `en`, 353 tokens, 1 env hits — keywords: `climate`×1
13. [https://beyondnextventures.com/insight](https://beyondnextventures.com/insight) — `en`, 308 tokens, 0 env hits
14. [https://beyondnextventures.com/startupcareers](https://beyondnextventures.com/startupcareers) — `en`, 294 tokens, 0 env hits
15. [https://beyondnextventures.com/news](https://beyondnextventures.com/news) — `en`, 211 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `environmental` × 5
- `climate` × 3
- `environment` × 2
- `conservation` × 1
- `carbon` × 1
- `energy` × 1
- `sustainability` × 1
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
