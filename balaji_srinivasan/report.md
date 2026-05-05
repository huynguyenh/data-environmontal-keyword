# Word Count Report: https://balajis.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,198
- **env_word_count:** 5
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://balajis.com/](https://balajis.com/)

## Sources cited (pages crawled)

1. [https://balajis.com/](https://balajis.com/) — `en`, 37 tokens, 0 env hits
2. [https://balajis.com/about](https://balajis.com/about) — `en`, 332 tokens, 0 env hits
3. [https://balajis.com/p/the-purpose-of-technology](https://balajis.com/p/the-purpose-of-technology) — `en`, 1,360 tokens, 1 env hits — keywords: `natural`×1
4. [https://balajis.com/p/bitcoin-becomes-the-flag-of-technology](https://balajis.com/p/bitcoin-becomes-the-flag-of-technology) — `en`, 3,301 tokens, 0 env hits
5. [https://balajis.com/p/the-purpose-of-technology/comment/234431798](https://balajis.com/p/the-purpose-of-technology/comment/234431798) — `en`, 53 tokens, 0 env hits
6. [https://balajis.com/p/the-purpose-of-technology/comment/216556631](https://balajis.com/p/the-purpose-of-technology/comment/216556631) — `en`, 68 tokens, 0 env hits
7. [https://balajis.com/p/the-purpose-of-technology/comments](https://balajis.com/p/the-purpose-of-technology/comments) — `en`, 361 tokens, 0 env hits
8. [https://balajis.com/p/the-purpose-of-technology/comment/202747590](https://balajis.com/p/the-purpose-of-technology/comment/202747590) — `en`, 44 tokens, 0 env hits
9. [https://balajis.com/p/the-purpose-of-technology/comment/196807053](https://balajis.com/p/the-purpose-of-technology/comment/196807053) — `en`, 203 tokens, 0 env hits
10. [https://balajis.com/p/the-purpose-of-technology/comment/191626366](https://balajis.com/p/the-purpose-of-technology/comment/191626366) — `en`, 41 tokens, 0 env hits
11. [https://balajis.com/p/the-purpose-of-technology/comment/178919885](https://balajis.com/p/the-purpose-of-technology/comment/178919885) — `en`, 44 tokens, 0 env hits
12. [https://balajis.com/p/the-purpose-of-technology/comment/51834874](https://balajis.com/p/the-purpose-of-technology/comment/51834874) — `en`, 54 tokens, 0 env hits
13. [https://balajis.com/p/the-purpose-of-technology/comment/48856762](https://balajis.com/p/the-purpose-of-technology/comment/48856762) — `en`, 69 tokens, 0 env hits
14. [https://balajis.com/archive](https://balajis.com/archive) — `en`, 339 tokens, 0 env hits
15. [https://balajis.com/p/popups-are-the-new-startups](https://balajis.com/p/popups-are-the-new-startups) — `en`, 4,892 tokens, 4 env hits — keywords: `energy`×2, `natural`×1, `environment`×1

## Env-word breakdown (matched, in original language)

- `natural` × 2
- `energy` × 2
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
