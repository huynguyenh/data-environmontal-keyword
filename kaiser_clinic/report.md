# Word Count Report: https://www.kaisercancercenter.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 9,837
- **env_word_count:** 3
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `id` → [https://kaisercancercenter.id/](https://kaisercancercenter.id/)

## Sources cited (pages crawled)

1. [https://kaisercancercenter.id/](https://kaisercancercenter.id/) — `id`, 816 tokens, 0 env hits
2. [https://kaisercancercenter.id/layanan/terapi](https://kaisercancercenter.id/layanan/terapi) — `id`, 229 tokens, 0 env hits
3. [https://kaisercancercenter.id/layanan/diagnostik](https://kaisercancercenter.id/layanan/diagnostik) — `id`, 260 tokens, 0 env hits
4. [https://kaisercancercenter.id/karier](https://kaisercancercenter.id/karier) — `id`, 295 tokens, 0 env hits
5. [https://kaisercancercenter.id/artikel](https://kaisercancercenter.id/artikel) — `id`, 253 tokens, 0 env hits
6. [https://kaisercancercenter.id/layanan/survivorship-and-maintenance](https://kaisercancercenter.id/layanan/survivorship-and-maintenance) — `id`, 412 tokens, 0 env hits
7. [https://kaisercancercenter.id/layanan/skrining-dan-deteksi-dini](https://kaisercancercenter.id/layanan/skrining-dan-deteksi-dini) — `id`, 259 tokens, 0 env hits
8. [https://kaisercancercenter.id/layanan](https://kaisercancercenter.id/layanan) — `id`, 342 tokens, 0 env hits
9. [https://kaisercancercenter.id/hubungi-kami](https://kaisercancercenter.id/hubungi-kami) — `id`, 91 tokens, 0 env hits
10. [https://kaisercancercenter.id/artikel/cara-cek-kanker-serviks-sendiri](https://kaisercancercenter.id/artikel/cara-cek-kanker-serviks-sendiri) — `id`, 1,241 tokens, 0 env hits
11. [https://kaisercancercenter.id/artikel/penyebab-kanker-serviks](https://kaisercancercenter.id/artikel/penyebab-kanker-serviks) — `id`, 1,462 tokens, 3 env hits — keywords: `air`×3
12. [https://kaisercancercenter.id/artikel/kemoterapi-kanker-serviks](https://kaisercancercenter.id/artikel/kemoterapi-kanker-serviks) — `id`, 1,035 tokens, 0 env hits
13. [https://kaisercancercenter.id/artikel/bagaimana-cara-melakukan-sadari](https://kaisercancercenter.id/artikel/bagaimana-cara-melakukan-sadari) — `id`, 1,006 tokens, 0 env hits
14. [https://kaisercancercenter.id/artikel/perbedaan-sadari-dan-sadanis](https://kaisercancercenter.id/artikel/perbedaan-sadari-dan-sadanis) — `id`, 1,058 tokens, 0 env hits
15. [https://kaisercancercenter.id/artikel/sadari-adalah](https://kaisercancercenter.id/artikel/sadari-adalah) — `id`, 1,078 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 3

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
