# Word Count Report: https://www.i2pventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,377
- **env_word_count:** 10
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://i2pventures.com/](https://i2pventures.com/)

## Sources cited (pages crawled)

1. [https://i2pventures.com/](https://i2pventures.com/) — `en`, 395 tokens, 2 env hits — keywords: `sustainable`×2
2. [https://i2pventures.com/about](https://i2pventures.com/about) — `en`, 653 tokens, 0 env hits
3. [https://i2pventures.com/programs](https://i2pventures.com/programs) — `en`, 769 tokens, 2 env hits — keywords: `sustainable`×2
4. [https://i2pventures.com/mentors](https://i2pventures.com/mentors) — `en`, 194 tokens, 0 env hits
5. [https://i2pventures.com/portfolio](https://i2pventures.com/portfolio) — `en`, 753 tokens, 4 env hits — keywords: `sustainable`×4
6. [https://i2pventures.com/events](https://i2pventures.com/events) — `en`, 288 tokens, 2 env hits — keywords: `landscaping`×2
7. [https://i2pventures.com/blog](https://i2pventures.com/blog) — `en`, 148 tokens, 0 env hits
8. [https://i2pventures.com/single-post/2017/01/17/mr-chiang-kwok-shong-joins-as-a-mentor-of-i2p-ventures](https://i2pventures.com/single-post/2017/01/17/mr-chiang-kwok-shong-joins-as-a-mentor-of-i2p-ventures) — `en`, 187 tokens, 0 env hits
9. [https://i2pventures.com/single-post/2015/11/29/no-more-savings](https://i2pventures.com/single-post/2015/11/29/no-more-savings) — `en`, 480 tokens, 0 env hits
10. [https://i2pventures.com/chiangkwokshong](https://i2pventures.com/chiangkwokshong) — `en`, 224 tokens, 0 env hits
11. [https://i2pventures.com/alanng](https://i2pventures.com/alanng) — `en`, 446 tokens, 0 env hits
12. [https://i2pventures.com/christopherchan](https://i2pventures.com/christopherchan) — `en`, 514 tokens, 0 env hits
13. [https://i2pventures.com/copy-of-events](https://i2pventures.com/copy-of-events) — `en`, 122 tokens, 0 env hits
14. [https://i2pventures.com/chiangkwokshong-japanese](https://i2pventures.com/chiangkwokshong-japanese) — `ja`, 85 tokens, 0 env hits
15. [https://i2pventures.com/alanng-japanese](https://i2pventures.com/alanng-japanese) — `ja`, 119 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 8
- `landscaping` × 2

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
