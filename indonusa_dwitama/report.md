# Word Count Report: https://www.indonusadwitama.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,216
- **env_word_count:** 4
- **env_orientation_raw:** 0.18%

## Sources cited (pages crawled)

1. [https://indonusadwitama.com/](https://indonusadwitama.com/) — `en`, 360 tokens, 2 env hits — keywords: `sustainable`×1, `natural`×1
2. [https://indonusadwitama.com/commissioners/cipta-wira-utama](https://indonusadwitama.com/commissioners/cipta-wira-utama) — `en`, 113 tokens, 0 env hits
3. [https://indonusadwitama.com/commissioners/susan-pranata](https://indonusadwitama.com/commissioners/susan-pranata) — `en`, 135 tokens, 0 env hits
4. [https://indonusadwitama.com/commissioners/m-yasin](https://indonusadwitama.com/commissioners/m-yasin) — `en`, 137 tokens, 0 env hits
5. [https://indonusadwitama.com/investor-companies/standard-charted-sekuritas-indonesia](https://indonusadwitama.com/investor-companies/standard-charted-sekuritas-indonesia) — `en`, 103 tokens, 0 env hits
6. [https://indonusadwitama.com/investor-companies/wallex](https://indonusadwitama.com/investor-companies/wallex) — `en`, 115 tokens, 0 env hits
7. [https://indonusadwitama.com/it-internet](https://indonusadwitama.com/it-internet) — `en`, 316 tokens, 0 env hits
8. [https://indonusadwitama.com/team-members/yohana-fran](https://indonusadwitama.com/team-members/yohana-fran) — `en`, 141 tokens, 0 env hits
9. [https://indonusadwitama.com/investor-companies/vospay](https://indonusadwitama.com/investor-companies/vospay) — `en`, 93 tokens, 0 env hits
10. [https://indonusadwitama.com/advisors/darjoto-setyawan](https://indonusadwitama.com/advisors/darjoto-setyawan) — `en`, 131 tokens, 1 env hits — keywords: `environments`×1
11. [https://indonusadwitama.com/investor-companies/qontak](https://indonusadwitama.com/investor-companies/qontak) — `en`, 108 tokens, 0 env hits
12. [https://indonusadwitama.com/investor-companies/palm-oil-plantation-west-kalimantan](https://indonusadwitama.com/investor-companies/palm-oil-plantation-west-kalimantan) — `en`, 128 tokens, 0 env hits
13. [https://indonusadwitama.com/investor-companies/tokopedia](https://indonusadwitama.com/investor-companies/tokopedia) — `en`, 77 tokens, 0 env hits
14. [https://indonusadwitama.com/team-members/victor-fungkong](https://indonusadwitama.com/team-members/victor-fungkong) — `en`, 149 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://indonusadwitama.com/investor-companies/duithape](https://indonusadwitama.com/investor-companies/duithape) — `en`, 110 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `natural` × 1
- `environments` × 1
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
