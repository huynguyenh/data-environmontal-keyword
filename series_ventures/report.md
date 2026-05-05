# Word Count Report: https://s-ventures.co.kr

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** kr (primary: `kr`)
- **translated:** 0
- **total_word_count:** 2,013
- **env_word_count:** 14
- **env_orientation_raw:** 0.70%

## Multi-language alternates declared by site

- `kr` → [https://s-ventures.co.kr/](https://s-ventures.co.kr/)

## Sources cited (pages crawled)

1. [https://s-ventures.co.kr/](https://s-ventures.co.kr/) — `ko`, 204 tokens, 2 env hits — keywords: `air`×1, `environment`×1
2. [https://s-ventures.co.kr/vensday/bvensday](https://s-ventures.co.kr/vensday/bvensday) — `mixed`, 104 tokens, 0 env hits
3. [https://s-ventures.co.kr/?lang=en](https://s-ventures.co.kr/?lang=en) — `en`, 887 tokens, 11 env hits — keywords: `air`×4, `environment`×4, `eco-friendly`×3
4. [https://s-ventures.co.kr/team](https://s-ventures.co.kr/team) — `en`, 111 tokens, 0 env hits
5. [https://s-ventures.co.kr/vensday](https://s-ventures.co.kr/vensday) — `?`, 0 tokens, 0 env hits
6. [https://s-ventures.co.kr/ourworks](https://s-ventures.co.kr/ourworks) — `ko`, 72 tokens, 0 env hits
7. [https://s-ventures.co.kr/news](https://s-ventures.co.kr/news) — `ko`, 89 tokens, 0 env hits
8. [https://s-ventures.co.kr/seriesstrong](https://s-ventures.co.kr/seriesstrong) — `ko`, 90 tokens, 0 env hits
9. [https://s-ventures.co.kr/post/74343](https://s-ventures.co.kr/post/74343) — `ko`, 55 tokens, 0 env hits
10. [https://s-ventures.co.kr/post/74342](https://s-ventures.co.kr/post/74342) — `ko`, 63 tokens, 0 env hits
11. [https://s-ventures.co.kr/post/72413](https://s-ventures.co.kr/post/72413) — `ko`, 92 tokens, 0 env hits
12. [https://s-ventures.co.kr/post/72405](https://s-ventures.co.kr/post/72405) — `ko`, 61 tokens, 0 env hits
13. [https://s-ventures.co.kr/post/71672](https://s-ventures.co.kr/post/71672) — `ko`, 74 tokens, 0 env hits
14. [https://s-ventures.co.kr/post/70504](https://s-ventures.co.kr/post/70504) — `ko`, 58 tokens, 1 env hits — keywords: `energy`×1
15. [https://s-ventures.co.kr/post/67961](https://s-ventures.co.kr/post/67961) — `ko`, 53 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 5
- `environment` × 5
- `eco-friendly` × 3
- `energy` × 1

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
