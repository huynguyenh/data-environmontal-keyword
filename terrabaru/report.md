# Word Count Report: https://www.terrabaru.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,930
- **env_word_count:** 73
- **env_orientation_raw:** 2.49%

## Multi-language alternates declared by site

- `en` → [https://terrabaru.com/](https://terrabaru.com/)
- `id` → [https://terrabaru.com/id/](https://terrabaru.com/id/)

## Sources cited (pages crawled)

1. [https://terrabaru.com/](https://terrabaru.com/) — `en`, 91 tokens, 7 env hits — keywords: `waste`×4, `carbon`×1, `energy`×1, `climate`×1
2. [https://terrabaru.com/about-us](https://terrabaru.com/about-us) — `en`, 558 tokens, 21 env hits — keywords: `carbon`×7, `waste`×4, `energy`×4, `water`×2, `sustainable`×2, `sustainability`×2
3. [https://terrabaru.com/our-products](https://terrabaru.com/our-products) — `en`, 288 tokens, 16 env hits — keywords: `carbon`×6, `waste`×6, `climate`×2, `sustainable`×2
4. [https://terrabaru.com/what-we-do](https://terrabaru.com/what-we-do) — `en`, 203 tokens, 4 env hits — keywords: `waste`×2, `carbon`×1, `climate`×1
5. [https://terrabaru.com/community-development](https://terrabaru.com/community-development) — `en`, 26 tokens, 2 env hits — keywords: `carbon`×1, `sustainable`×1
6. [https://terrabaru.com/work-with-us](https://terrabaru.com/work-with-us) — `en`, 43 tokens, 2 env hits — keywords: `carbon`×1, `sustainability`×1
7. [https://terrabaru.com/id](https://terrabaru.com/id) — `id`, 95 tokens, 1 env hits — keywords: `carbon`×1
8. [https://terrabaru.com/id/project-pnz-x-gupon-id](https://terrabaru.com/id/project-pnz-x-gupon-id) — `id`, 197 tokens, 2 env hits — keywords: `carbon`×1, `water`×1
9. [https://terrabaru.com/project-pnz-x-gupon](https://terrabaru.com/project-pnz-x-gupon) — `en`, 196 tokens, 7 env hits — keywords: `sustainable`×3, `carbon`×1, `waste`×1, `energy`×1, `water`×1
10. [https://terrabaru.com/id/tentang-kami](https://terrabaru.com/id/tentang-kami) — `id`, 568 tokens, 6 env hits — keywords: `carbon`×3, `air`×2, `sustainable`×1
11. [https://terrabaru.com/id/apa-yang-kami-lakukan](https://terrabaru.com/id/apa-yang-kami-lakukan) — `id`, 192 tokens, 1 env hits — keywords: `carbon`×1
12. [https://terrabaru.com/id/pengembangan-komunitas](https://terrabaru.com/id/pengembangan-komunitas) — `id`, 31 tokens, 1 env hits — keywords: `carbon`×1
13. [https://terrabaru.com/id/produk-kami](https://terrabaru.com/id/produk-kami) — `id`, 318 tokens, 1 env hits — keywords: `carbon`×1
14. [https://terrabaru.com/id/kontak-kami](https://terrabaru.com/id/kontak-kami) — `id`, 87 tokens, 1 env hits — keywords: `carbon`×1
15. [https://terrabaru.com/id/bekerja-dengan-kami](https://terrabaru.com/id/bekerja-dengan-kami) — `id`, 37 tokens, 1 env hits — keywords: `carbon`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 28
- `waste` × 17
- `sustainable` × 9
- `energy` × 6
- `climate` × 4
- `water` × 4
- `sustainability` × 3
- `air` × 2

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
