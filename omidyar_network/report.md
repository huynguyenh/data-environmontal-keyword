# Word Count Report: https://www.omidyar.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,561
- **env_word_count:** 23
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://omidyar.com/](https://omidyar.com/)

## Sources cited (pages crawled)

1. [https://omidyar.com/](https://omidyar.com/) — `en`, 142 tokens, 0 env hits
2. [https://omidyar.com/point-of-view/responsible-tech](https://omidyar.com/point-of-view/responsible-tech) — `en`, 7,752 tokens, 14 env hits — keywords: `environment`×5, `energy`×3, `climate`×2, `environments`×1, `sustainable`×1, `natural`×1, `eroding`×1
3. [https://omidyar.com/who-we-are/our-team/join-our-team](https://omidyar.com/who-we-are/our-team/join-our-team) — `en`, 414 tokens, 0 env hits
4. [https://omidyar.com/who-we-are/our-team](https://omidyar.com/who-we-are/our-team) — `en`, 151 tokens, 0 env hits
5. [https://omidyar.com/how-we-invest/our-approach](https://omidyar.com/how-we-invest/our-approach) — `en`, 269 tokens, 0 env hits
6. [https://omidyar.com/who-we-are](https://omidyar.com/who-we-are) — `en`, 582 tokens, 0 env hits
7. [https://omidyar.com/frequently-asked-questions](https://omidyar.com/frequently-asked-questions) — `en`, 1,798 tokens, 7 env hits — keywords: `environment`×2, `climate`×2, `sustainable`×1, `energy`×1, `environmental`×1
8. [https://omidyar.com/how-we-invest](https://omidyar.com/how-we-invest) — `en`, 385 tokens, 0 env hits
9. [https://omidyar.com/update/omidyar-network-appoints-michele-l-jawando-ceo](https://omidyar.com/update/omidyar-network-appoints-michele-l-jawando-ceo) — `en`, 797 tokens, 0 env hits
10. [https://omidyar.com/our-policies](https://omidyar.com/our-policies) — `en`, 405 tokens, 1 env hits — keywords: `environments`×1
11. [https://omidyar.com/priority/the-culture-of-tech](https://omidyar.com/priority/the-culture-of-tech) — `en`, 681 tokens, 0 env hits
12. [https://omidyar.com/point-of-view/bending-generative-ais-trajectory-toward-a-responsible-technology-future](https://omidyar.com/point-of-view/bending-generative-ais-trajectory-toward-a-responsible-technology-future) — `en`, 1,304 tokens, 1 env hits — keywords: `climate`×1
13. [https://omidyar.com/priority/business-of-tech?source=home-page](https://omidyar.com/priority/business-of-tech?source=home-page) — `en`, 1,060 tokens, 0 env hits
14. [https://omidyar.com/priority/culture-of-tech?source=home-page](https://omidyar.com/priority/culture-of-tech?source=home-page) — `en`, 681 tokens, 0 env hits
15. [https://omidyar.com/priority/governance-of-tech?source=home-page](https://omidyar.com/priority/governance-of-tech?source=home-page) — `en`, 1,140 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `climate` × 5
- `energy` × 4
- `environments` × 2
- `sustainable` × 2
- `natural` × 1
- `eroding` × 1
- `environmental` × 1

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
