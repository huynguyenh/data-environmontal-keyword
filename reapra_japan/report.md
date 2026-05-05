# Word Count Report: https://jp.reapra.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 1,265
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Sources cited (pages crawled)

1. [https://jp.reapra.com/](https://jp.reapra.com/) — `ja`, 42 tokens, 0 env hits
2. [https://jp.reapra.com/reapra_mission](https://jp.reapra.com/reapra_mission) — `it`, 7 tokens, 0 env hits
3. [https://jp.reapra.com/investment](https://jp.reapra.com/investment) — `ja`, 165 tokens, 0 env hits
4. [https://jp.reapra.com/our-story](https://jp.reapra.com/our-story) — `ja`, 53 tokens, 0 env hits
5. [https://jp.reapra.com/research](https://jp.reapra.com/research) — `ja`, 78 tokens, 0 env hits
6. [https://jp.reapra.com/team](https://jp.reapra.com/team) — `ja`, 76 tokens, 0 env hits
7. [https://jp.reapra.com/news-komatsu](https://jp.reapra.com/news-komatsu) — `ja`, 83 tokens, 0 env hits
8. [https://jp.reapra.com/foodison](https://jp.reapra.com/foodison) — `ja`, 60 tokens, 0 env hits
9. [https://jp.reapra.com/%e6%8c%81%e7%b6%9a%e5%8f%af%e8%83%bd%e3%81%aa%e3%82%a6%e3%82%a7%e3%83%ab%e3%83%93%e3%83%bc%e3%82%a4%e3%83%b3%e3%82%b0%e3%82%92%e7%a0%94%e7%a9%b6%e3%81%99%e3%82%8b%e6%96%b0%e3%81%9f%e3%81%aa%e3%80%8c](https://jp.reapra.com/%e6%8c%81%e7%b6%9a%e5%8f%af%e8%83%bd%e3%81%aa%e3%82%a6%e3%82%a7%e3%83%ab%e3%83%93%e3%83%bc%e3%82%a4%e3%83%b3%e3%82%b0%e3%82%92%e7%a0%94%e7%a9%b6%e3%81%99%e3%82%8b%e6%96%b0%e3%81%9f%e3%81%aa%e3%80%8c) — `ja`, 83 tokens, 0 env hits
10. [https://jp.reapra.com/news-and-media](https://jp.reapra.com/news-and-media) — `ja`, 109 tokens, 0 env hits
11. [https://jp.reapra.com/our-strategy](https://jp.reapra.com/our-strategy) — `ja`, 36 tokens, 0 env hits
12. [https://jp.reapra.com/2021-2](https://jp.reapra.com/2021-2) — `ja`, 46 tokens, 0 env hits
13. [https://jp.reapra.com/reapra-bootcamp-lp](https://jp.reapra.com/reapra-bootcamp-lp) — `ja`, 204 tokens, 0 env hits
14. [https://jp.reapra.com/tarumizu](https://jp.reapra.com/tarumizu) — `ja`, 89 tokens, 0 env hits
15. [https://jp.reapra.com/igpi](https://jp.reapra.com/igpi) — `ja`, 134 tokens, 0 env hits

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
