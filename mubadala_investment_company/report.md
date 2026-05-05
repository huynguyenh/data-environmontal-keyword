# Word Count Report: https://www.mubadala.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,629
- **env_word_count:** 6
- **env_orientation_raw:** 0.37%

## Multi-language alternates declared by site

- `en` → [https://mubadala.com/](https://mubadala.com/)

## Sources cited (pages crawled)

1. [https://mubadala.com/](https://mubadala.com/) — `en`, 537 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
2. [https://mubadala.com/en/who-we-are/about-abu-dhabi](https://mubadala.com/en/who-we-are/about-abu-dhabi) — `en`, 194 tokens, 0 env hits
3. [https://mubadala.com/en/who-we-are/about-mubadala](https://mubadala.com/en/who-we-are/about-mubadala) — `en`, 502 tokens, 2 env hits — keywords: `sustainable`×1, `environmental`×1
4. [https://mubadala.com/en/our-impact/overview](https://mubadala.com/en/our-impact/overview) — `en`, 192 tokens, 2 env hits — keywords: `climate`×1, `sustainability`×1
5. [https://mubadala.com/ar/our-impact/abu-dhabi-sustainability-week-schools](https://mubadala.com/ar/our-impact/abu-dhabi-sustainability-week-schools) — `ar`, 16 tokens, 0 env hits
6. [https://mubadala.com/ar/our-impact/actively-investing-in-talent](https://mubadala.com/ar/our-impact/actively-investing-in-talent) — `ar`, 35 tokens, 0 env hits
7. [https://mubadala.com/ar/our-impact/advancing-global-sustainability](https://mubadala.com/ar/our-impact/advancing-global-sustainability) — `ar`, 29 tokens, 0 env hits
8. [https://mubadala.com/ar/our-impact/a-fighting-chance-a-tale-of-perseverance](https://mubadala.com/ar/our-impact/a-fighting-chance-a-tale-of-perseverance) — `ar`, 12 tokens, 0 env hits
9. [https://mubadala.com/ar/our-impact/breakthrough-prototype-aerostructures-testing](https://mubadala.com/ar/our-impact/breakthrough-prototype-aerostructures-testing) — `ar`, 14 tokens, 0 env hits
10. [https://mubadala.com/ar/our-impact/bridging-our-past-present-and-future](https://mubadala.com/ar/our-impact/bridging-our-past-present-and-future) — `ar`, 13 tokens, 0 env hits
11. [https://mubadala.com/ar/our-impact/bringing-life-back-reef](https://mubadala.com/ar/our-impact/bringing-life-back-reef) — `ar`, 14 tokens, 0 env hits
12. [https://mubadala.com/ar/our-impact/building-community](https://mubadala.com/ar/our-impact/building-community) — `ar`, 27 tokens, 0 env hits
13. [https://mubadala.com/ar/our-impact/business-impact/advancing-biopharma-for-a-healthier-future](https://mubadala.com/ar/our-impact/business-impact/advancing-biopharma-for-a-healthier-future) — `ar`, 18 tokens, 0 env hits
14. [https://mubadala.com/ar/our-impact/business-impact/davos-finding-growth-in-uncertain-times](https://mubadala.com/ar/our-impact/business-impact/davos-finding-growth-in-uncertain-times) — `ar`, 12 tokens, 0 env hits
15. [https://mubadala.com/ar/our-impact/business-impact/harnessing-ai-to-shape-the-future-of-investments](https://mubadala.com/ar/our-impact/business-impact/harnessing-ai-to-shape-the-future-of-investments) — `ar`, 14 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `energy` × 1
- `environmental` × 1
- `climate` × 1
- `sustainability` × 1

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
