# Word Count Report: https://www.isdongseo.co.kr

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** ko
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 530
- **env_word_count:** 1
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `ko` → [https://isdongseo.co.kr/](https://isdongseo.co.kr/)

## Sources cited (pages crawled)

1. [https://isdongseo.co.kr/](https://isdongseo.co.kr/) — `ko`, 51 tokens, 1 env hits — keywords: `environment`×1
2. [https://isdongseo.co.kr/companyhistory/view/3](https://isdongseo.co.kr/companyhistory/view/3) — `ko`, 91 tokens, 0 env hits
3. [https://isdongseo.co.kr/html/94?pgcode=ene-sol](https://isdongseo.co.kr/html/94?pgcode=ene-sol) — `ko`, 55 tokens, 0 env hits
4. [https://isdongseo.co.kr/html/76](https://isdongseo.co.kr/html/76) — `ko`, 16 tokens, 0 env hits
5. [https://isdongseo.co.kr/html/94?pgcode=insun](https://isdongseo.co.kr/html/94?pgcode=insun) — `ko`, 55 tokens, 0 env hits
6. [https://isdongseo.co.kr/html/94?pgcode=tmc](https://isdongseo.co.kr/html/94?pgcode=tmc) — `ko`, 55 tokens, 0 env hits
7. [https://isdongseo.co.kr/board/view/53?boardno=760](https://isdongseo.co.kr/board/view/53?boardno=760) — `ko`, 16 tokens, 0 env hits
8. [https://isdongseo.co.kr/board/view/53?boardno=753](https://isdongseo.co.kr/board/view/53?boardno=753) — `ko`, 16 tokens, 0 env hits
9. [https://isdongseo.co.kr/html/73](https://isdongseo.co.kr/html/73) — `ko`, 7 tokens, 0 env hits
10. [https://isdongseo.co.kr/html/94?pgcode=yhie](https://isdongseo.co.kr/html/94?pgcode=yhie) — `ko`, 55 tokens, 0 env hits
11. [https://isdongseo.co.kr/util/basicdownload?item=pdf_kr](https://isdongseo.co.kr/util/basicdownload?item=pdf_kr) — `?`, 0 tokens, 0 env hits
12. [https://isdongseo.co.kr/html/95?pgcode=stonegatecc](https://isdongseo.co.kr/html/95?pgcode=stonegatecc) — `ko`, 18 tokens, 0 env hits
13. [https://isdongseo.co.kr/html/72](https://isdongseo.co.kr/html/72) — `ko`, 72 tokens, 0 env hits
14. [https://isdongseo.co.kr/html/86](https://isdongseo.co.kr/html/86) — `ko`, 12 tokens, 0 env hits
15. [https://isdongseo.co.kr/board/view/53?boardno=762](https://isdongseo.co.kr/board/view/53?boardno=762) — `ko`, 11 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1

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
