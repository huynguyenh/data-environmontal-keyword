# Word Count Report: https://mplus.dk

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** da
- **languages_available:** da (primary: `da`)
- **translated:** 0
- **total_word_count:** 6,209
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `da` → [https://mplus.dk/](https://mplus.dk/)

## Sources cited (pages crawled)

1. [https://mplus.dk/](https://mplus.dk/) — `da`, 339 tokens, 0 env hits
2. [https://mplus.dk/investering](https://mplus.dk/investering) — `da`, 303 tokens, 0 env hits
3. [https://mplus.dk/nyhed/nyt-liv-i-graven-roxy-malt-aabner-i-markant-ombygget-ejendom](https://mplus.dk/nyhed/nyt-liv-i-graven-roxy-malt-aabner-i-markant-ombygget-ejendom) — `da`, 407 tokens, 0 env hits
4. [https://mplus.dk/nyhed/10-aar-med-udvikling-ansvar-og-forandring-claus-porsgaard-markerer-jubilaeum-i-m](https://mplus.dk/nyhed/10-aar-med-udvikling-ansvar-og-forandring-claus-porsgaard-markerer-jubilaeum-i-m) — `da`, 781 tokens, 0 env hits
5. [https://mplus.dk/ejendomsudvikling](https://mplus.dk/ejendomsudvikling) — `da`, 404 tokens, 0 env hits
6. [https://mplus.dk/nyheder](https://mplus.dk/nyheder) — `da`, 575 tokens, 0 env hits
7. [https://mplus.dk/nyhed/femilet-aabner-ny-butik-midt-paa-stroeget-i-horsens](https://mplus.dk/nyhed/femilet-aabner-ny-butik-midt-paa-stroeget-i-horsens) — `da`, 326 tokens, 0 env hits
8. [https://mplus.dk/privatlivspolitik](https://mplus.dk/privatlivspolitik) — `da`, 1,115 tokens, 0 env hits
9. [https://mplus.dk/boligudlejning](https://mplus.dk/boligudlejning) — `da`, 109 tokens, 0 env hits
10. [https://mplus.dk/om-mplus/presse](https://mplus.dk/om-mplus/presse) — `da`, 53 tokens, 0 env hits
11. [https://mplus.dk/kontakt](https://mplus.dk/kontakt) — `da`, 51 tokens, 0 env hits
12. [https://mplus.dk/om-mplus](https://mplus.dk/om-mplus) — `da`, 824 tokens, 0 env hits
13. [https://mplus.dk/karriere](https://mplus.dk/karriere) — `da`, 463 tokens, 0 env hits
14. [https://mplus.dk/nyhed/m-deltager-paa-mipim-2026-i-cannes](https://mplus.dk/nyhed/m-deltager-paa-mipim-2026-i-cannes) — `da`, 254 tokens, 0 env hits
15. [https://mplus.dk/parkering](https://mplus.dk/parkering) — `da`, 205 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
