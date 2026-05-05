# Word Count Report: https://www.bosch-business-innovations.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,305
- **env_word_count:** 20
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://bosch-business-innovations.com/](https://bosch-business-innovations.com/)

## Sources cited (pages crawled)

1. [https://bosch-business-innovations.com/](https://bosch-business-innovations.com/) — `en`, 242 tokens, 0 env hits
2. [https://bosch-business-innovations.com/about](https://bosch-business-innovations.com/about) — `en`, 498 tokens, 2 env hits — keywords: `environments`×2
3. [https://bosch-business-innovations.com/portfolio](https://bosch-business-innovations.com/portfolio) — `en`, 473 tokens, 4 env hits — keywords: `sustainable`×2, `recycled`×1, `waste-free`×1
4. [https://bosch-business-innovations.com/stories](https://bosch-business-innovations.com/stories) — `en`, 81 tokens, 0 env hits
5. [https://bosch-business-innovations.com/corporate-information?prevent-auto-open-privacy-settings=1](https://bosch-business-innovations.com/corporate-information?prevent-auto-open-privacy-settings=1) — `en`, 103 tokens, 0 env hits
6. [https://bosch-business-innovations.com/stories/200-million-euro-investment-for-deep-tech-startups](https://bosch-business-innovations.com/stories/200-million-euro-investment-for-deep-tech-startups) — `en`, 183 tokens, 1 env hits — keywords: `carbon`×1
7. [https://bosch-business-innovations.com/data-protection-policy?prevent-auto-open-privacy-settings=1](https://bosch-business-innovations.com/data-protection-policy?prevent-auto-open-privacy-settings=1) — `en`, 4,388 tokens, 1 env hits — keywords: `natural`×1
8. [https://bosch-business-innovations.com/meet-our-teams-at-hannover-messe](https://bosch-business-innovations.com/meet-our-teams-at-hannover-messe) — `en`, 431 tokens, 3 env hits — keywords: `energy`×2, `sustainable`×1
9. [https://bosch-business-innovations.com/build-with-us](https://bosch-business-innovations.com/build-with-us) — `en`, 865 tokens, 6 env hits — keywords: `carbon`×3, `environments`×2, `emissions`×1
10. [https://bosch-business-innovations.com/meet-us-at-deep-tech-momentum](https://bosch-business-innovations.com/meet-us-at-deep-tech-momentum) — `en`, 155 tokens, 0 env hits
11. [https://bosch-business-innovations.com/stories/exit-story-bosch-intelligent-solutions-for-rentals](https://bosch-business-innovations.com/stories/exit-story-bosch-intelligent-solutions-for-rentals) — `en`, 675 tokens, 0 env hits
12. [https://bosch-business-innovations.com/stories/headshot-of-albert-pescheck-bosch-digital-twin-industries-bdti](https://bosch-business-innovations.com/stories/headshot-of-albert-pescheck-bosch-digital-twin-industries-bdti) — `vi`, 3 tokens, 0 env hits
13. [https://bosch-business-innovations.com/stories/1team1dream/how-to-lead-through-change](https://bosch-business-innovations.com/stories/1team1dream/how-to-lead-through-change) — `en`, 781 tokens, 0 env hits
14. [https://bosch-business-innovations.com/stories/award-winner-digital-twin-iapm](https://bosch-business-innovations.com/stories/award-winner-digital-twin-iapm) — `en`, 971 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
15. [https://bosch-business-innovations.com/stories/axel-deniz-appointed-as-new-ceo](https://bosch-business-innovations.com/stories/axel-deniz-appointed-as-new-ceo) — `en`, 456 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 4
- `carbon` × 4
- `sustainable` × 3
- `energy` × 2
- `sustainability` × 2
- `recycled` × 1
- `waste-free` × 1
- `natural` × 1
- `emissions` × 1
- `environment` × 1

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
