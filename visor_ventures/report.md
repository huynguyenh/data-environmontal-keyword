# Word Count Report: https://www.visorventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,198
- **env_word_count:** 3
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://visorventures.com/](https://visorventures.com/)

## Sources cited (pages crawled)

1. [https://visorventures.com/](https://visorventures.com/) — `en`, 962 tokens, 2 env hits — keywords: `sustainable`×2
2. [https://visorventures.com/portfolio](https://visorventures.com/portfolio) — `en`, 128 tokens, 0 env hits
3. [https://visorventures.com/how-we-work](https://visorventures.com/how-we-work) — `en`, 339 tokens, 0 env hits
4. [https://visorventures.com/hello-world](https://visorventures.com/hello-world) — `en`, 74 tokens, 0 env hits
5. [https://visorventures.com/project/baffin-bay-networks](https://visorventures.com/project/baffin-bay-networks) — `en`, 59 tokens, 0 env hits
6. [https://visorventures.com/project/2021-ai](https://visorventures.com/project/2021-ai) — `en`, 68 tokens, 0 env hits
7. [https://visorventures.com/project/aplazo](https://visorventures.com/project/aplazo) — `en`, 71 tokens, 0 env hits
8. [https://visorventures.com/project/peddler](https://visorventures.com/project/peddler) — `en`, 89 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://visorventures.com/project/pyypl](https://visorventures.com/project/pyypl) — `en`, 60 tokens, 0 env hits
10. [https://visorventures.com/project/muwe](https://visorventures.com/project/muwe) — `en`, 60 tokens, 0 env hits
11. [https://visorventures.com/project/zuzu](https://visorventures.com/project/zuzu) — `en`, 66 tokens, 0 env hits
12. [https://visorventures.com/project/zilch](https://visorventures.com/project/zilch) — `en`, 77 tokens, 0 env hits
13. [https://visorventures.com/project/3s-money](https://visorventures.com/project/3s-money) — `en`, 82 tokens, 0 env hits
14. [https://visorventures.com/project/demand-ai](https://visorventures.com/project/demand-ai) — `en`, 63 tokens, 0 env hits
15. [https://visorventures.com/?post_type=client&p=263](https://visorventures.com/?post_type=client&p=263) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3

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
