# Word Count Report: https://www.son-tech.vn

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,145
- **env_word_count:** 8
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://son-tech.vn/](https://son-tech.vn/)
- `vi` → [https://son-tech.vn/vi/](https://son-tech.vn/vi/)

## Sources cited (pages crawled)

1. [https://son-tech.vn/](https://son-tech.vn/) — `en`, 684 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://son-tech.vn/why-2020-is-the-year-for-tech-startups-in-vietnam](https://son-tech.vn/why-2020-is-the-year-for-tech-startups-in-vietnam) — `en`, 932 tokens, 0 env hits
3. [https://son-tech.vn/10-reasons-vietnam-can-be-the-next-silicon-valley](https://son-tech.vn/10-reasons-vietnam-can-be-the-next-silicon-valley) — `en`, 826 tokens, 1 env hits — keywords: `environment`×1
4. [https://son-tech.vn/investment/ai-education](https://son-tech.vn/investment/ai-education) — `en`, 99 tokens, 0 env hits
5. [https://son-tech.vn/investment/ramani](https://son-tech.vn/investment/ramani) — `en`, 138 tokens, 0 env hits
6. [https://son-tech.vn/investment/surf](https://son-tech.vn/investment/surf) — `en`, 174 tokens, 0 env hits
7. [https://son-tech.vn/why-2020-is-the-year-for-tech-startups-in-vietnam-2](https://son-tech.vn/why-2020-is-the-year-for-tech-startups-in-vietnam-2) — `en`, 353 tokens, 0 env hits
8. [https://son-tech.vn/investment/tep-bac](https://son-tech.vn/investment/tep-bac) — `en`, 166 tokens, 2 env hits — keywords: `sustainable`×2
9. [https://son-tech.vn/investment](https://son-tech.vn/investment) — `en`, 574 tokens, 2 env hits — keywords: `climate`×1, `sustainability`×1
10. [https://son-tech.vn/investment/hello-clever](https://son-tech.vn/investment/hello-clever) — `en`, 155 tokens, 0 env hits
11. [https://son-tech.vn/team](https://son-tech.vn/team) — `en`, 184 tokens, 0 env hits
12. [https://son-tech.vn/an-entrepreneurs-guide-to-vietnams-startup-scene-2](https://son-tech.vn/an-entrepreneurs-guide-to-vietnams-startup-scene-2) — `en`, 973 tokens, 0 env hits
13. [https://son-tech.vn/copyright](https://son-tech.vn/copyright) — `en`, 15 tokens, 0 env hits
14. [https://son-tech.vn/vi](https://son-tech.vn/vi) — `vi`, 595 tokens, 2 env hits — keywords: `bền vững`×2
15. [https://son-tech.vn/an-entrepreneurs-guide-to-vietnams-startup-scene](https://son-tech.vn/an-entrepreneurs-guide-to-vietnams-startup-scene) — `en`, 1,277 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `bền vững` × 2
- `environment` × 1
- `climate` × 1
- `sustainability` × 1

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
