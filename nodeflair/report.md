# Word Count Report: https://www.nodeflair.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** en, vn, id (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,008
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://nodeflair.com/](https://nodeflair.com/)
- `vn` → [https://nodeflair.com/](https://nodeflair.com/)
- `id` → [https://nodeflair.com/](https://nodeflair.com/)

## Sources cited (pages crawled)

1. [https://nodeflair.com/](https://nodeflair.com/) — `vi`, 682 tokens, 0 env hits
2. [https://nodeflair.com/reviews?itm_medium=product_option_card_homepage&itm_source=nodeflair](https://nodeflair.com/reviews?itm_medium=product_option_card_homepage&itm_source=nodeflair) — `vi`, 388 tokens, 0 env hits
3. [https://nodeflair.com/interviews?itm_medium=product_option_card_homepage&itm_source=nodeflair](https://nodeflair.com/interviews?itm_medium=product_option_card_homepage&itm_source=nodeflair) — `vi`, 387 tokens, 0 env hits
4. [https://nodeflair.com/salaries?countries%5B%5D=Vietnam&itm_medium=product_option_card_homepage&itm_source=nodeflair](https://nodeflair.com/salaries?countries%5B%5D=Vietnam&itm_medium=product_option_card_homepage&itm_source=nodeflair) — `vi`, 394 tokens, 0 env hits
5. [https://nodeflair.com/vn/blog?itm_medium=product_option_card_homepage&itm_source=nodeflair](https://nodeflair.com/vn/blog?itm_medium=product_option_card_homepage&itm_source=nodeflair) — `en`, 339 tokens, 0 env hits
6. [https://nodeflair.com/companies?countries%5B%5D=Vietnam&itm_medium=product_option_card_homepage&itm_source=nodeflair](https://nodeflair.com/companies?countries%5B%5D=Vietnam&itm_medium=product_option_card_homepage&itm_source=nodeflair) — `vi`, 349 tokens, 0 env hits
7. [https://nodeflair.com/salaries/addsalary?itm_campaign=footer_contribute&itm_medium=button&itm_source=nodeflair](https://nodeflair.com/salaries/addsalary?itm_campaign=footer_contribute&itm_medium=button&itm_source=nodeflair) — `vi`, 227 tokens, 0 env hits
8. [https://nodeflair.com/companies?countries%5B%5D=Vietnam&itm_medium=link_at_footer&itm_source=nodeflair](https://nodeflair.com/companies?countries%5B%5D=Vietnam&itm_medium=link_at_footer&itm_source=nodeflair) — `vi`, 349 tokens, 0 env hits
9. [https://nodeflair.com/salaries?countries%5B%5D=Vietnam&itm_medium=link_at_footer&itm_source=nodeflair](https://nodeflair.com/salaries?countries%5B%5D=Vietnam&itm_medium=link_at_footer&itm_source=nodeflair) — `vi`, 394 tokens, 0 env hits
10. [https://nodeflair.com/interviews/software-engineer-interviews](https://nodeflair.com/interviews/software-engineer-interviews) — `vi`, 390 tokens, 0 env hits
11. [https://nodeflair.com/interviews/shopee-interviews](https://nodeflair.com/interviews/shopee-interviews) — `vi`, 390 tokens, 0 env hits
12. [https://nodeflair.com/salaries/vietnam-cybersecurity-engineer-salary](https://nodeflair.com/salaries/vietnam-cybersecurity-engineer-salary) — `mixed`, 1,301 tokens, 1 env hits — keywords: `energy`×1
13. [https://nodeflair.com/press](https://nodeflair.com/press) — `en`, 365 tokens, 0 env hits
14. [https://nodeflair.com/employers/remote-hiring](https://nodeflair.com/employers/remote-hiring) — `en`, 663 tokens, 0 env hits
15. [https://nodeflair.com/interviews/backend-developer-interviews](https://nodeflair.com/interviews/backend-developer-interviews) — `vi`, 390 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 1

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
