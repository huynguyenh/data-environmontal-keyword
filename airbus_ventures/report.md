# Word Count Report: https://www.airbusventures.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,662
- **env_word_count:** 19
- **env_orientation_raw:** 0.71%

## Multi-language alternates declared by site

- `en` → [https://airbusventures.vc/](https://airbusventures.vc/)

## Sources cited (pages crawled)

1. [https://airbusventures.vc/](https://airbusventures.vc/) — `en`, 74 tokens, 0 env hits
2. [https://airbusventures.vc/about](https://airbusventures.vc/about) — `en`, 144 tokens, 1 env hits — keywords: `energy`×1
3. [https://airbusventures.vc/news](https://airbusventures.vc/news) — `en`, 79 tokens, 2 env hits — keywords: `energy`×1, `natural`×1
4. [https://airbusventures.vc/portfolio](https://airbusventures.vc/portfolio) — `en`, 75 tokens, 0 env hits
5. [https://airbusventures.vc/team](https://airbusventures.vc/team) — `en`, 72 tokens, 0 env hits
6. [https://airbusventures.vc/insights/navigating-invisible-lines](https://airbusventures.vc/insights/navigating-invisible-lines) — `en`, 1,124 tokens, 14 env hits — keywords: `energy`×10, `conserve`×1, `fertilizer`×1, `natural`×1, `environments`×1
7. [https://airbusventures.vc/team/abigail-hitchcock](https://airbusventures.vc/team/abigail-hitchcock) — `en`, 114 tokens, 0 env hits
8. [https://airbusventures.vc/team/anri-takeno](https://airbusventures.vc/team/anri-takeno) — `en`, 53 tokens, 0 env hits
9. [https://airbusventures.vc/team/claas-kohl](https://airbusventures.vc/team/claas-kohl) — `en`, 79 tokens, 0 env hits
10. [https://airbusventures.vc/team/dorian-merritt](https://airbusventures.vc/team/dorian-merritt) — `en`, 159 tokens, 0 env hits
11. [https://airbusventures.vc/team/hyunwoong-kim](https://airbusventures.vc/team/hyunwoong-kim) — `en`, 101 tokens, 1 env hits — keywords: `environments`×1
12. [https://airbusventures.vc/team/kristina-deighan](https://airbusventures.vc/team/kristina-deighan) — `en`, 111 tokens, 0 env hits
13. [https://airbusventures.vc/team/mike-walsh](https://airbusventures.vc/team/mike-walsh) — `en`, 109 tokens, 0 env hits
14. [https://airbusventures.vc/team/mathieu-costes](https://airbusventures.vc/team/mathieu-costes) — `en`, 328 tokens, 1 env hits — keywords: `energy`×1
15. [https://airbusventures.vc/team/tatiana-brown](https://airbusventures.vc/team/tatiana-brown) — `en`, 40 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 13
- `natural` × 2
- `environments` × 2
- `conserve` × 1
- `fertilizer` × 1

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
