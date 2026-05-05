# Word Count Report: https://www.roslintech.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,772
- **env_word_count:** 29
- **env_orientation_raw:** 0.43%

## Multi-language alternates declared by site

- `en` → [https://roslintech.com/](https://roslintech.com/)

## Sources cited (pages crawled)

1. [https://roslintech.com/](https://roslintech.com/) — `en`, 374 tokens, 3 env hits — keywords: `sustainable`×2, `environmental`×1
2. [https://roslintech.com/news](https://roslintech.com/news) — `en`, 222 tokens, 0 env hits
3. [https://roslintech.com/our-team](https://roslintech.com/our-team) — `en`, 770 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
4. [https://roslintech.com/our-cells](https://roslintech.com/our-cells) — `en`, 472 tokens, 0 env hits
5. [https://roslintech.com/investors](https://roslintech.com/investors) — `en`, 271 tokens, 4 env hits — keywords: `sustainable`×3, `environmental`×1
6. [https://roslintech.com/cells/porcine-ipsc](https://roslintech.com/cells/porcine-ipsc) — `en`, 320 tokens, 0 env hits
7. [https://roslintech.com/cells/bovine-esc](https://roslintech.com/cells/bovine-esc) — `en`, 286 tokens, 4 env hits — keywords: `fertilised`×3, `fertilisation`×1
8. [https://roslintech.com/cells/ovine-ipsc](https://roslintech.com/cells/ovine-ipsc) — `en`, 219 tokens, 0 env hits
9. [https://roslintech.com/cells/ovine-esc](https://roslintech.com/cells/ovine-esc) — `en`, 194 tokens, 0 env hits
10. [https://roslintech.com/news/roslin-tech-announced-new-investment-from-kickstart-ventures](https://roslintech.com/news/roslin-tech-announced-new-investment-from-kickstart-ventures) — `en`, 879 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://roslintech.com/news/roslin-tech-closes-series-a-funding-round](https://roslintech.com/news/roslin-tech-closes-series-a-funding-round) — `en`, 1,318 tokens, 6 env hits — keywords: `sustainable`×2, `environmental`×1, `sustainability`×1, `preservation`×1, `climate`×1
12. [https://roslintech.com/news/roslin-tech-featured-in-protein-production-technology-international](https://roslintech.com/news/roslin-tech-featured-in-protein-production-technology-international) — `en`, 171 tokens, 0 env hits
13. [https://roslintech.com/news/roslin-tech-to-participate-in-scottish-government-cop28-net-zero-delegation](https://roslintech.com/news/roslin-tech-to-participate-in-scottish-government-cop28-net-zero-delegation) — `en`, 330 tokens, 6 env hits — keywords: `energy`×4, `climate`×1, `solariskit`×1
14. [https://roslintech.com/news/roslin-tech-have-strong-presence-at-isccm9](https://roslintech.com/news/roslin-tech-have-strong-presence-at-isccm9) — `en`, 133 tokens, 0 env hits
15. [https://roslintech.com/news/dr-deepoka-rajesh-joins-roslin-technologies-as-chief-scientific-officer](https://roslintech.com/news/dr-deepoka-rajesh-joins-roslin-technologies-as-chief-scientific-officer) — `en`, 813 tokens, 2 env hits — keywords: `environmental`×2

## Env-word breakdown (matched, in original language)

- `sustainable` × 10
- `environmental` × 5
- `energy` × 4
- `fertilised` × 3
- `sustainability` × 2
- `climate` × 2
- `fertilisation` × 1
- `preservation` × 1
- `solariskit` × 1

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
