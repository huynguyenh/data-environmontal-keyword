# Word Count Report: https://www.hypefast.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,549
- **env_word_count:** 41
- **env_orientation_raw:** 0.74%

## Multi-language alternates declared by site

- `en` → [https://hypefast.id/](https://hypefast.id/)

## Sources cited (pages crawled)

1. [https://hypefast.id/](https://hypefast.id/) — `en`, 190 tokens, 0 env hits
2. [https://hypefast.id/about-us](https://hypefast.id/about-us) — `en`, 536 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://hypefast.id/post/esg-compliance-the-inevitable-future-for-brands](https://hypefast.id/post/esg-compliance-the-inevitable-future-for-brands) — `en`, 999 tokens, 23 env hits — keywords: `environmental`×6, `environment`×4, `sustainable`×3, `climate`×2, `ecological`×2, `recycle`×1, `sustainability`×1, `waste`×1, `energy-efficient`×1, `eco-friendly`×1, `environmentally`×1
4. [https://hypefast.id/esg](https://hypefast.id/esg) — `en`, 43 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://hypefast.id/our-brands](https://hypefast.id/our-brands) — `en`, 118 tokens, 1 env hits — keywords: `natural`×1
6. [https://hypefast.id/blog](https://hypefast.id/blog) — `en`, 72 tokens, 0 env hits
7. [https://hypefast.id/post/towards-a-2027-ipo-hypefast-announces-business-transformation-strengthening-an-agile-integrated-r](https://hypefast.id/post/towards-a-2027-ipo-hypefast-announces-business-transformation-strengthening-an-agile-integrated-r) — `en`, 643 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://hypefast.id/post/look-forward-indonesia-what-do-you-see](https://hypefast.id/post/look-forward-indonesia-what-do-you-see) — `en`, 995 tokens, 2 env hits — keywords: `air`×2
9. [https://hypefast.id/post/navigating-local-brand-winter-strategies-for-survival-amid-rising-costs-and-competition](https://hypefast.id/post/navigating-local-brand-winter-strategies-for-survival-amid-rising-costs-and-competition) — `en`, 1,451 tokens, 6 env hits — keywords: `sustainability`×3, `sustainable`×1, `environment`×1, `climate`×1
10. [https://hypefast.id/nyonya-piyama](https://hypefast.id/nyonya-piyama) — `en`, 82 tokens, 0 env hits
11. [https://hypefast.id/luxcrime](https://hypefast.id/luxcrime) — `en`, 89 tokens, 1 env hits — keywords: `natural`×1
12. [https://hypefast.id/nona-rara](https://hypefast.id/nona-rara) — `en`, 90 tokens, 1 env hits — keywords: `preserving`×1
13. [https://hypefast.id/koze](https://hypefast.id/koze) — `en`, 67 tokens, 0 env hits
14. [https://hypefast.id/cessa-natural](https://hypefast.id/cessa-natural) — `en`, 82 tokens, 3 env hits — keywords: `natural`×3
15. [https://hypefast.id/nyonya-nursingwear](https://hypefast.id/nyonya-nursingwear) — `en`, 92 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `environmental` × 6
- `environment` × 5
- `sustainability` × 5
- `natural` × 5
- `climate` × 3
- `ecological` × 2
- `air` × 2
- `recycle` × 1
- `waste` × 1
- `energy-efficient` × 1
- `eco-friendly` × 1
- `environmentally` × 1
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
