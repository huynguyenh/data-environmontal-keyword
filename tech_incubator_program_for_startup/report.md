# Word Count Report: https://www.jointips.or.kr/global

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 5,277
- **env_word_count:** 11
- **env_orientation_raw:** 0.21%

## Sources cited (pages crawled)

1. [https://jointips.or.kr/global](https://jointips.or.kr/global) — `en`, 266 tokens, 1 env hits — keywords: `environment`×1
2. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company](https://jointips.or.kr/bbs/board.php?bo_table=eng_company) — `en`, 355 tokens, 0 env hits
3. [https://jointips.or.kr/bbs/eng_contact.php](https://jointips.or.kr/bbs/eng_contact.php) — `en`, 165 tokens, 0 env hits
4. [https://jointips.or.kr/index_eng.php](https://jointips.or.kr/index_eng.php) — `en`, 266 tokens, 1 env hits — keywords: `environment`×1
5. [https://jointips.or.kr/bbs/board.php?bo_table=eng_startup](https://jointips.or.kr/bbs/board.php?bo_table=eng_startup) — `en`, 611 tokens, 3 env hits — keywords: `energy`×2, `carbon`×1
6. [https://jointips.or.kr/bbs/eng_media.php](https://jointips.or.kr/bbs/eng_media.php) — `en`, 2,791 tokens, 2 env hits — keywords: `recharge`×2
7. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=140](https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=140) — `en`, 99 tokens, 0 env hits
8. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=139](https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=139) — `en`, 85 tokens, 1 env hits — keywords: `energy`×1
9. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=138](https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=138) — `en`, 124 tokens, 0 env hits
10. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=137](https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=137) — `en`, 81 tokens, 1 env hits — keywords: `energy`×1
11. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=136](https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=136) — `en`, 87 tokens, 1 env hits — keywords: `climate`×1
12. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=135](https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=135) — `en`, 110 tokens, 1 env hits — keywords: `energy`×1
13. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=134](https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=134) — `en`, 78 tokens, 0 env hits
14. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=133](https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=133) — `en`, 76 tokens, 0 env hits
15. [https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=132](https://jointips.or.kr/bbs/board.php?bo_table=eng_company&wr_id=132) — `en`, 83 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `environment` × 2
- `recharge` × 2
- `carbon` × 1
- `climate` × 1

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
