# Word Count Report: https://www.modularcapital.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 41,586
- **env_word_count:** 28
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://modularcapital.xyz/](https://modularcapital.xyz/)

## Sources cited (pages crawled)

1. [https://modularcapital.xyz/](https://modularcapital.xyz/) — `en`, 8 tokens, 0 env hits
2. [https://modularcapital.xyz/writing](https://modularcapital.xyz/writing) — `en`, 164 tokens, 0 env hits
3. [https://modularcapital.xyz/team](https://modularcapital.xyz/team) — `en`, 271 tokens, 0 env hits
4. [https://modularcapital.xyz/venture](https://modularcapital.xyz/venture) — `en`, 568 tokens, 1 env hits — keywords: `air`×1
5. [https://modularcapital.xyz/writing/pendle](https://modularcapital.xyz/writing/pendle) — `en`, 5,347 tokens, 2 env hits — keywords: `sustainable`×2
6. [https://modularcapital.xyz/writing/maple](https://modularcapital.xyz/writing/maple) — `en`, 2,993 tokens, 4 env hits — keywords: `environment`×2, `preserves`×1, `environments`×1
7. [https://modularcapital.xyz/writing/dtravel](https://modularcapital.xyz/writing/dtravel) — `en`, 4,657 tokens, 3 env hits — keywords: `sustainable`×2, `emissions`×1
8. [https://modularcapital.xyz/writing/bob](https://modularcapital.xyz/writing/bob) — `en`, 1,717 tokens, 1 env hits — keywords: `environment`×1
9. [https://modularcapital.xyz/writing/mythical](https://modularcapital.xyz/writing/mythical) — `en`, 4,013 tokens, 4 env hits — keywords: `sustainable`×3, `emissions`×1
10. [https://modularcapital.xyz/writing/akash](https://modularcapital.xyz/writing/akash) — `en`, 3,676 tokens, 1 env hits — keywords: `energy`×1
11. [https://modularcapital.xyz/writing/stride](https://modularcapital.xyz/writing/stride) — `en`, 4,903 tokens, 9 env hits — keywords: `emissions`×5, `energy`×2, `sustainable`×1, `emission`×1
12. [https://modularcapital.xyz/writing/across](https://modularcapital.xyz/writing/across) — `en`, 4,441 tokens, 2 env hits — keywords: `sustainable`×2
13. [https://modularcapital.xyz/writing/braintrust](https://modularcapital.xyz/writing/braintrust) — `en`, 4,886 tokens, 0 env hits
14. [https://modularcapital.xyz/writing/metaplex](https://modularcapital.xyz/writing/metaplex) — `en`, 3,934 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://modularcapital.xyz/home](https://modularcapital.xyz/home) — `en`, 8 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 10
- `emissions` × 7
- `environment` × 3
- `energy` × 3
- `air` × 1
- `preserves` × 1
- `environments` × 1
- `emission` × 1
- `sustainability` × 1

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
