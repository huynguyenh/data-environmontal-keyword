# Word Count Report: https://www.plugandplaytechcenter.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** tl
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 45
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://plugandplaytechcenter.com/](https://plugandplaytechcenter.com/)

## Sources cited (pages crawled)

1. [https://plugandplaytechcenter.com/](https://plugandplaytechcenter.com/) — `en`, 3 tokens, 0 env hits
2. [https://plugandplaytechcenter.com/venture-capital/investment-announcements/paxton-ai-on-a-mission-to-disrupt-the-legal-industry-and-empower-the-10X-lawyer](https://plugandplaytechcenter.com/venture-capital/investment-announcements/paxton-ai-on-a-mission-to-disrupt-the-legal-industry-and-empower-the-10X-lawyer) — `en`, 3 tokens, 0 env hits
3. [https://plugandplaytechcenter.com/venture-capital/investment-announcements/Sopht-Helping-Companies-Track-and-Reduce-Environmental-Impact-Across-IT,-Cloud,-and-User-Energy](https://plugandplaytechcenter.com/venture-capital/investment-announcements/Sopht-Helping-Companies-Track-and-Reduce-Environmental-Impact-Across-IT,-Cloud,-and-User-Energy) — `en`, 3 tokens, 0 env hits
4. [https://plugandplaytechcenter.com/venture-capital/investment-announcements/kubik-transforming-plastic-waste-into-sustainable-building-solutions](https://plugandplaytechcenter.com/venture-capital/investment-announcements/kubik-transforming-plastic-waste-into-sustainable-building-solutions) — `en`, 3 tokens, 0 env hits
5. [https://plugandplaytechcenter.com/industries/sustainability](https://plugandplaytechcenter.com/industries/sustainability) — `en`, 3 tokens, 0 env hits
6. [https://plugandplaytechcenter.com/about-us](https://plugandplaytechcenter.com/about-us) — `en`, 3 tokens, 0 env hits
7. [https://plugandplaytechcenter.com/about-us/pressroom/press-releases](https://plugandplaytechcenter.com/about-us/pressroom/press-releases) — `en`, 3 tokens, 0 env hits
8. [https://plugandplaytechcenter.com/about-us/work-with-us](https://plugandplaytechcenter.com/about-us/work-with-us) — `en`, 3 tokens, 0 env hits
9. [https://plugandplaytechcenter.com/about-us/our-history](https://plugandplaytechcenter.com/about-us/our-history) — `en`, 3 tokens, 0 env hits
10. [https://plugandplaytechcenter.com/about-us/our-team](https://plugandplaytechcenter.com/about-us/our-team) — `en`, 3 tokens, 0 env hits
11. [https://plugandplaytechcenter.com/about-us/pressroom](https://plugandplaytechcenter.com/about-us/pressroom) — `en`, 3 tokens, 0 env hits
12. [https://plugandplaytechcenter.com/about-us/awards-rankings](https://plugandplaytechcenter.com/about-us/awards-rankings) — `en`, 3 tokens, 0 env hits
13. [https://plugandplaytechcenter.com/venture-capital/all-about-venture-capital](https://plugandplaytechcenter.com/venture-capital/all-about-venture-capital) — `en`, 3 tokens, 0 env hits
14. [https://plugandplaytechcenter.com/about-us/all-about-us](https://plugandplaytechcenter.com/about-us/all-about-us) — `en`, 3 tokens, 0 env hits
15. [https://plugandplaytechcenter.com/innovation-services/all-about-innovation-services](https://plugandplaytechcenter.com/innovation-services/all-about-innovation-services) — `en`, 3 tokens, 0 env hits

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
