# Word Count Report: https://www.palexy.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,711
- **env_word_count:** 8
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://www.palexy.com/](https://www.palexy.com/)
- `ja` → [https://www.palexy.com/ja](https://www.palexy.com/ja)

## Sources cited (pages crawled)

1. [https://palexy.com/](https://palexy.com/) — `en`, 2,293 tokens, 0 env hits
2. [https://palexy.com/post/shifting-demographics-in-asia-in-its-impact-on-the-pet-care-industry](https://palexy.com/post/shifting-demographics-in-asia-in-its-impact-on-the-pet-care-industry) — `en`, 833 tokens, 0 env hits
3. [https://palexy.com/post/the-tale-of-two-markets-what-vietnam-can-teach-thailand-about-retail-success](https://palexy.com/post/the-tale-of-two-markets-what-vietnam-can-teach-thailand-about-retail-success) — `en`, 739 tokens, 0 env hits
4. [https://palexy.com/resources/the-president-of-crc-sports-and-lifestyle-vietnam-talks-about-palexy](https://palexy.com/resources/the-president-of-crc-sports-and-lifestyle-vietnam-talks-about-palexy) — `en`, 18 tokens, 0 env hits
5. [https://palexy.com/resources/pnj-accurately-assess-the-impact-of-activation-campaign](https://palexy.com/resources/pnj-accurately-assess-the-impact-of-activation-campaign) — `en`, 15 tokens, 0 env hits
6. [https://palexy.com/resources/survey-report-of-the-impact-of-covid-19-on-retailers-in-vn](https://palexy.com/resources/survey-report-of-the-impact-of-covid-19-on-retailers-in-vn) — `en`, 18 tokens, 0 env hits
7. [https://palexy.com/resources/sustainable-profit-growth-by-staff-re-scheduling](https://palexy.com/resources/sustainable-profit-growth-by-staff-re-scheduling) — `en`, 13 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://palexy.com/industries/specialty-retail](https://palexy.com/industries/specialty-retail) — `en`, 2,293 tokens, 0 env hits
9. [https://palexy.com/industries/convenience-store](https://palexy.com/industries/convenience-store) — `en`, 1,795 tokens, 2 env hits — keywords: `wastes`×2
10. [https://palexy.com/industries/qsr-fb](https://palexy.com/industries/qsr-fb) — `en`, 1,812 tokens, 2 env hits — keywords: `wastes`×2
11. [https://palexy.com/solutions/fraud-compliance](https://palexy.com/solutions/fraud-compliance) — `en`, 851 tokens, 0 env hits
12. [https://palexy.com/solutions/store-analytics](https://palexy.com/solutions/store-analytics) — `en`, 735 tokens, 0 env hits
13. [https://palexy.com/industries/grocery-supermarket](https://palexy.com/industries/grocery-supermarket) — `en`, 1,965 tokens, 1 env hits — keywords: `waste`×1
14. [https://palexy.com/solutions/task-management](https://palexy.com/solutions/task-management) — `en`, 644 tokens, 0 env hits
15. [https://palexy.com/solutions/smart-scheduling](https://palexy.com/solutions/smart-scheduling) — `en`, 687 tokens, 2 env hits — keywords: `wasted`×2

## Env-word breakdown (matched, in original language)

- `wastes` × 4
- `wasted` × 2
- `sustainable` × 1
- `waste` × 1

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
