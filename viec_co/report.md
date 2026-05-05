# Word Count Report: https://www.viec.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 9,286
- **env_word_count:** 6
- **env_orientation_raw:** 0.06%

## Sources cited (pages crawled)

1. [https://viec.co/](https://viec.co/) — `vi`, 390 tokens, 2 env hits — keywords: `môi trường`×2
2. [https://viec.co/ho-tro](https://viec.co/ho-tro) — `vi`, 715 tokens, 0 env hits
3. [https://viec.co/quy-che-hoat-dong-san-tmdt-viec-co](https://viec.co/quy-che-hoat-dong-san-tmdt-viec-co) — `vi`, 137 tokens, 0 env hits
4. [https://viec.co/freelancer](https://viec.co/freelancer) — `vi`, 649 tokens, 2 env hits — keywords: `môi trường`×2
5. [https://viec.co/download/business](https://viec.co/download/business) — `vi`, 53 tokens, 0 env hits
6. [https://viec.co/tuyen-dung](https://viec.co/tuyen-dung) — `vi`, 214 tokens, 0 env hits
7. [https://viec.co/chinh-sach-hop-tac](https://viec.co/chinh-sach-hop-tac) — `vi`, 2,270 tokens, 0 env hits
8. [https://viec.co/chinh-sach-bao-mat](https://viec.co/chinh-sach-bao-mat) — `vi`, 1,267 tokens, 1 env hits — keywords: `bảo vệ`×1
9. [https://viec.co/blog](https://viec.co/blog) — `vi`, 131 tokens, 0 env hits
10. [https://viec.co/chinh-sach-hop-tac-voi-viec-co](https://viec.co/chinh-sach-hop-tac-voi-viec-co) — `vi`, 2,270 tokens, 0 env hits
11. [https://viec.co/download/freelancer](https://viec.co/download/freelancer) — `vi`, 47 tokens, 0 env hits
12. [https://viec.co/gioi-thieu](https://viec.co/gioi-thieu) — `vi`, 294 tokens, 1 env hits — keywords: `nước`×1
13. [https://viec.co/bai-viet](https://viec.co/bai-viet) — `vi`, 131 tokens, 0 env hits
14. [https://viec.co/bai-viet/managed-service-provider-msp-la-gi/3450](https://viec.co/bai-viet/managed-service-provider-msp-la-gi/3450) — `vi`, 193 tokens, 0 env hits
15. [https://viec.co/bai-viet/gioi-thieu-ban-moi-nhan-thuong-hon-5-000-000d/4349](https://viec.co/bai-viet/gioi-thieu-ban-moi-nhan-thuong-hon-5-000-000d/4349) — `vi`, 525 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `môi trường` × 4
- `bảo vệ` × 1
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
