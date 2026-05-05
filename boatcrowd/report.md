# Word Count Report: https://www.boatcrowd.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 57,225
- **env_word_count:** 40
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://boatcrowd.com/](https://boatcrowd.com/)

## Sources cited (pages crawled)

1. [https://boatcrowd.com/](https://boatcrowd.com/) — `en`, 501 tokens, 0 env hits
2. [https://boatcrowd.com/search?features=jetski](https://boatcrowd.com/search?features=jetski) — `en`, 3,968 tokens, 0 env hits
3. [https://boatcrowd.com/search?features=deck-jacuzzi](https://boatcrowd.com/search?features=deck-jacuzzi) — `en`, 3,968 tokens, 0 env hits
4. [https://boatcrowd.com/search?features=seabob](https://boatcrowd.com/search?features=seabob) — `en`, 3,964 tokens, 0 env hits
5. [https://boatcrowd.com/search?features=zero-speed-stabilizers](https://boatcrowd.com/search?features=zero-speed-stabilizers) — `en`, 3,972 tokens, 0 env hits
6. [https://boatcrowd.com/search?features=scuba-diving](https://boatcrowd.com/search?features=scuba-diving) — `en`, 4,052 tokens, 3 env hits — keywords: `solara`×3
7. [https://boatcrowd.com/yacht-charter-bonaire](https://boatcrowd.com/yacht-charter-bonaire) — `en`, 4,619 tokens, 10 env hits — keywords: `carbon`×3, `water`×2, `unspoilt`×1, `waterline`×1, `waters`×1, `waterfront`×1, `water-based`×1
8. [https://boatcrowd.com/yacht-charter-miami](https://boatcrowd.com/yacht-charter-miami) — `en`, 4,488 tokens, 8 env hits — keywords: `water`×4, `waterfront`×1, `waterway`×1, `waters`×1, `water-toy`×1
9. [https://boatcrowd.com/yacht-charter-seychelles](https://boatcrowd.com/yacht-charter-seychelles) — `en`, 4,447 tokens, 3 env hits — keywords: `waters`×2, `water`×1
10. [https://boatcrowd.com/yacht-charter-mykonos](https://boatcrowd.com/yacht-charter-mykonos) — `en`, 4,663 tokens, 4 env hits — keywords: `waterfront`×2, `waterside`×1, `energy`×1
11. [https://boatcrowd.com/search?boatType=superyacht](https://boatcrowd.com/search?boatType=superyacht) — `en`, 3,969 tokens, 0 env hits
12. [https://boatcrowd.com/yacht-charter-hawaii](https://boatcrowd.com/yacht-charter-hawaii) — `en`, 979 tokens, 3 env hits — keywords: `waters`×2, `air`×1
13. [https://boatcrowd.com/yacht-charter-st-lucia](https://boatcrowd.com/yacht-charter-st-lucia) — `en`, 4,521 tokens, 4 env hits — keywords: `water`×3, `natural`×1
14. [https://boatcrowd.com/yacht-charter-st-thomas](https://boatcrowd.com/yacht-charter-st-thomas) — `en`, 4,665 tokens, 2 env hits — keywords: `waterfront`×2
15. [https://boatcrowd.com/yacht-charter-komodo](https://boatcrowd.com/yacht-charter-komodo) — `en`, 4,449 tokens, 3 env hits — keywords: `water`×2, `waters`×1

## Env-word breakdown (matched, in original language)

- `water` × 12
- `waters` × 7
- `waterfront` × 6
- `solara` × 3
- `carbon` × 3
- `unspoilt` × 1
- `waterline` × 1
- `water-based` × 1
- `waterway` × 1
- `water-toy` × 1
- `waterside` × 1
- `energy` × 1
- `air` × 1
- `natural` × 1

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
