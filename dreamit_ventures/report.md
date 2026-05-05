# Word Count Report: https://www.dreamit.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,188
- **env_word_count:** 15
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://dreamit.com/](https://dreamit.com/)

## Sources cited (pages crawled)

1. [https://dreamit.com/](https://dreamit.com/) — `en`, 199 tokens, 0 env hits
2. [https://dreamit.com/eventscalendar/2019/6/13/tech-nyc-transform-the-built-environment](https://dreamit.com/eventscalendar/2019/6/13/tech-nyc-transform-the-built-environment) — `en`, 81 tokens, 2 env hits — keywords: `environment`×2
3. [https://dreamit.com/journal/2025/1/17/best-practices-for-securing-ot-environments-the-power-of-network-segmentation](https://dreamit.com/journal/2025/1/17/best-practices-for-securing-ot-environments-the-power-of-network-segmentation) — `en`, 655 tokens, 2 env hits — keywords: `environments`×2
4. [https://dreamit.com/journal/2020/12/4/jason-calacanis-answers-the-top-5-questions-he-gets-about-angel-investing](https://dreamit.com/journal/2020/12/4/jason-calacanis-answers-the-top-5-questions-he-gets-about-angel-investing) — `en`, 1,018 tokens, 0 env hits
5. [https://dreamit.com/journal/2020/10/29/healthcare-cio-survey-reveals-how-covid-19-is-impacting-startup-collaboration](https://dreamit.com/journal/2020/10/29/healthcare-cio-survey-reveals-how-covid-19-is-impacting-startup-collaboration) — `en`, 373 tokens, 0 env hits
6. [https://dreamit.com/journal/2018/1/30/the-venture-funds-investing-in-the-built-environment](https://dreamit.com/journal/2018/1/30/the-venture-funds-investing-in-the-built-environment) — `en`, 255 tokens, 7 env hits — keywords: `environment`×6, `natural`×1
7. [https://dreamit.com/journal/2017/6/15/how-urban-tech-startups-will-impact-commercial-real-estate-in-2017-and-beyond](https://dreamit.com/journal/2017/6/15/how-urban-tech-startups-will-impact-commercial-real-estate-in-2017-and-beyond) — `en`, 1,702 tokens, 3 env hits — keywords: `environment`×1, `water`×1, `solar`×1
8. [https://dreamit.com/journal/2017/3/2/two-dreamit-startups-recognized-by-impact-pediatric-health](https://dreamit.com/journal/2017/3/2/two-dreamit-startups-recognized-by-impact-pediatric-health) — `en`, 841 tokens, 1 env hits — keywords: `waterproof`×1
9. [https://dreamit.com/tell-us-about-your-startup](https://dreamit.com/tell-us-about-your-startup) — `en`, 36 tokens, 0 env hits
10. [https://dreamit.com/about-dreamit](https://dreamit.com/about-dreamit) — `en`, 112 tokens, 0 env hits
11. [https://dreamit.com/eventscalendar/2019/6/13/tech-nyc-transform-the-built-environment?format=ical](https://dreamit.com/eventscalendar/2019/6/13/tech-nyc-transform-the-built-environment?format=ical) — `?`, 0 tokens, 0 env hits
12. [https://dreamit.com/newsletter](https://dreamit.com/newsletter) — `en`, 30 tokens, 0 env hits
13. [https://dreamit.com/securetech](https://dreamit.com/securetech) — `en`, 462 tokens, 0 env hits
14. [https://dreamit.com/investors](https://dreamit.com/investors) — `en`, 19 tokens, 0 env hits
15. [https://dreamit.com/team](https://dreamit.com/team) — `en`, 2,405 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 9
- `environments` × 2
- `natural` × 1
- `water` × 1
- `solar` × 1
- `waterproof` × 1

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
