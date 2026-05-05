# Word Count Report: https://www.lifull.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja, en (primary: `ja`)
- **translated:** 0
- **total_word_count:** 1,639
- **env_word_count:** 1
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `ja` → [https://lifull.com/](https://lifull.com/)
- `en` → [https://lifull.com/en/](https://lifull.com/en/)

## Sources cited (pages crawled)

1. [https://lifull.com/](https://lifull.com/) — `ja`, 94 tokens, 0 env hits
2. [https://lifull.com/sustainability/management/basics](https://lifull.com/sustainability/management/basics) — `ja`, 16 tokens, 0 env hits
3. [https://lifull.com/sustainability/environment](https://lifull.com/sustainability/environment) — `ja`, 125 tokens, 0 env hits
4. [https://lifull.com/sustainability/management/materiality](https://lifull.com/sustainability/management/materiality) — `ja`, 702 tokens, 1 env hits — keywords: `carbon`×1
5. [https://lifull.com/company/about](https://lifull.com/company/about) — `ja`, 37 tokens, 0 env hits
6. [https://lifull.com/sustainability/governance](https://lifull.com/sustainability/governance) — `ja`, 271 tokens, 0 env hits
7. [https://lifull.com/sustainability/management/stakeholder-engagement](https://lifull.com/sustainability/management/stakeholder-engagement) — `ja`, 31 tokens, 0 env hits
8. [https://lifull.com/sustainability/local-community](https://lifull.com/sustainability/local-community) — `ja`, 80 tokens, 0 env hits
9. [https://lifull.com/sustainability](https://lifull.com/sustainability) — `ja`, 11 tokens, 0 env hits
10. [https://lifull.com/sustainability/safety](https://lifull.com/sustainability/safety) — `ja`, 26 tokens, 0 env hits
11. [https://lifull.com/sustainability/people](https://lifull.com/sustainability/people) — `ja`, 51 tokens, 0 env hits
12. [https://lifull.com/sustainability/humanrights](https://lifull.com/sustainability/humanrights) — `ja`, 43 tokens, 0 env hits
13. [https://lifull.com/sustainability/technology](https://lifull.com/sustainability/technology) — `ja`, 87 tokens, 0 env hits
14. [https://lifull.com/sustainability/esgdata](https://lifull.com/sustainability/esgdata) — `ja`, 18 tokens, 0 env hits
15. [https://lifull.com/sustainability/compliance](https://lifull.com/sustainability/compliance) — `ja`, 47 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 1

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
