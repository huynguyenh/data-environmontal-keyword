# Word Count Report: https://www.tiholdings.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 147
- **env_word_count:** 6
- **env_orientation_raw:** 4.08%

## Multi-language alternates declared by site

- `en` → [https://www.tiholdings.com/](https://www.tiholdings.com/)

## Sources cited (pages crawled)

1. [https://tiholdings.com/](https://tiholdings.com/) — `en`, 5 tokens, 0 env hits
2. [https://tiholdings.com/about-2](https://tiholdings.com/about-2) — `?`, 0 tokens, 0 env hits
3. [https://tiholdings.com/about](https://tiholdings.com/about) — `en`, 5 tokens, 0 env hits
4. [https://tiholdings.com/esg](https://tiholdings.com/esg) — `mixed`, 5 tokens, 0 env hits
5. [https://tiholdings.com/about/team](https://tiholdings.com/about/team) — `en`, 5 tokens, 0 env hits
6. [https://tiholdings.com/whisper-valley-named-sustainable-community-of-the-year-by-green-builder-magazine](https://tiholdings.com/whisper-valley-named-sustainable-community-of-the-year-by-green-builder-magazine) — `en`, 16 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://tiholdings.com/austin-eco-development-whisper-valley-bets-big-on-sustainable-suburbs](https://tiholdings.com/austin-eco-development-whisper-valley-bets-big-on-sustainable-suburbs) — `en`, 13 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://tiholdings.com/about-the-currency-psychology-of-investors](https://tiholdings.com/about-the-currency-psychology-of-investors) — `en`, 10 tokens, 0 env hits
9. [https://tiholdings.com/when-sustainability-starts-underground](https://tiholdings.com/when-sustainability-starts-underground) — `en`, 8 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://tiholdings.com/taurus-taps-industry-veteran-eric-bradley-to-oversee-the-firms-sustainability-initiatives](https://tiholdings.com/taurus-taps-industry-veteran-eric-bradley-to-oversee-the-firms-sustainability-initiatives) — `en`, 17 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://tiholdings.com/traditional-developers-shift-focus-to-sustainability](https://tiholdings.com/traditional-developers-shift-focus-to-sustainability) — `en`, 10 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://tiholdings.com/building-retrofits-the-key-to-commercial-real-estate-achieving-net-zero-emissions](https://tiholdings.com/building-retrofits-the-key-to-commercial-real-estate-achieving-net-zero-emissions) — `en`, 15 tokens, 1 env hits — keywords: `emissions`×1
13. [https://tiholdings.com/taurus-investment-holdings-and-aegon-asset-management-announce-esg-centric-decarbonization-venture](https://tiholdings.com/taurus-investment-holdings-and-aegon-asset-management-announce-esg-centric-decarbonization-venture) — `en`, 15 tokens, 0 env hits
14. [https://tiholdings.com/tpg-real-estate-and-taurus-announce-esg-centric-joint-venture-for-development-within-avian-pointe](https://tiholdings.com/tpg-real-estate-and-taurus-announce-esg-centric-joint-venture-for-development-within-avian-pointe) — `en`, 18 tokens, 0 env hits
15. [https://tiholdings.com/net-zero-isnt-just-good-for-the-environment-its-also-a-value-add-strategy](https://tiholdings.com/net-zero-isnt-just-good-for-the-environment-its-also-a-value-add-strategy) — `en`, 5 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 3
- `sustainable` × 2
- `emissions` × 1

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
