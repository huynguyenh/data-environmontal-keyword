# Word Count Report: https://www.axcynsis.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,380
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://axcynsis.com/](https://axcynsis.com/)

## Sources cited (pages crawled)

1. [https://axcynsis.com/](https://axcynsis.com/) — `en`, 83 tokens, 0 env hits
2. [https://axcynsis.com/aboutus](https://axcynsis.com/aboutus) — `en`, 1,395 tokens, 0 env hits
3. [https://axcynsis.com/technology](https://axcynsis.com/technology) — `en`, 238 tokens, 0 env hits
4. [https://axcynsis.com/clinical-trials/expanded-access-policy](https://axcynsis.com/clinical-trials/expanded-access-policy) — `en`, 541 tokens, 0 env hits
5. [https://axcynsis.com/pipeline](https://axcynsis.com/pipeline) — `en`, 486 tokens, 1 env hits — keywords: `toxicity`×1
6. [https://axcynsis.com/news-media](https://axcynsis.com/news-media) — `en`, 927 tokens, 0 env hits
7. [https://axcynsis.com/clinical-trials](https://axcynsis.com/clinical-trials) — `en`, 539 tokens, 0 env hits
8. [https://axcynsis.com/join-us](https://axcynsis.com/join-us) — `en`, 164 tokens, 0 env hits
9. [https://axcynsis.com/axcynsis-therapeutics-wins-best-antibody-conjugate-therapy-development-company-2023](https://axcynsis.com/axcynsis-therapeutics-wins-best-antibody-conjugate-therapy-development-company-2023) — `en`, 231 tokens, 0 env hits
10. [https://axcynsis.com/lorem-ipsum-dolor-sit-amet-consectetuer-adipiscing-elit](https://axcynsis.com/lorem-ipsum-dolor-sit-amet-consectetuer-adipiscing-elit) — `en`, 95 tokens, 0 env hits
11. [https://axcynsis.com/lorem-ipsum-dolor-sit-amet-consectetuer-adipiscing-elit-2](https://axcynsis.com/lorem-ipsum-dolor-sit-amet-consectetuer-adipiscing-elit-2) — `en`, 101 tokens, 0 env hits
12. [https://axcynsis.com/tetris-therapeutics-raises-us15-million-in-seed-funding-to-revolutionize-targeted-cancer-treatments](https://axcynsis.com/tetris-therapeutics-raises-us15-million-in-seed-funding-to-revolutionize-targeted-cancer-treatments) — `en`, 671 tokens, 0 env hits
13. [https://axcynsis.com/tetris-therapeutics-announces-name-change-to-axcynsis-therapeutics](https://axcynsis.com/tetris-therapeutics-announces-name-change-to-axcynsis-therapeutics) — `en`, 305 tokens, 0 env hits
14. [https://axcynsis.com/official-opening-of-axcynsis-therapeutics-office-and-research-facility-in-singapore](https://axcynsis.com/official-opening-of-axcynsis-therapeutics-office-and-research-facility-in-singapore) — `en`, 292 tokens, 0 env hits
15. [https://axcynsis.com/axcynsis-therapeutics-selected-as-2022-top-50-health-tech-startups-in-southeast-asia](https://axcynsis.com/axcynsis-therapeutics-selected-as-2022-top-50-health-tech-startups-in-southeast-asia) — `en`, 312 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `toxicity` × 1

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
