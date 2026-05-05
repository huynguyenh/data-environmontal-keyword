# Word Count Report: https://www.thinkzone.vn

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,487
- **env_word_count:** 13
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://thinkzone.vn/](https://thinkzone.vn/)

## Sources cited (pages crawled)

1. [https://thinkzone.vn/](https://thinkzone.vn/) — `en`, 63 tokens, 0 env hits
2. [https://thinkzone.vn/about](https://thinkzone.vn/about) — `en`, 1,789 tokens, 1 env hits — keywords: `energy`×1
3. [https://thinkzone.vn/ecosystem/partner](https://thinkzone.vn/ecosystem/partner) — `en`, 1,342 tokens, 3 env hits — keywords: `energy`×2, `climate`×1
4. [https://thinkzone.vn/blog](https://thinkzone.vn/blog) — `vi`, 296 tokens, 2 env hits — keywords: `hệ sinh thái`×1, `nước`×1
5. [https://thinkzone.vn/venture/index](https://thinkzone.vn/venture/index) — `en`, 251 tokens, 0 env hits
6. [https://thinkzone.vn/cdn-cgi/l/email-protection](https://thinkzone.vn/cdn-cgi/l/email-protection) — `en`, 63 tokens, 0 env hits
7. [https://thinkzone.vn/venture/index?batch=Service](https://thinkzone.vn/venture/index?batch=Service) — `en`, 34 tokens, 0 env hits
8. [https://thinkzone.vn/accelerator](https://thinkzone.vn/accelerator) — `en`, 1,046 tokens, 0 env hits
9. [https://thinkzone.vn/venture/profile/1](https://thinkzone.vn/venture/profile/1) — `en`, 143 tokens, 0 env hits
10. [https://thinkzone.vn/ecosystem/partner?group=0](https://thinkzone.vn/ecosystem/partner?group=0) — `en`, 1,342 tokens, 3 env hits — keywords: `energy`×2, `climate`×1
11. [https://thinkzone.vn/ecosystem/partner?group=1](https://thinkzone.vn/ecosystem/partner?group=1) — `en`, 209 tokens, 0 env hits
12. [https://thinkzone.vn/ecosystem/partner?group=2](https://thinkzone.vn/ecosystem/partner?group=2) — `en`, 661 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://thinkzone.vn/ecosystem/partner?group=3](https://thinkzone.vn/ecosystem/partner?group=3) — `en`, 56 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://thinkzone.vn/ecosystem/partner?group=4](https://thinkzone.vn/ecosystem/partner?group=4) — `en`, 71 tokens, 1 env hits — keywords: `environment`×1
15. [https://thinkzone.vn/ecosystem/partner?group=5](https://thinkzone.vn/ecosystem/partner?group=5) — `en`, 121 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `climate` × 2
- `sustainable` × 2
- `environment` × 2
- `hệ sinh thái` × 1
- `nước` × 1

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
