# Word Count Report: https://www.janestreet.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:**  en (primary: ` en`)
- **translated:** 0
- **total_word_count:** 12,947
- **env_word_count:** 10
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- ` en` → [https://janestreet.com/](https://janestreet.com/)

## Sources cited (pages crawled)

1. [https://janestreet.com/](https://janestreet.com/) — `en`, 207 tokens, 0 env hits
2. [https://janestreet.com/join-jane-street/overview](https://janestreet.com/join-jane-street/overview) — `en`, 1,231 tokens, 0 env hits
3. [https://janestreet.com/culture/overview](https://janestreet.com/culture/overview) — `en`, 347 tokens, 1 env hits — keywords: `environments`×1
4. [https://janestreet.com/what-we-do/global-capital-markets](https://janestreet.com/what-we-do/global-capital-markets) — `en`, 201 tokens, 0 env hits
5. [https://janestreet.com/technology](https://janestreet.com/technology) — `en`, 1,115 tokens, 1 env hits — keywords: `environment`×1
6. [https://janestreet.com/who-we-are](https://janestreet.com/who-we-are) — `en`, 563 tokens, 0 env hits
7. [https://janestreet.com/what-we-do/overview](https://janestreet.com/what-we-do/overview) — `en`, 600 tokens, 1 env hits — keywords: `environments`×1
8. [https://janestreet.com/what-we-do/client-offering](https://janestreet.com/what-we-do/client-offering) — `en`, 934 tokens, 1 env hits — keywords: `environments`×1
9. [https://janestreet.com/join-jane-street/interviewing](https://janestreet.com/join-jane-street/interviewing) — `en`, 2,179 tokens, 1 env hits — keywords: `environment`×1
10. [https://janestreet.com/join-jane-street/machine-learning](https://janestreet.com/join-jane-street/machine-learning) — `en`, 724 tokens, 0 env hits
11. [https://janestreet.com/join-jane-street/programs-and-events?location=all-locations&program-type=all-programs&event-type=all-events&show-programs=false&show-events=true](https://janestreet.com/join-jane-street/programs-and-events?location=all-locations&program-type=all-programs&event-type=all-events&show-programs=false&show-events=true) — `en`, 641 tokens, 0 env hits
12. [https://janestreet.com/ad-cookie-policy](https://janestreet.com/ad-cookie-policy) — `en`, 976 tokens, 0 env hits
13. [https://janestreet.com/join-jane-street/departments](https://janestreet.com/join-jane-street/departments) — `en`, 1,939 tokens, 5 env hits — keywords: `environment`×4, `environments`×1
14. [https://janestreet.com/join-jane-street/programs-and-events](https://janestreet.com/join-jane-street/programs-and-events) — `en`, 641 tokens, 0 env hits
15. [https://janestreet.com/join-jane-street/internships](https://janestreet.com/join-jane-street/internships) — `en`, 649 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `environments` × 4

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
