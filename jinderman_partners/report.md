# Word Count Report: https://www.jinderman.se

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** sv
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,438
- **env_word_count:** 21
- **env_orientation_raw:** 0.39%

## Multi-language alternates declared by site

- `en` → [https://jinderman.se/](https://jinderman.se/)

## Sources cited (pages crawled)

1. [https://jinderman.se/](https://jinderman.se/) — `sv`, 256 tokens, 1 env hits — keywords: `emissionsmodell`×1
2. [https://jinderman.se/about-us](https://jinderman.se/about-us) — `sv`, 285 tokens, 1 env hits — keywords: `emissionsmodell`×1
3. [https://jinderman.se/ordbok/riktad-emission](https://jinderman.se/ordbok/riktad-emission) — `sv`, 4 tokens, 1 env hits — keywords: `emission`×1
4. [https://jinderman.se/ordbok/emissionsinstitut](https://jinderman.se/ordbok/emissionsinstitut) — `mixed`, 3 tokens, 1 env hits — keywords: `emissionsinstitut`×1
5. [https://jinderman.se/ordbok/eu-kommissionen](https://jinderman.se/ordbok/eu-kommissionen) — `da`, 3 tokens, 0 env hits
6. [https://jinderman.se/portfoljbolag](https://jinderman.se/portfoljbolag) — `sv`, 1,215 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://jinderman.se/ordbok](https://jinderman.se/ordbok) — `sv`, 253 tokens, 1 env hits — keywords: `emissionsmodell`×1
8. [https://jinderman.se/in-english](https://jinderman.se/in-english) — `sv`, 1,174 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://jinderman.se/pr](https://jinderman.se/pr) — `sv`, 1,917 tokens, 13 env hits — keywords: `emission`×6, `emissioner`×3, `emissionen`×3, `emittera`×1
10. [https://jinderman.se/kontakt](https://jinderman.se/kontakt) — `sv`, 298 tokens, 1 env hits — keywords: `emissionsmodell`×1
11. [https://jinderman.se/ordbok/vad-ar-en-revisionsberattelse](https://jinderman.se/ordbok/vad-ar-en-revisionsberattelse) — `sv`, 8 tokens, 0 env hits
12. [https://jinderman.se/ordbok/kassaflodesanalys](https://jinderman.se/ordbok/kassaflodesanalys) — `sv`, 4 tokens, 0 env hits
13. [https://jinderman.se/ordbok/affarsanglar](https://jinderman.se/ordbok/affarsanglar) — `sv`, 7 tokens, 0 env hits
14. [https://jinderman.se/ordbok/aktiehandel](https://jinderman.se/ordbok/aktiehandel) — `sv`, 7 tokens, 0 env hits
15. [https://jinderman.se/ordbok/associationsratt](https://jinderman.se/ordbok/associationsratt) — `sv`, 4 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `emission` × 7
- `emissionsmodell` × 4
- `emissioner` × 3
- `emissionen` × 3
- `sustainable` × 2
- `emissionsinstitut` × 1
- `emittera` × 1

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
