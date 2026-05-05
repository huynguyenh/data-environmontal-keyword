# Word Count Report: https://www.rocketship.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,236
- **env_word_count:** 20
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://rocketship.vc/](https://rocketship.vc/)

## Sources cited (pages crawled)

1. [https://rocketship.vc/](https://rocketship.vc/) — `en`, 122 tokens, 0 env hits
2. [https://rocketship.vc/portfolio](https://rocketship.vc/portfolio) — `en`, 180 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://rocketship.vc/team](https://rocketship.vc/team) — `en`, 741 tokens, 0 env hits
4. [https://rocketship.vc/news](https://rocketship.vc/news) — `en`, 7,674 tokens, 16 env hits — keywords: `water`×6, `climate`×3, `air`×2, `sustainable`×2, `energy`×1, `wastewater`×1, `waste`×1
5. [https://rocketship.vc/blog](https://rocketship.vc/blog) — `en`, 422 tokens, 0 env hits
6. [https://rocketship.vc/partners/venky-harinarayan.html](https://rocketship.vc/partners/venky-harinarayan.html) — `en`, 274 tokens, 0 env hits
7. [https://rocketship.vc/partners/anand-rajaraman.html](https://rocketship.vc/partners/anand-rajaraman.html) — `en`, 492 tokens, 0 env hits
8. [https://rocketship.vc/partners/madhu-iyer.html](https://rocketship.vc/partners/madhu-iyer.html) — `en`, 102 tokens, 0 env hits
9. [https://rocketship.vc/partners/sailesh-ramakrishnan.html](https://rocketship.vc/partners/sailesh-ramakrishnan.html) — `en`, 194 tokens, 0 env hits
10. [https://rocketship.vc/partners/shivam-patel.html](https://rocketship.vc/partners/shivam-patel.html) — `en`, 161 tokens, 0 env hits
11. [https://rocketship.vc/partners/wang-lam.html](https://rocketship.vc/partners/wang-lam.html) — `en`, 89 tokens, 0 env hits
12. [https://rocketship.vc/partners/rob-harries.html](https://rocketship.vc/partners/rob-harries.html) — `en`, 81 tokens, 0 env hits
13. [https://rocketship.vc/partners/paul-baird-smith.html](https://rocketship.vc/partners/paul-baird-smith.html) — `en`, 8 tokens, 0 env hits
14. [https://rocketship.vc/partners/greg-lahann.html](https://rocketship.vc/partners/greg-lahann.html) — `en`, 150 tokens, 2 env hits — keywords: `energy`×1, `waterhouse`×1
15. [https://rocketship.vc/2025/10/06/ai-operable-saas-the-next-frontier.html](https://rocketship.vc/2025/10/06/ai-operable-saas-the-next-frontier.html) — `en`, 546 tokens, 1 env hits — keywords: `emit`×1

## Env-word breakdown (matched, in original language)

- `water` × 6
- `climate` × 3
- `energy` × 2
- `air` × 2
- `sustainable` × 2
- `sustainability` × 1
- `wastewater` × 1
- `waste` × 1
- `waterhouse` × 1
- `emit` × 1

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
