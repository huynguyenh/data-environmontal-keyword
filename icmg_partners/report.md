# Word Count Report: https://www.icmggroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 23,147
- **env_word_count:** 62
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://icmggroup.com/en](https://icmggroup.com/en)

## Sources cited (pages crawled)

1. [https://icmggroup.com/en](https://icmggroup.com/en) — `en`, 556 tokens, 1 env hits — keywords: `air`×1
2. [https://icmggroup.com/about](https://icmggroup.com/about) — `en`, 2,032 tokens, 6 env hits — keywords: `energy`×4, `sustainable`×2
3. [https://icmggroup.com/](https://icmggroup.com/) — `en`, 556 tokens, 1 env hits — keywords: `air`×1
4. [https://icmggroup.com/post/n-20260407](https://icmggroup.com/post/n-20260407) — `en`, 544 tokens, 1 env hits — keywords: `energy`×1
5. [https://icmggroup.com/post/n-20260422](https://icmggroup.com/post/n-20260422) — `en`, 2,164 tokens, 5 env hits — keywords: `sustainable`×3, `environments`×1, `energy`×1
6. [https://icmggroup.com/team](https://icmggroup.com/team) — `en`, 5,898 tokens, 17 env hits — keywords: `energy`×7, `sustainable`×3, `environment`×2, `eroding`×1, `air`×1, `climate`×1, `environmental`×1, `sustainability`×1
7. [https://icmggroup.com/site-policy](https://icmggroup.com/site-policy) — `en`, 457 tokens, 0 env hits
8. [https://icmggroup.com/capability/strategy](https://icmggroup.com/capability/strategy) — `en`, 1,931 tokens, 8 env hits — keywords: `sustainable`×5, `preserved`×2, `environment`×1
9. [https://icmggroup.com/capability/leadership](https://icmggroup.com/capability/leadership) — `en`, 3,227 tokens, 4 env hits — keywords: `environment`×1, `energy`×1, `sustainable`×1, `eroding`×1
10. [https://icmggroup.com/media](https://icmggroup.com/media) — `en`, 254 tokens, 0 env hits
11. [https://icmggroup.com/capability/all](https://icmggroup.com/capability/all) — `en`, 75 tokens, 0 env hits
12. [https://icmggroup.com/capability/venture-capital](https://icmggroup.com/capability/venture-capital) — `en`, 3,573 tokens, 10 env hits — keywords: `energy`×4, `environment`×2, `sustainable`×2, `environmental`×1, `eroding`×1
13. [https://icmggroup.com/intellectual-capital](https://icmggroup.com/intellectual-capital) — `en`, 985 tokens, 7 env hits — keywords: `sustainable`×4, `environment`×1, `air`×1, `emission`×1
14. [https://icmggroup.com/post/n-20250306](https://icmggroup.com/post/n-20250306) — `ja`, 501 tokens, 1 env hits — keywords: `energy`×1
15. [https://icmggroup.com/post/i-202208091400](https://icmggroup.com/post/i-202208091400) — `ja`, 394 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `energy` × 20
- `sustainable` × 20
- `environment` × 7
- `air` × 4
- `eroding` × 3
- `environmental` × 2
- `preserved` × 2
- `environments` × 1
- `climate` × 1
- `sustainability` × 1
- `emission` × 1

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
