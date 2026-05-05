# Word Count Report: https://www.peakxv.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,777
- **env_word_count:** 11
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://peakxv.com/](https://peakxv.com/)

## Sources cited (pages crawled)

1. [https://peakxv.com/](https://peakxv.com/) — `en`, 167 tokens, 0 env hits
2. [https://peakxv.com/about-us](https://peakxv.com/about-us) — `en`, 415 tokens, 1 env hits — keywords: `preserving`×1
3. [https://peakxv.com/article/why-mission-meaning-matter-more-than-ever-in-the-post-covid-19-world](https://peakxv.com/article/why-mission-meaning-matter-more-than-ever-in-the-post-covid-19-world) — `en`, 1,201 tokens, 2 env hits — keywords: `water`×1, `environments`×1
4. [https://peakxv.com/article/sarvams-mission-to-build-a-upi-for-ai](https://peakxv.com/article/sarvams-mission-to-build-a-upi-for-ai) — `en`, 1,122 tokens, 0 env hits
5. [https://peakxv.com/article/what-my-time-at-amazon-taught-me-about-company-culture](https://peakxv.com/article/what-my-time-at-amazon-taught-me-about-company-culture) — `en`, 1,201 tokens, 0 env hits
6. [https://peakxv.com/article/meet-the-mission-driven-founders-of-sequoia-spark-02](https://peakxv.com/article/meet-the-mission-driven-founders-of-sequoia-spark-02) — `en`, 747 tokens, 2 env hits — keywords: `climate`×1, `carbon`×1
7. [https://peakxv.com/article/southeast-asian-saas-is-about-to-hit-prime-time](https://peakxv.com/article/southeast-asian-saas-is-about-to-hit-prime-time) — `en`, 1,113 tokens, 0 env hits
8. [https://peakxv.com/article/flobiz-small-business-big-ambition-big-impact](https://peakxv.com/article/flobiz-small-business-big-ambition-big-impact) — `en`, 683 tokens, 0 env hits
9. [https://peakxv.com/insights](https://peakxv.com/insights) — `en`, 308 tokens, 0 env hits
10. [https://peakxv.com/video/sequoia-capitals-pat-grady-on-building-enduring-companies-the-sequoia-values-and-ais-next-wave](https://peakxv.com/video/sequoia-capitals-pat-grady-on-building-enduring-companies-the-sequoia-values-and-ais-next-wave) — `en`, 233 tokens, 0 env hits
11. [https://peakxv.com/podcast/appier-creating-impact-with-ai-one-business-at-a-time](https://peakxv.com/podcast/appier-creating-impact-with-ai-one-business-at-a-time) — `en`, 6,288 tokens, 5 env hits — keywords: `energy`×2, `waste`×1, `environment`×1, `sustainable`×1
12. [https://peakxv.com/programs/spark](https://peakxv.com/programs/spark) — `en`, 568 tokens, 0 env hits
13. [https://peakxv.com/our-companies](https://peakxv.com/our-companies) — `en`, 760 tokens, 1 env hits — keywords: `natural`×1
14. [https://peakxv.com/we-believe](https://peakxv.com/we-believe) — `en`, 16 tokens, 0 env hits
15. [https://peakxv.com/newsroom](https://peakxv.com/newsroom) — `en`, 955 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `preserving` × 1
- `water` × 1
- `environments` × 1
- `climate` × 1
- `carbon` × 1
- `waste` × 1
- `environment` × 1
- `sustainable` × 1
- `natural` × 1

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
