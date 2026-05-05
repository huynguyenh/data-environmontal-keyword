# Word Count Report: https://www.sunbonpartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 3,108
- **env_word_count:** 7
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `ko` → [https://sunbonpartners.com/](https://sunbonpartners.com/)

## Sources cited (pages crawled)

1. [https://sunbonpartners.com/](https://sunbonpartners.com/) — `en`, 51 tokens, 1 env hits — keywords: `carbon`×1
2. [https://sunbonpartners.com/who-we-are](https://sunbonpartners.com/who-we-are) — `en`, 355 tokens, 1 env hits — keywords: `environment`×1
3. [https://sunbonpartners.com/news-2](https://sunbonpartners.com/news-2) — `ko`, 179 tokens, 0 env hits
4. [https://sunbonpartners.com/portfolios](https://sunbonpartners.com/portfolios) — `en`, 59 tokens, 1 env hits — keywords: `energy`×1
5. [https://sunbonpartners.com/blog](https://sunbonpartners.com/blog) — `mixed`, 171 tokens, 0 env hits
6. [https://sunbonpartners.com/post/lifestyle-platform-arkive-corporation-utilizing-and-adding-value-to-real-estate](https://sunbonpartners.com/post/lifestyle-platform-arkive-corporation-utilizing-and-adding-value-to-real-estate) — `en`, 891 tokens, 0 env hits
7. [https://sunbonpartners.com/post/finding-innovative-solutions-for-manufacturing-businiesses-on-campus](https://sunbonpartners.com/post/finding-innovative-solutions-for-manufacturing-businiesses-on-campus) — `en`, 369 tokens, 0 env hits
8. [https://sunbonpartners.com/post/액체생검을-위한-고순도엑소좀-분리기기-개발-기술-랩스피너](https://sunbonpartners.com/post/액체생검을-위한-고순도엑소좀-분리기기-개발-기술-랩스피너) — `ko`, 28 tokens, 0 env hits
9. [https://sunbonpartners.com/post/다른-vc와는-달라보여-궁금했던-선보엔젤파트너스](https://sunbonpartners.com/post/다른-vc와는-달라보여-궁금했던-선보엔젤파트너스) — `ko`, 29 tokens, 0 env hits
10. [https://sunbonpartners.com/post/위기를-기회로-글로벌-스타트업-video-ir](https://sunbonpartners.com/post/위기를-기회로-글로벌-스타트업-video-ir) — `ko`, 27 tokens, 0 env hits
11. [https://sunbonpartners.com/post/the-beginning-and-end-of-connection-round-table-soaring-to-the-world](https://sunbonpartners.com/post/the-beginning-and-end-of-connection-round-table-soaring-to-the-world) — `en`, 286 tokens, 0 env hits
12. [https://sunbonpartners.com/post/선보엔젤파트너스의-퀀텀-점프를-기획하다](https://sunbonpartners.com/post/선보엔젤파트너스의-퀀텀-점프를-기획하다) — `ko`, 29 tokens, 0 env hits
13. [https://sunbonpartners.com/post/sunbo-angel-partners-made-me-a-citizen-of-the-world](https://sunbonpartners.com/post/sunbo-angel-partners-made-me-a-citizen-of-the-world) — `en`, 634 tokens, 4 env hits — keywords: `environment`×4

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `carbon` × 1
- `energy` × 1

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
