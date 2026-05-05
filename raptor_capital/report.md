# Word Count Report: https://raptorcapital.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 64,341
- **env_word_count:** 3
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `vi` → [https://getmedusa.io/](https://getmedusa.io/)

## Sources cited (pages crawled)

1. [https://getmedusa.io/](https://getmedusa.io/) — `vi`, 14,918 tokens, 0 env hits
2. [https://getmedusa.io/dieu-khoan-su-dung](https://getmedusa.io/dieu-khoan-su-dung) — `vi`, 412 tokens, 0 env hits
3. [https://getmedusa.io/mien-tru-trach-nhiem](https://getmedusa.io/mien-tru-trach-nhiem) — `vi`, 451 tokens, 1 env hits — keywords: `bảo vệ`×1
4. [https://getmedusa.io/ban-quyen](https://getmedusa.io/ban-quyen) — `vi`, 391 tokens, 1 env hits — keywords: `bảo vệ`×1
5. [https://getmedusa.io/cdn-cgi/l/email-protection](https://getmedusa.io/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
6. [https://getmedusa.io/nhan-dinh](https://getmedusa.io/nhan-dinh) — `vi`, 14,918 tokens, 0 env hits
7. [https://getmedusa.io/gioi-thieu](https://getmedusa.io/gioi-thieu) — `vi`, 381 tokens, 1 env hits — keywords: `hệ sinh thái`×1
8. [https://getmedusa.io/ket-qua-bong-da](https://getmedusa.io/ket-qua-bong-da) — `vi`, 14,918 tokens, 0 env hits
9. [https://getmedusa.io/ket-qua-tran-dau](https://getmedusa.io/ket-qua-tran-dau) — `vi`, 506 tokens, 0 env hits
10. [https://getmedusa.io/lich-thi-dau](https://getmedusa.io/lich-thi-dau) — `vi`, 498 tokens, 0 env hits
11. [https://getmedusa.io/bang-xep-hang](https://getmedusa.io/bang-xep-hang) — `vi`, 537 tokens, 0 env hits
12. [https://getmedusa.io/nhan-dinh-tran-dau](https://getmedusa.io/nhan-dinh-tran-dau) — `vi`, 34 tokens, 0 env hits
13. [https://getmedusa.io/chinh-sach-bao-mat](https://getmedusa.io/chinh-sach-bao-mat) — `vi`, 1,140 tokens, 0 env hits
14. [https://getmedusa.io/truc-tiep](https://getmedusa.io/truc-tiep) — `vi`, 14,918 tokens, 0 env hits
15. [https://getmedusa.io/lien-he](https://getmedusa.io/lien-he) — `vi`, 319 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `bảo vệ` × 2
- `hệ sinh thái` × 1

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
