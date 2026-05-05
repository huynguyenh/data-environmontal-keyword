# Word Count Report: https://www.bluewheelcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,245
- **env_word_count:** 34
- **env_orientation_raw:** 0.80%

## Multi-language alternates declared by site

- `en` → [https://bluewheelcapital.com/](https://bluewheelcapital.com/)

## Sources cited (pages crawled)

1. [https://bluewheelcapital.com/](https://bluewheelcapital.com/) — `en`, 481 tokens, 0 env hits
2. [https://bluewheelcapital.com/about-3](https://bluewheelcapital.com/about-3) — `en`, 325 tokens, 6 env hits — keywords: `energy`×3, `sustainable`×2, `eco-friendly`×1
3. [https://bluewheelcapital.com/services-5](https://bluewheelcapital.com/services-5) — `en`, 18 tokens, 0 env hits
4. [https://bluewheelcapital.com/privicypolicy](https://bluewheelcapital.com/privicypolicy) — `en`, 734 tokens, 0 env hits
5. [https://bluewheelcapital.com/copy-of-investments](https://bluewheelcapital.com/copy-of-investments) — `en`, 149 tokens, 0 env hits
6. [https://bluewheelcapital.com/copy-of-media-conferences](https://bluewheelcapital.com/copy-of-media-conferences) — `en`, 35 tokens, 0 env hits
7. [https://bluewheelcapital.com/interestform](https://bluewheelcapital.com/interestform) — `en`, 13 tokens, 0 env hits
8. [https://bluewheelcapital.com/mining-hotels](https://bluewheelcapital.com/mining-hotels) — `en`, 456 tokens, 7 env hits — keywords: `energy`×4, `sustainable`×2, `environmental`×1
9. [https://bluewheelcapital.com/blog](https://bluewheelcapital.com/blog) — `en`, 291 tokens, 1 env hits — keywords: `environment`×1
10. [https://bluewheelcapital.com/investments](https://bluewheelcapital.com/investments) — `en`, 30 tokens, 0 env hits
11. [https://bluewheelcapital.com/post/smart-bitcoin-mining-investment-in-the-usa](https://bluewheelcapital.com/post/smart-bitcoin-mining-investment-in-the-usa) — `en`, 791 tokens, 16 env hits — keywords: `energy`×5, `sustainability`×3, `environmental`×2, `solar`×2, `environment`×1, `climate`×1, `carbon`×1, `sustainable`×1
12. [https://bluewheelcapital.com/post/understanding-bitcoin-mining-the-digital-equivalent-of-resource-extraction](https://bluewheelcapital.com/post/understanding-bitcoin-mining-the-digital-equivalent-of-resource-extraction) — `en`, 922 tokens, 4 env hits — keywords: `energy`×3, `environmental`×1

## Env-word breakdown (matched, in original language)

- `energy` × 15
- `sustainable` × 5
- `environmental` × 4
- `sustainability` × 3
- `environment` × 2
- `solar` × 2
- `eco-friendly` × 1
- `climate` × 1
- `carbon` × 1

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
