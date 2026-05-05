# Word Count Report: https://www.sea.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,194
- **env_word_count:** 17
- **env_orientation_raw:** 0.77%

## Multi-language alternates declared by site

- `en` → [https://sea.com/](https://sea.com/)

## Sources cited (pages crawled)

1. [https://sea.com/](https://sea.com/) — `en`, 117 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://sea.com/aboutus/ourvalues](https://sea.com/aboutus/ourvalues) — `en`, 313 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://sea.com/sustainability](https://sea.com/sustainability) — `en`, 172 tokens, 4 env hits — keywords: `sustainability`×4
4. [https://sea.com/aboutus](https://sea.com/aboutus) — `?`, 0 tokens, 0 env hits
5. [https://sea.com/aboutus/leadership](https://sea.com/aboutus/leadership) — `en`, 96 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://sea.com/aboutus/leadership/management](https://sea.com/aboutus/leadership/management) — `en`, 117 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://sea.com/aboutus/leadership/management/ForrestLi](https://sea.com/aboutus/leadership/management/ForrestLi) — `en`, 192 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://sea.com/aboutus/leadership/management/GangYe](https://sea.com/aboutus/leadership/management/GangYe) — `en`, 165 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://sea.com/aboutus/leadership/management/ChrisFeng](https://sea.com/aboutus/leadership/management/ChrisFeng) — `en`, 188 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://sea.com/aboutus/leadership/management/TonyHou](https://sea.com/aboutus/leadership/management/TonyHou) — `en`, 206 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://sea.com/aboutus/leadership/management/TerryZhao](https://sea.com/aboutus/leadership/management/TerryZhao) — `en`, 158 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://sea.com/aboutus/leadership/management/YanjunWang](https://sea.com/aboutus/leadership/management/YanjunWang) — `en`, 178 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://sea.com/aboutus/leadership/management/DavidChen](https://sea.com/aboutus/leadership/management/DavidChen) — `en`, 169 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://sea.com/products/garena](https://sea.com/products/garena) — `en`, 62 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://sea.com/products/shopee](https://sea.com/products/shopee) — `en`, 61 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 17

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
