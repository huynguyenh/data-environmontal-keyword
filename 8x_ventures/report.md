# Word Count Report: https://www.8xventures.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,669
- **env_word_count:** 15
- **env_orientation_raw:** 0.56%

## Multi-language alternates declared by site

- `en` → [https://8xventures.co/](https://8xventures.co/)

## Sources cited (pages crawled)

1. [https://8xventures.co/](https://8xventures.co/) — `en`, 439 tokens, 5 env hits — keywords: `water`×2, `environmental`×1, `sustainability`×1, `sustainable`×1
2. [https://8xventures.co/about](https://8xventures.co/about) — `en`, 491 tokens, 1 env hits — keywords: `water`×1
3. [https://8xventures.co/portfolio](https://8xventures.co/portfolio) — `en`, 53 tokens, 0 env hits
4. [https://8xventures.co/investor/esha-arya](https://8xventures.co/investor/esha-arya) — `en`, 122 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://8xventures.co/investor/ajay-singh-rajput](https://8xventures.co/investor/ajay-singh-rajput) — `en`, 71 tokens, 0 env hits
6. [https://8xventures.co/investor/vinod-agarwal](https://8xventures.co/investor/vinod-agarwal) — `en`, 81 tokens, 0 env hits
7. [https://8xventures.co/blog](https://8xventures.co/blog) — `en`, 162 tokens, 1 env hits — keywords: `water`×1
8. [https://8xventures.co/team](https://8xventures.co/team) — `en`, 78 tokens, 0 env hits
9. [https://8xventures.co/investor/chirag-gupta](https://8xventures.co/investor/chirag-gupta) — `en`, 122 tokens, 0 env hits
10. [https://8xventures.co/8xventures-lpday](https://8xventures.co/8xventures-lpday) — `en`, 776 tokens, 7 env hits — keywords: `carbon`×2, `sustainable`×1, `environment`×1, `water`×1, `environments`×1, `waste`×1
11. [https://8xventures.co/investor/kirthivasan-suresh](https://8xventures.co/investor/kirthivasan-suresh) — `en`, 60 tokens, 0 env hits
12. [https://8xventures.co/investor/rashi-jain](https://8xventures.co/investor/rashi-jain) — `en`, 47 tokens, 0 env hits
13. [https://8xventures.co/investor/saurabh-gunwant](https://8xventures.co/investor/saurabh-gunwant) — `en`, 59 tokens, 0 env hits
14. [https://8xventures.co/investor/shreya-kothari](https://8xventures.co/investor/shreya-kothari) — `en`, 50 tokens, 0 env hits
15. [https://8xventures.co/investor/vikeesh-kesavan](https://8xventures.co/investor/vikeesh-kesavan) — `en`, 58 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 5
- `sustainable` × 3
- `carbon` × 2
- `environmental` × 1
- `sustainability` × 1
- `environment` × 1
- `environments` × 1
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
