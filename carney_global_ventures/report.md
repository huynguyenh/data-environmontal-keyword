# Word Count Report: https://www.carneyglobalventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,863
- **env_word_count:** 7
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://carneyglobalventures.com/](https://carneyglobalventures.com/)

## Sources cited (pages crawled)

1. [https://carneyglobalventures.com/](https://carneyglobalventures.com/) — `en`, 172 tokens, 0 env hits
2. [https://carneyglobalventures.com/about](https://carneyglobalventures.com/about) — `en`, 647 tokens, 4 env hits — keywords: `environmentally`×1, `solar`×1, `water`×1, `sustainable`×1
3. [https://carneyglobalventures.com/wentworth-institute-of-technology-library-and-technology-sandbox](https://carneyglobalventures.com/wentworth-institute-of-technology-library-and-technology-sandbox) — `en`, 53 tokens, 0 env hits
4. [https://carneyglobalventures.com/philanthropy/youth-services](https://carneyglobalventures.com/philanthropy/youth-services) — `en`, 280 tokens, 0 env hits
5. [https://carneyglobalventures.com/philanthropy](https://carneyglobalventures.com/philanthropy) — `en`, 148 tokens, 0 env hits
6. [https://carneyglobalventures.com/episcopal-church-of-the-holy-spirit-in-mattapan-massachusetts](https://carneyglobalventures.com/episcopal-church-of-the-holy-spirit-in-mattapan-massachusetts) — `en`, 172 tokens, 0 env hits
7. [https://carneyglobalventures.com/philanthropy/education](https://carneyglobalventures.com/philanthropy/education) — `en`, 429 tokens, 1 env hits — keywords: `solar`×1
8. [https://carneyglobalventures.com/philanthropy/healthcare](https://carneyglobalventures.com/philanthropy/healthcare) — `en`, 301 tokens, 0 env hits
9. [https://carneyglobalventures.com/wolmers-school-scholarships-and-auditorium](https://carneyglobalventures.com/wolmers-school-scholarships-and-auditorium) — `en`, 230 tokens, 0 env hits
10. [https://carneyglobalventures.com/alearn-silicon-valley-education-foundation](https://carneyglobalventures.com/alearn-silicon-valley-education-foundation) — `en`, 415 tokens, 0 env hits
11. [https://carneyglobalventures.com/investments](https://carneyglobalventures.com/investments) — `en`, 92 tokens, 0 env hits
12. [https://carneyglobalventures.com/philanthropy/community-support](https://carneyglobalventures.com/philanthropy/community-support) — `en`, 186 tokens, 0 env hits
13. [https://carneyglobalventures.com/info@carneyglobalventures.com](https://carneyglobalventures.com/info@carneyglobalventures.com) — `?`, 0 tokens, 0 env hits
14. [https://carneyglobalventures.com/news-events](https://carneyglobalventures.com/news-events) — `en`, 2,189 tokens, 0 env hits
15. [https://carneyglobalventures.com/lloyd-carney-ambassador-of-technology-special-investment-envoys-for-jamaica](https://carneyglobalventures.com/lloyd-carney-ambassador-of-technology-special-investment-envoys-for-jamaica) — `en`, 549 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1

## Env-word breakdown (matched, in original language)

- `solar` × 2
- `sustainable` × 2
- `environmentally` × 1
- `water` × 1
- `environment` × 1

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
