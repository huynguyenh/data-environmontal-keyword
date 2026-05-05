# Word Count Report: https://hulkcrypto.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,762
- **env_word_count:** 16
- **env_orientation_raw:** 0.24%

## Multi-language alternates declared by site

- `en` → [https://hulkcrypto.com/](https://hulkcrypto.com/)

## Sources cited (pages crawled)

1. [https://hulkcrypto.com/](https://hulkcrypto.com/) — `en`, 624 tokens, 0 env hits
2. [https://hulkcrypto.com/packages](https://hulkcrypto.com/packages) — `en`, 8 tokens, 0 env hits
3. [https://hulkcrypto.com/t.me/HC_Speedy](https://hulkcrypto.com/t.me/HC_Speedy) — `?`, 0 tokens, 0 env hits
4. [https://hulkcrypto.com/clients](https://hulkcrypto.com/clients) — `en`, 787 tokens, 0 env hits
5. [https://hulkcrypto.com/tuyen-dung-trading-community-growth-lead](https://hulkcrypto.com/tuyen-dung-trading-community-growth-lead) — `vi`, 864 tokens, 4 env hits — keywords: `môi trường`×2, `hệ sinh thái`×1, `nước`×1
6. [https://hulkcrypto.com/tuyen-dung-marketing-manager](https://hulkcrypto.com/tuyen-dung-marketing-manager) — `vi`, 887 tokens, 4 env hits — keywords: `môi trường`×2, `hệ sinh thái`×1, `nước`×1
7. [https://hulkcrypto.com/tuyen-dung-vi-tri-tro-ly-giam-doc](https://hulkcrypto.com/tuyen-dung-vi-tri-tro-ly-giam-doc) — `vi`, 388 tokens, 2 env hits — keywords: `hệ sinh thái`×1, `môi trường`×1
8. [https://hulkcrypto.com/tuyen-dung-bd-lead-business-development](https://hulkcrypto.com/tuyen-dung-bd-lead-business-development) — `vi`, 675 tokens, 4 env hits — keywords: `nước`×2, `hệ sinh thái`×1, `môi trường`×1
9. [https://hulkcrypto.com/tuyen-dung-content-creator](https://hulkcrypto.com/tuyen-dung-content-creator) — `vi`, 385 tokens, 0 env hits
10. [https://hulkcrypto.com/tuyen-dung-graphic-designer](https://hulkcrypto.com/tuyen-dung-graphic-designer) — `vi`, 316 tokens, 0 env hits
11. [https://hulkcrypto.com/tuyen-dung-editor](https://hulkcrypto.com/tuyen-dung-editor) — `vi`, 308 tokens, 0 env hits
12. [https://hulkcrypto.com/tuyen-dung-trading-advisor](https://hulkcrypto.com/tuyen-dung-trading-advisor) — `vi`, 353 tokens, 0 env hits
13. [https://hulkcrypto.com/content-writer-recruitment](https://hulkcrypto.com/content-writer-recruitment) — `en`, 569 tokens, 0 env hits
14. [https://hulkcrypto.com/tuyen-dung-thuc-tap-sinh-content-creator](https://hulkcrypto.com/tuyen-dung-thuc-tap-sinh-content-creator) — `vi`, 299 tokens, 1 env hits — keywords: `môi trường`×1
15. [https://hulkcrypto.com/tuyen-dung-thuc-tap-sinh-trading-cm](https://hulkcrypto.com/tuyen-dung-thuc-tap-sinh-trading-cm) — `vi`, 299 tokens, 1 env hits — keywords: `môi trường`×1

## Env-word breakdown (matched, in original language)

- `môi trường` × 8
- `hệ sinh thái` × 4
- `nước` × 4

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
