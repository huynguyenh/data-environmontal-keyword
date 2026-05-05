# Word Count Report: https://www.alamisharia.co.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 9,244
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `id` → [https://alamisharia.co.id/](https://alamisharia.co.id/)
- `en` → [https://alamisharia.co.id/en/](https://alamisharia.co.id/en/)

## Sources cited (pages crawled)

1. [https://alamisharia.co.id/](https://alamisharia.co.id/) — `id`, 405 tokens, 0 env hits
2. [https://alamisharia.co.id/impact-report/impact-report-2021](https://alamisharia.co.id/impact-report/impact-report-2021) — `id`, 859 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×1, `environment`×1
3. [https://alamisharia.co.id/blogs/impact-nyata-sekaligus-raih-bonus-jutaan-rupiah](https://alamisharia.co.id/blogs/impact-nyata-sekaligus-raih-bonus-jutaan-rupiah) — `id`, 750 tokens, 0 env hits
4. [https://alamisharia.co.id/karir](https://alamisharia.co.id/karir) — `id`, 187 tokens, 0 env hits
5. [https://alamisharia.co.id/bantuan](https://alamisharia.co.id/bantuan) — `id`, 596 tokens, 0 env hits
6. [https://alamisharia.co.id/press](https://alamisharia.co.id/press) — `id`, 586 tokens, 0 env hits
7. [https://alamisharia.co.id/pembiayaan](https://alamisharia.co.id/pembiayaan) — `id`, 404 tokens, 0 env hits
8. [https://alamisharia.co.id/en](https://alamisharia.co.id/en) — `id`, 405 tokens, 0 env hits
9. [https://alamisharia.co.id/kebijakan-cookie](https://alamisharia.co.id/kebijakan-cookie) — `id`, 340 tokens, 0 env hits
10. [https://alamisharia.co.id/kebijakan-privasi](https://alamisharia.co.id/kebijakan-privasi) — `id`, 3,218 tokens, 0 env hits
11. [https://alamisharia.co.id/invoice-financing](https://alamisharia.co.id/invoice-financing) — `id`, 303 tokens, 0 env hits
12. [https://alamisharia.co.id/p2p](https://alamisharia.co.id/p2p) — `id`, 7 tokens, 0 env hits
13. [https://alamisharia.co.id/laporan-penanganan-pengaduan](https://alamisharia.co.id/laporan-penanganan-pengaduan) — `id`, 500 tokens, 0 env hits
14. [https://alamisharia.co.id/institute](https://alamisharia.co.id/institute) — `?`, 0 tokens, 0 env hits
15. [https://alamisharia.co.id/tentang-alami](https://alamisharia.co.id/tentang-alami) — `id`, 684 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `sustainability` × 1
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
