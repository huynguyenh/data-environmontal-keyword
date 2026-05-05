# Word Count Report: https://www.1337.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,811
- **env_word_count:** 30
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://1337.ventures/](https://1337.ventures/)

## Sources cited (pages crawled)

1. [https://1337.ventures/](https://1337.ventures/) — `en`, 286 tokens, 0 env hits
2. [https://1337.ventures/about](https://1337.ventures/about) — `en`, 314 tokens, 0 env hits
3. [https://1337.ventures/impact-reflection-2021](https://1337.ventures/impact-reflection-2021) — `en`, 222 tokens, 0 env hits
4. [https://1337.ventures/raif-impact-challenge-2022-usd-70000-islamic-finance](https://1337.ventures/raif-impact-challenge-2022-usd-70000-islamic-finance) — `en`, 587 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
5. [https://1337.ventures/everything-you-need-to-know-about-startup-business-models](https://1337.ventures/everything-you-need-to-know-about-startup-business-models) — `en`, 1,168 tokens, 3 env hits — keywords: `sustainable`×2, `wasted`×1
6. [https://1337.ventures/arus-oils-sustainability-drive-over-2-million-kgs-recycled](https://1337.ventures/arus-oils-sustainability-drive-over-2-million-kgs-recycled) — `en`, 632 tokens, 14 env hits — keywords: `sustainability`×4, `energy`×2, `recycling`×2, `recycled`×1, `waste`×1, `sustainable`×1, `waste-to-energy`×1, `environmental`×1, `recycle`×1
7. [https://1337.ventures/unearth-secures-investment-sustainable-furniture-resale](https://1337.ventures/unearth-secures-investment-sustainable-furniture-resale) — `en`, 523 tokens, 9 env hits — keywords: `sustainable`×3, `waste`×3, `environmental`×2, `sustainability`×1
8. [https://1337.ventures/raif-impact-challenge-prize](https://1337.ventures/raif-impact-challenge-prize) — `en`, 205 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
9. [https://1337.ventures/asda](https://1337.ventures/asda) — `en`, 933 tokens, 0 env hits
10. [https://1337.ventures/insights-stories](https://1337.ventures/insights-stories) — `en`, 635 tokens, 0 env hits
11. [https://1337.ventures/alpha-startups](https://1337.ventures/alpha-startups) — `en`, 1,246 tokens, 0 env hits
12. [https://1337.ventures/pitch-tuesday](https://1337.ventures/pitch-tuesday) — `en`, 890 tokens, 0 env hits
13. [https://1337.ventures/our-team](https://1337.ventures/our-team) — `en`, 138 tokens, 0 env hits
14. [https://1337.ventures/startups-portfolio](https://1337.ventures/startups-portfolio) — `en`, 466 tokens, 0 env hits
15. [https://1337.ventures/corporate-innovation](https://1337.ventures/corporate-innovation) — `en`, 566 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 8
- `sustainability` × 7
- `waste` × 4
- `environmental` × 3
- `energy` × 2
- `recycling` × 2
- `wasted` × 1
- `recycled` × 1
- `waste-to-energy` × 1
- `recycle` × 1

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
