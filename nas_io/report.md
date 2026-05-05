# Word Count Report: https://www.nas.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, es, pt, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,698
- **env_word_count:** 7
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://nas.com/](https://nas.com/)
- `es` → [https://nas.com/es-mx/](https://nas.com/es-mx/)
- `pt` → [https://nas.com/pt-br/](https://nas.com/pt-br/)
- `ja` → [https://nas.com/ja/](https://nas.com/ja/)

## Sources cited (pages crawled)

1. [https://nas.com/](https://nas.com/) — `en`, 1,598 tokens, 0 env hits
2. [https://nas.com/about-us](https://nas.com/about-us) — `en`, 1,783 tokens, 0 env hits
3. [https://nas.com/directors/digital-files/tanzania-permaculture-blueprint-sustainable-farmin](https://nas.com/directors/digital-files/tanzania-permaculture-blueprint-sustainable-farmin) — `en`, 143 tokens, 7 env hits — keywords: `sustainable`×3, `conserve`×1, `water`×1, `climate`×1, `environments`×1
4. [https://nas.com/thehumanists/challenges/5-day-writing-for-impact-challenge](https://nas.com/thehumanists/challenges/5-day-writing-for-impact-challenge) — `en`, 87 tokens, 0 env hits
5. [https://nas.com/comunidad-avisos-innova/courses/masterclass-vip-de-la-productividad-al-impacto-gra](https://nas.com/comunidad-avisos-innova/courses/masterclass-vip-de-la-productividad-al-impacto-gra) — `en`, 65 tokens, 0 env hits
6. [https://nas.com/familinguacenter/forms/questions-about-raising-bilingual-kids](https://nas.com/familinguacenter/forms/questions-about-raising-bilingual-kids) — `en`, 135 tokens, 0 env hits
7. [https://nas.com/universidad/challenges/empleo-impacto](https://nas.com/universidad/challenges/empleo-impacto) — `es`, 1,691 tokens, 0 env hits
8. [https://nas.com/proyecta-ciencia/events/taller-de-liderazgo-cientifico-con-impacto](https://nas.com/proyecta-ciencia/events/taller-de-liderazgo-cientifico-con-impacto) — `es`, 738 tokens, 0 env hits
9. [https://nas.com/proyecta-ciencia/events/tecnolog-a-ada-ptativa-con-impacto-social](https://nas.com/proyecta-ciencia/events/tecnolog-a-ada-ptativa-con-impacto-social) — `en`, 135 tokens, 0 env hits
10. [https://nas.com/impact-cv-premium](https://nas.com/impact-cv-premium) — `en`, 44 tokens, 0 env hits
11. [https://nas.com/impact-cv-premium/digital-files/keon](https://nas.com/impact-cv-premium/digital-files/keon) — `en`, 57 tokens, 0 env hits
12. [https://nas.com/impact-cv-premium/digital-files/ybtl](https://nas.com/impact-cv-premium/digital-files/ybtl) — `en`, 61 tokens, 0 env hits
13. [https://nas.com/impact-cv-premium/digital-files/utje](https://nas.com/impact-cv-premium/digital-files/utje) — `en`, 51 tokens, 0 env hits
14. [https://nas.com/impact-cv-premium/digital-files/elhj](https://nas.com/impact-cv-premium/digital-files/elhj) — `en`, 55 tokens, 0 env hits
15. [https://nas.com/impact-cv-premium/digital-files/bxte](https://nas.com/impact-cv-premium/digital-files/bxte) — `en`, 55 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `conserve` × 1
- `water` × 1
- `climate` × 1
- `environments` × 1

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
