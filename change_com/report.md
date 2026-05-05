# Word Count Report: https://change-com.no

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** nb (primary: `nb`)
- **translated:** 0
- **total_word_count:** 10,892
- **env_word_count:** 15
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `nb` → [https://change-com.no/](https://change-com.no/)

## Sources cited (pages crawled)

1. [https://change-com.no/](https://change-com.no/) — `en`, 324 tokens, 4 env hits — keywords: `energy`×2, `sustainable`×2
2. [https://change-com.no/about-us](https://change-com.no/about-us) — `en`, 272 tokens, 0 env hits
3. [https://change-com.no/kapittel-6-smarttelefonen](https://change-com.no/kapittel-6-smarttelefonen) — `no`, 2,419 tokens, 0 env hits
4. [https://change-com.no/news](https://change-com.no/news) — `no`, 1,528 tokens, 5 env hits — keywords: `energy`×2, `solar`×2, `sustainable`×1
5. [https://change-com.no/kina-i-endring-et-nytt-blikk](https://change-com.no/kina-i-endring-et-nytt-blikk) — `no`, 835 tokens, 0 env hits
6. [https://change-com.no/kapittel-7-artificial-intelligence](https://change-com.no/kapittel-7-artificial-intelligence) — `no`, 3,002 tokens, 0 env hits
7. [https://change-com.no/portfolio](https://change-com.no/portfolio) — `en`, 88 tokens, 0 env hits
8. [https://change-com.no/change-com-has-invested-in-eferio-communications-a-company-preparing-the-african-markets-for-mvno-and-iot-services](https://change-com.no/change-com-has-invested-in-eferio-communications-a-company-preparing-the-african-markets-for-mvno-and-iot-services) — `en`, 185 tokens, 0 env hits
9. [https://change-com.no/change-com-invests-in-roadside-assistance-and-rescue-services](https://change-com.no/change-com-invests-in-roadside-assistance-and-rescue-services) — `en`, 226 tokens, 0 env hits
10. [https://change-com.no/ny-investering-i-solenergi](https://change-com.no/ny-investering-i-solenergi) — `no`, 337 tokens, 6 env hits — keywords: `energy`×5, `solar`×1
11. [https://change-com.no/solenergi-i-afrika](https://change-com.no/solenergi-i-afrika) — `no`, 335 tokens, 0 env hits
12. [https://change-com.no/nabobil-og-delingsokonomien](https://change-com.no/nabobil-og-delingsokonomien) — `no`, 299 tokens, 0 env hits
13. [https://change-com.no/kina-tar-posisjon-i-det-digitale-samfunnet](https://change-com.no/kina-tar-posisjon-i-det-digitale-samfunnet) — `no`, 279 tokens, 0 env hits
14. [https://change-com.no/optimisme-i-etiopia](https://change-com.no/optimisme-i-etiopia) — `no`, 239 tokens, 0 env hits
15. [https://change-com.no/digitalisering-henger-norge-med](https://change-com.no/digitalisering-henger-norge-med) — `no`, 524 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 9
- `sustainable` × 3
- `solar` × 3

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
