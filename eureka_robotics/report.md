# Word Count Report: https://eurekarobotics.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,435
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://eurekarobotics.com/](https://eurekarobotics.com/)
- `ja` → [https://eurekarobotics.com/ja](https://eurekarobotics.com/ja)

## Sources cited (pages crawled)

1. [https://eurekarobotics.com/](https://eurekarobotics.com/) — `en`, 553 tokens, 0 env hits
2. [https://eurekarobotics.com/about-us](https://eurekarobotics.com/about-us) — `en`, 173 tokens, 0 env hits
3. [https://eurekarobotics.com/ja/about-us](https://eurekarobotics.com/ja/about-us) — `ja`, 19 tokens, 0 env hits
4. [https://eurekarobotics.com/vision-based-3d-bin-picking](https://eurekarobotics.com/vision-based-3d-bin-picking) — `en`, 1,078 tokens, 0 env hits
5. [https://eurekarobotics.com/eureka-3d-vision-software](https://eurekarobotics.com/eureka-3d-vision-software) — `en`, 317 tokens, 0 env hits
6. [https://eurekarobotics.com/technical-support](https://eurekarobotics.com/technical-support) — `en`, 43 tokens, 0 env hits
7. [https://eurekarobotics.com/download-asset](https://eurekarobotics.com/download-asset) — `en`, 75 tokens, 0 env hits
8. [https://eurekarobotics.com/eureka-controller](https://eurekarobotics.com/eureka-controller) — `en`, 519 tokens, 0 env hits
9. [https://eurekarobotics.com/sorting](https://eurekarobotics.com/sorting) — `en`, 374 tokens, 0 env hits
10. [https://eurekarobotics.com/user-manuals](https://eurekarobotics.com/user-manuals) — `en`, 86 tokens, 0 env hits
11. [https://eurekarobotics.com/media](https://eurekarobotics.com/media) — `en`, 414 tokens, 0 env hits
12. [https://eurekarobotics.com/blog](https://eurekarobotics.com/blog) — `en`, 190 tokens, 0 env hits
13. [https://eurekarobotics.com/assembly](https://eurekarobotics.com/assembly) — `en`, 368 tokens, 0 env hits
14. [https://eurekarobotics.com/resources?category_equal=Announcements](https://eurekarobotics.com/resources?category_equal=Announcements) — `en`, 113 tokens, 0 env hits
15. [https://eurekarobotics.com/resources?category_equal=Article](https://eurekarobotics.com/resources?category_equal=Article) — `en`, 113 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
