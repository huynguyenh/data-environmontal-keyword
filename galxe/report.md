# Word Count Report: https://www.galxe.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,240
- **env_word_count:** 10
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://galxe.com/](https://galxe.com/)

## Sources cited (pages crawled)

1. [https://galxe.com/](https://galxe.com/) — `en`, 1,412 tokens, 0 env hits
2. [https://galxe.com/about](https://galxe.com/about) — `en`, 579 tokens, 0 env hits
3. [https://galxe.com/score](https://galxe.com/score) — `en`, 755 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
4. [https://galxe.com/press](https://galxe.com/press) — `?`, 0 tokens, 0 env hits
5. [https://galxe.com/passport](https://galxe.com/passport) — `en`, 964 tokens, 0 env hits
6. [https://galxe.com/blog](https://galxe.com/blog) — `en`, 790 tokens, 3 env hits — keywords: `sustainable`×3
7. [https://galxe.com/quest](https://galxe.com/quest) — `en`, 1,290 tokens, 0 env hits
8. [https://galxe.com/identity](https://galxe.com/identity) — `en`, 589 tokens, 0 env hits
9. [https://galxe.com/earndrop](https://galxe.com/earndrop) — `en`, 3,443 tokens, 4 env hits — keywords: `preserving`×4
10. [https://galxe.com/brand](https://galxe.com/brand) — `en`, 1,052 tokens, 1 env hits — keywords: `solar`×1
11. [https://galxe.com/starboard](https://galxe.com/starboard) — `en`, 91 tokens, 0 env hits
12. [https://galxe.com/quest/explore/all](https://galxe.com/quest/explore/all) — `en`, 102 tokens, 0 env hits
13. [https://galxe.com/quest/spaces](https://galxe.com/quest/spaces) — `en`, 15 tokens, 0 env hits
14. [https://galxe.com/starboard/explore](https://galxe.com/starboard/explore) — `en`, 91 tokens, 0 env hits
15. [https://galxe.com/quest/Thea/GCdyztZYyD](https://galxe.com/quest/Thea/GCdyztZYyD) — `en`, 67 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserving` × 4
- `sustainable` × 3
- `environment` × 1
- `environments` × 1
- `solar` × 1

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
