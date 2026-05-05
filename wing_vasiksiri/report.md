# Word Count Report: https://www.wingvasiksiri.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 21,447
- **env_word_count:** 35
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://wingvasiksiri.com/](https://wingvasiksiri.com/)

## Sources cited (pages crawled)

1. [https://wingvasiksiri.com/](https://wingvasiksiri.com/) — `en`, 159 tokens, 0 env hits
2. [https://wingvasiksiri.com/thoughts](https://wingvasiksiri.com/thoughts) — `en`, 263 tokens, 0 env hits
3. [https://wingvasiksiri.com/post/technology-increases-our-humanity](https://wingvasiksiri.com/post/technology-increases-our-humanity) — `en`, 1,428 tokens, 4 env hits — keywords: `natural`×2, `energy`×1, `preserving`×1
4. [https://wingvasiksiri.com/post/wv-fund-ii](https://wingvasiksiri.com/post/wv-fund-ii) — `en`, 163 tokens, 0 env hits
5. [https://wingvasiksiri.com/post/the-compute-grid](https://wingvasiksiri.com/post/the-compute-grid) — `en`, 2,908 tokens, 6 env hits — keywords: `natural`×3, `energy`×2, `wastage`×1
6. [https://wingvasiksiri.com/post/crafting-a-seed-fund](https://wingvasiksiri.com/post/crafting-a-seed-fund) — `en`, 1,208 tokens, 0 env hits
7. [https://wingvasiksiri.com/post/preference-falsification](https://wingvasiksiri.com/post/preference-falsification) — `en`, 1,062 tokens, 1 env hits — keywords: `preserve`×1
8. [https://wingvasiksiri.com/post/power-vcs-and-entrepreneurs](https://wingvasiksiri.com/post/power-vcs-and-entrepreneurs) — `en`, 2,614 tokens, 0 env hits
9. [https://wingvasiksiri.com/post/complexity-incentives](https://wingvasiksiri.com/post/complexity-incentives) — `en`, 1,666 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://wingvasiksiri.com/post/exploring-happiness](https://wingvasiksiri.com/post/exploring-happiness) — `en`, 1,241 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://wingvasiksiri.com/post/sacramental-vs-secular-value](https://wingvasiksiri.com/post/sacramental-vs-secular-value) — `en`, 1,194 tokens, 1 env hits — keywords: `solar`×1
12. [https://wingvasiksiri.com/post/seed-investing-frameworks](https://wingvasiksiri.com/post/seed-investing-frameworks) — `en`, 2,596 tokens, 4 env hits — keywords: `wasted`×1, `energy`×1, `sustainable`×1, `sustainability`×1
13. [https://wingvasiksiri.com/post/complexity-networks](https://wingvasiksiri.com/post/complexity-networks) — `en`, 759 tokens, 1 env hits — keywords: `climate`×1
14. [https://wingvasiksiri.com/post/trust-the-process](https://wingvasiksiri.com/post/trust-the-process) — `en`, 1,389 tokens, 2 env hits — keywords: `air`×1, `natural`×1
15. [https://wingvasiksiri.com/post/the-grid](https://wingvasiksiri.com/post/the-grid) — `en`, 2,797 tokens, 14 env hits — keywords: `energy`×13, `natural`×1

## Env-word breakdown (matched, in original language)

- `energy` × 17
- `natural` × 7
- `sustainable` × 3
- `preserving` × 1
- `wastage` × 1
- `preserve` × 1
- `solar` × 1
- `wasted` × 1
- `sustainability` × 1
- `climate` × 1
- `air` × 1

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
