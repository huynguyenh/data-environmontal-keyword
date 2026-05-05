# Word Count Report: https://www.dunamupartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 17,019
- **env_word_count:** 31
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `ko` → [https://dunamupartners.com/](https://dunamupartners.com/)

## Sources cited (pages crawled)

1. [https://dunamupartners.com/](https://dunamupartners.com/) — `mixed`, 408 tokens, 1 env hits — keywords: `air`×1
2. [https://dunamupartners.com/?lang=eng](https://dunamupartners.com/?lang=eng) — `en`, 815 tokens, 2 env hits — keywords: `air`×1, `waters`×1
3. [https://dunamupartners.com/companies/all](https://dunamupartners.com/companies/all) — `ko`, 1,210 tokens, 1 env hits — keywords: `air`×1
4. [https://dunamupartners.com/companies](https://dunamupartners.com/companies) — `ko`, 1,210 tokens, 1 env hits — keywords: `air`×1
5. [https://dunamupartners.com/?lang=kor](https://dunamupartners.com/?lang=kor) — `mixed`, 408 tokens, 1 env hits — keywords: `air`×1
6. [https://dunamupartners.com/team](https://dunamupartners.com/team) — `ko`, 111 tokens, 0 env hits
7. [https://dunamupartners.com/media](https://dunamupartners.com/media) — `ko`, 86 tokens, 0 env hits
8. [https://dunamupartners.com/companies?lang=kor](https://dunamupartners.com/companies?lang=kor) — `ko`, 1,210 tokens, 1 env hits — keywords: `air`×1
9. [https://dunamupartners.com/companies?lang=eng](https://dunamupartners.com/companies?lang=eng) — `en`, 6,291 tokens, 18 env hits — keywords: `air`×5, `environment`×4, `natural`×3, `environmental`×1, `sustainability`×1, `carbon`×1, `emissions`×1, `sustainable`×1, `energy`×1
10. [https://dunamupartners.com/companies/blockchain](https://dunamupartners.com/companies/blockchain) — `ko`, 1,210 tokens, 1 env hits — keywords: `air`×1
11. [https://dunamupartners.com/companies/fintech](https://dunamupartners.com/companies/fintech) — `ko`, 1,210 tokens, 1 env hits — keywords: `air`×1
12. [https://dunamupartners.com/companies/data_ai_contents](https://dunamupartners.com/companies/data_ai_contents) — `ko`, 1,210 tokens, 1 env hits — keywords: `air`×1
13. [https://dunamupartners.com/team?lang=kor](https://dunamupartners.com/team?lang=kor) — `ko`, 111 tokens, 0 env hits
14. [https://dunamupartners.com/team?lang=eng](https://dunamupartners.com/team?lang=eng) — `en`, 1,443 tokens, 3 env hits — keywords: `environment`×1, `sustainable`×1, `climate`×1
15. [https://dunamupartners.com/media?lang=kor](https://dunamupartners.com/media?lang=kor) — `ko`, 86 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 14
- `environment` × 5
- `natural` × 3
- `sustainable` × 2
- `waters` × 1
- `environmental` × 1
- `sustainability` × 1
- `carbon` × 1
- `emissions` × 1
- `energy` × 1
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
