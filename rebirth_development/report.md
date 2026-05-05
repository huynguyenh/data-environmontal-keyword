# Word Count Report: https://www.rebirthdevelopment.nl

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,732
- **env_word_count:** 10
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://rebirthdevelopment.nl/](https://rebirthdevelopment.nl/)

## Sources cited (pages crawled)

1. [https://rebirthdevelopment.nl/](https://rebirthdevelopment.nl/) — `en`, 775 tokens, 3 env hits — keywords: `energy`×1, `natural`×1, `environment`×1
2. [https://rebirthdevelopment.nl/who-we-are](https://rebirthdevelopment.nl/who-we-are) — `en`, 405 tokens, 0 env hits
3. [https://rebirthdevelopment.nl/what-we-do](https://rebirthdevelopment.nl/what-we-do) — `en`, 254 tokens, 1 env hits — keywords: `environment`×1
4. [https://rebirthdevelopment.nl/news](https://rebirthdevelopment.nl/news) — `en`, 801 tokens, 4 env hits — keywords: `waterman`×3, `environmental`×1
5. [https://rebirthdevelopment.nl/projects/central-parkstraat](https://rebirthdevelopment.nl/projects/central-parkstraat) — `en`, 139 tokens, 0 env hits
6. [https://rebirthdevelopment.nl/projects/acaciastraat-fahrenheitstraat-2](https://rebirthdevelopment.nl/projects/acaciastraat-fahrenheitstraat-2) — `en`, 132 tokens, 0 env hits
7. [https://rebirthdevelopment.nl/vacancies](https://rebirthdevelopment.nl/vacancies) — `en`, 205 tokens, 0 env hits
8. [https://rebirthdevelopment.nl/projects/loosduinse-hoofdstraat-315](https://rebirthdevelopment.nl/projects/loosduinse-hoofdstraat-315) — `en`, 202 tokens, 0 env hits
9. [https://rebirthdevelopment.nl/?page_id=24](https://rebirthdevelopment.nl/?page_id=24) — `?`, 0 tokens, 0 env hits
10. [https://rebirthdevelopment.nl/cdn-cgi/l/email-protection](https://rebirthdevelopment.nl/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
11. [https://rebirthdevelopment.nl/rebirth-secures-full-acquisition-of-baia-vista-ground](https://rebirthdevelopment.nl/rebirth-secures-full-acquisition-of-baia-vista-ground) — `en`, 215 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://rebirthdevelopment.nl/sami-verde-enters-pre-launch-phase](https://rebirthdevelopment.nl/sami-verde-enters-pre-launch-phase) — `en`, 158 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://rebirthdevelopment.nl/projects/zeekant-107-2](https://rebirthdevelopment.nl/projects/zeekant-107-2) — `en`, 181 tokens, 0 env hits
14. [https://rebirthdevelopment.nl/projects/havenplein](https://rebirthdevelopment.nl/projects/havenplein) — `en`, 126 tokens, 0 env hits
15. [https://rebirthdevelopment.nl/projects/baia-vista-residence-curacao](https://rebirthdevelopment.nl/projects/baia-vista-residence-curacao) — `en`, 139 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterman` × 3
- `environment` × 2
- `sustainable` × 2
- `energy` × 1
- `natural` × 1
- `environmental` × 1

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
