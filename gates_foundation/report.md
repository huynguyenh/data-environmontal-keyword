# Word Count Report: https://www.gatesfoundation.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,940
- **env_word_count:** 16
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://gatesfoundation.org/](https://gatesfoundation.org/)

## Sources cited (pages crawled)

1. [https://gatesfoundation.org/](https://gatesfoundation.org/) — `en`, 1,048 tokens, 2 env hits — keywords: `climate`×2
2. [https://gatesfoundation.org/about/how-we-work](https://gatesfoundation.org/about/how-we-work) — `en`, 1,618 tokens, 0 env hits
3. [https://gatesfoundation.org/about/our-role](https://gatesfoundation.org/about/our-role) — `en`, 646 tokens, 3 env hits — keywords: `waterless`×1, `waste`×1, `water`×1
4. [https://gatesfoundation.org/about/our-story](https://gatesfoundation.org/about/our-story) — `en`, 3,267 tokens, 8 env hits — keywords: `climate`×3, `sustainable`×3, `energy`×1, `water`×1
5. [https://gatesfoundation.org/about](https://gatesfoundation.org/about) — `en`, 709 tokens, 0 env hits
6. [https://gatesfoundation.org/about/our-funding](https://gatesfoundation.org/about/our-funding) — `en`, 860 tokens, 0 env hits
7. [https://gatesfoundation.org/about/foundation-fact-sheet](https://gatesfoundation.org/about/foundation-fact-sheet) — `en`, 1,208 tokens, 1 env hits — keywords: `water`×1
8. [https://gatesfoundation.org/about/foundation-faq](https://gatesfoundation.org/about/foundation-faq) — `en`, 1,938 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://gatesfoundation.org/about/how-we-work/our-commitment-to-grantees](https://gatesfoundation.org/about/how-we-work/our-commitment-to-grantees) — `en`, 315 tokens, 0 env hits
10. [https://gatesfoundation.org/about/how-we-work/grant-opportunities](https://gatesfoundation.org/about/how-we-work/grant-opportunities) — `en`, 61 tokens, 0 env hits
11. [https://gatesfoundation.org/about/how-we-work/grant-applicant-faq](https://gatesfoundation.org/about/how-we-work/grant-applicant-faq) — `en`, 307 tokens, 0 env hits
12. [https://gatesfoundation.org/about/how-we-work/what-we-do-not-fund](https://gatesfoundation.org/about/how-we-work/what-we-do-not-fund) — `en`, 860 tokens, 0 env hits
13. [https://gatesfoundation.org/about/how-we-work/strategic-investments](https://gatesfoundation.org/about/how-we-work/strategic-investments) — `en`, 64 tokens, 0 env hits
14. [https://gatesfoundation.org/about/leadership](https://gatesfoundation.org/about/leadership) — `en`, 950 tokens, 1 env hits — keywords: `water`×1
15. [https://gatesfoundation.org/about/leadership/ami-juel](https://gatesfoundation.org/about/leadership/ami-juel) — `en`, 89 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 5
- `water` × 4
- `sustainable` × 4
- `waterless` × 1
- `waste` × 1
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
