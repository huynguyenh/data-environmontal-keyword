# Word Count Report: https://www.bluebellgroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh, ja, ko (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,033
- **env_word_count:** 14
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [http://bluebellgroup.com](http://bluebellgroup.com)
- `zh` → [http://bluebellgroup.com/zh-hant/](http://bluebellgroup.com/zh-hant/)
- `ja` → [http://bluebellgroup.com/ja/](http://bluebellgroup.com/ja/)
- `ko` → [http://bluebellgroup.com/ko/](http://bluebellgroup.com/ko/)

## Sources cited (pages crawled)

1. [https://bluebellgroup.com/](https://bluebellgroup.com/) — `en`, 697 tokens, 0 env hits
2. [https://bluebellgroup.com/who-we-are](https://bluebellgroup.com/who-we-are) — `en`, 1,266 tokens, 10 env hits — keywords: `environment`×6, `sustainability`×4
3. [https://bluebellgroup.com/what-we-do](https://bluebellgroup.com/what-we-do) — `en`, 717 tokens, 0 env hits
4. [https://bluebellgroup.com/our-brands?filterCategory=jewelry-watches](https://bluebellgroup.com/our-brands?filterCategory=jewelry-watches) — `en`, 312 tokens, 0 env hits
5. [https://bluebellgroup.com/our-brands?filterCategory=athleisure](https://bluebellgroup.com/our-brands?filterCategory=athleisure) — `en`, 312 tokens, 0 env hits
6. [https://bluebellgroup.com/ja](https://bluebellgroup.com/ja) — `en`, 400 tokens, 0 env hits
7. [https://bluebellgroup.com/code-of-conduct](https://bluebellgroup.com/code-of-conduct) — `en`, 110 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://bluebellgroup.com/market-insights](https://bluebellgroup.com/market-insights) — `en`, 1,683 tokens, 0 env hits
9. [https://bluebellgroup.com/new/davidoff-of-geneva-asia-celebrates-the-50th-anniversary-of-davidoffs-retail-presence-in-asia-with-a-celebratory-dinner-and-two-exclusive-limited-editions](https://bluebellgroup.com/new/davidoff-of-geneva-asia-celebrates-the-50th-anniversary-of-davidoffs-retail-presence-in-asia-with-a-celebratory-dinner-and-two-exclusive-limited-editions) — `en`, 933 tokens, 1 env hits — keywords: `natural`×1
10. [https://bluebellgroup.com/sitemap](https://bluebellgroup.com/sitemap) — `en`, 37 tokens, 0 env hits
11. [https://bluebellgroup.com/our-brands?filterCategory=gourmet](https://bluebellgroup.com/our-brands?filterCategory=gourmet) — `en`, 312 tokens, 0 env hits
12. [https://bluebellgroup.com/our-brands](https://bluebellgroup.com/our-brands) — `en`, 312 tokens, 0 env hits
13. [https://bluebellgroup.com/our-brands?filterCategory=fragrance-beauty](https://bluebellgroup.com/our-brands?filterCategory=fragrance-beauty) — `en`, 312 tokens, 0 env hits
14. [https://bluebellgroup.com/new/bateel-debuts-in-singapore-in-partnership-with-the-bluebell-group](https://bluebellgroup.com/new/bateel-debuts-in-singapore-in-partnership-with-the-bluebell-group) — `en`, 1,250 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
15. [https://bluebellgroup.com/ko](https://bluebellgroup.com/ko) — `en`, 380 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `sustainability` × 4
- `natural` × 2
- `sustainable` × 1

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
