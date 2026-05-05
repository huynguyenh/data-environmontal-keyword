# Word Count Report: https://www.dormroomfund.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 7
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,875
- **env_word_count:** 14
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://dormroomfund.com/](https://dormroomfund.com/)

## Sources cited (pages crawled)

1. [https://dormroomfund.com/](https://dormroomfund.com/) — `en`, 805 tokens, 0 env hits
2. [https://dormroomfund.com/about](https://dormroomfund.com/about) — `en`, 924 tokens, 0 env hits
3. [https://dormroomfund.com/team](https://dormroomfund.com/team) — `en`, 839 tokens, 4 env hits — keywords: `energy`×1, `water`×1, `preserves`×1, `waterloo`×1
4. [https://dormroomfund.com/opportunities](https://dormroomfund.com/opportunities) — `en`, 372 tokens, 0 env hits
5. [https://dormroomfund.com/apply](https://dormroomfund.com/apply) — `en`, 1,049 tokens, 0 env hits
6. [https://dormroomfund.com/alumni](https://dormroomfund.com/alumni) — `en`, 3,037 tokens, 4 env hits — keywords: `energy`×2, `waterloo`×1, `watershed`×1
7. [https://dormroomfund.com/companies](https://dormroomfund.com/companies) — `en`, 849 tokens, 6 env hits — keywords: `energy`×3, `air`×1, `climate`×1, `watershed`×1
8. [https://dormroomfund.com/cdn-cgi/l/email-protection](https://dormroomfund.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
9. [https://dormroomfund.com/linkedin.com/in/AlexaSpagnola](https://dormroomfund.com/linkedin.com/in/AlexaSpagnola) — `?`, 0 tokens, 0 env hits
10. [https://dormroomfund.com/linkedin.com/in/anmnguyen, https:/www.linkedin.com/in/anmnguyen](https://dormroomfund.com/linkedin.com/in/anmnguyen, https:/www.linkedin.com/in/anmnguyen) — `?`, 0 tokens, 0 env hits
11. [https://dormroomfund.com/linkedin.com/in/janmaat](https://dormroomfund.com/linkedin.com/in/janmaat) — `?`, 0 tokens, 0 env hits
12. [https://dormroomfund.com/linkedin.com/in/claytonbryan](https://dormroomfund.com/linkedin.com/in/claytonbryan) — `?`, 0 tokens, 0 env hits
13. [https://dormroomfund.com/linkedin.com/in/lanjiang9](https://dormroomfund.com/linkedin.com/in/lanjiang9) — `?`, 0 tokens, 0 env hits
14. [https://dormroomfund.com/linkedin.com/in/petercrackthecode](https://dormroomfund.com/linkedin.com/in/petercrackthecode) — `?`, 0 tokens, 0 env hits
15. [https://dormroomfund.com/In stealth](https://dormroomfund.com/In stealth) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `waterloo` × 2
- `watershed` × 2
- `water` × 1
- `preserves` × 1
- `air` × 1
- `climate` × 1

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
