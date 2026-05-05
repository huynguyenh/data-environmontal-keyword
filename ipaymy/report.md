# Word Count Report: https://www.ipaymy.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,074
- **env_word_count:** 7
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://ipaymy.com/](https://ipaymy.com/)

## Sources cited (pages crawled)

1. [https://ipaymy.com/](https://ipaymy.com/) — `en`, 644 tokens, 0 env hits
2. [https://ipaymy.com/about-us](https://ipaymy.com/about-us) — `en`, 701 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://ipaymy.com/my/about-us](https://ipaymy.com/my/about-us) — `en`, 705 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://ipaymy.com/hk/about-us](https://ipaymy.com/hk/about-us) — `en`, 705 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://ipaymy.com/aus/about-us](https://ipaymy.com/aus/about-us) — `en`, 705 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://ipaymy.com/aus/home](https://ipaymy.com/aus/home) — `en`, 642 tokens, 0 env hits
7. [https://ipaymy.com/rewards-calculator](https://ipaymy.com/rewards-calculator) — `en`, 420 tokens, 2 env hits — keywords: `air`×2
8. [https://ipaymy.com/personal](https://ipaymy.com/personal) — `en`, 1,183 tokens, 0 env hits
9. [https://ipaymy.com/media-centre](https://ipaymy.com/media-centre) — `en`, 604 tokens, 0 env hits
10. [https://ipaymy.com/my/home](https://ipaymy.com/my/home) — `en`, 639 tokens, 0 env hits
11. [https://ipaymy.com/business-payments](https://ipaymy.com/business-payments) — `en`, 912 tokens, 0 env hits
12. [https://ipaymy.com/hk/home](https://ipaymy.com/hk/home) — `en`, 685 tokens, 1 env hits — keywords: `preserve`×1
13. [https://ipaymy.com/referral-programme](https://ipaymy.com/referral-programme) — `en`, 942 tokens, 0 env hits
14. [https://ipaymy.com/sme-fetch](https://ipaymy.com/sme-fetch) — `en`, 966 tokens, 0 env hits
15. [https://ipaymy.com/enterprise](https://ipaymy.com/enterprise) — `en`, 621 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `air` × 2
- `preserve` × 1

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
