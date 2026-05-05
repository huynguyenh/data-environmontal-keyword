# Word Count Report: https://www.palindromellp.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,286
- **env_word_count:** 13
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://palindromellp.com/](https://palindromellp.com/)

## Sources cited (pages crawled)

1. [https://palindromellp.com/](https://palindromellp.com/) — `en`, 371 tokens, 2 env hits — keywords: `preservation`×1, `preserving`×1
2. [https://palindromellp.com/portfolio](https://palindromellp.com/portfolio) — `en`, 517 tokens, 2 env hits — keywords: `erosion`×2
3. [https://palindromellp.com/secure-file-upload](https://palindromellp.com/secure-file-upload) — `en`, 106 tokens, 0 env hits
4. [https://palindromellp.com/understanding-business-valuation](https://palindromellp.com/understanding-business-valuation) — `en`, 1,077 tokens, 2 env hits — keywords: `environment`×2
5. [https://palindromellp.com/creating-stability-for-long-term-business-careers](https://palindromellp.com/creating-stability-for-long-term-business-careers) — `en`, 1,545 tokens, 4 env hits — keywords: `environment`×3, `energy`×1
6. [https://palindromellp.com/top-10-ways-to-prepare-for-selling-your-business](https://palindromellp.com/top-10-ways-to-prepare-for-selling-your-business) — `en`, 2,002 tokens, 3 env hits — keywords: `energy`×2, `environment`×1
7. [https://palindromellp.com/team](https://palindromellp.com/team) — `en`, 218 tokens, 0 env hits
8. [https://palindromellp.com/insights](https://palindromellp.com/insights) — `en`, 203 tokens, 0 env hits
9. [https://palindromellp.com/team/april-needham](https://palindromellp.com/team/april-needham) — `en`, 218 tokens, 0 env hits
10. [https://palindromellp.com/team/adam-gelhausen](https://palindromellp.com/team/adam-gelhausen) — `en`, 195 tokens, 0 env hits
11. [https://palindromellp.com/team/brooke-hames](https://palindromellp.com/team/brooke-hames) — `en`, 230 tokens, 0 env hits
12. [https://palindromellp.com/team/marna-stoove](https://palindromellp.com/team/marna-stoove) — `en`, 191 tokens, 0 env hits
13. [https://palindromellp.com/category/uncategorized](https://palindromellp.com/category/uncategorized) — `en`, 205 tokens, 0 env hits
14. [https://palindromellp.com/author/pmedia](https://palindromellp.com/author/pmedia) — `en`, 208 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `energy` × 3
- `erosion` × 2
- `preservation` × 1
- `preserving` × 1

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
