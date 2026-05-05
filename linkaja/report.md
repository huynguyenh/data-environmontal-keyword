# Word Count Report: https://www.linkaja.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** id
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 4,556
- **env_word_count:** 5
- **env_orientation_raw:** 0.11%

## Sources cited (pages crawled)

1. [https://linkaja.id/](https://linkaja.id/) — `id`, 20 tokens, 0 env hits
2. [https://linkaja.id/about-linkaja](https://linkaja.id/about-linkaja) — `id`, 6 tokens, 0 env hits
3. [https://linkaja.id/artikel/diona-genshin-impact](https://linkaja.id/artikel/diona-genshin-impact) — `id`, 830 tokens, 1 env hits — keywords: `energy`×1
4. [https://linkaja.id/artikel/mona-genshin-impact](https://linkaja.id/artikel/mona-genshin-impact) — `id`, 860 tokens, 4 env hits — keywords: `air`×3, `solar`×1
5. [https://linkaja.id/artikel/tips-keqing-genshin-impact](https://linkaja.id/artikel/tips-keqing-genshin-impact) — `id`, 924 tokens, 0 env hits
6. [https://linkaja.id/artikel/topik/genshin-impact](https://linkaja.id/artikel/topik/genshin-impact) — `id`, 149 tokens, 0 env hits
7. [https://linkaja.id/artikel/fakta-xiao-genshin-impact](https://linkaja.id/artikel/fakta-xiao-genshin-impact) — `id`, 952 tokens, 0 env hits
8. [https://linkaja.id/topup](https://linkaja.id/topup) — `?`, 0 tokens, 0 env hits
9. [https://linkaja.id/business-solution](https://linkaja.id/business-solution) — `id`, 12 tokens, 0 env hits
10. [https://linkaja.id/fullservice](https://linkaja.id/fullservice) — `id`, 12 tokens, 0 env hits
11. [https://linkaja.id/artikel/cara-upgrade-full-service-batasan-pengajuan](https://linkaja.id/artikel/cara-upgrade-full-service-batasan-pengajuan) — `id`, 123 tokens, 0 env hits
12. [https://linkaja.id/artikel/upgrade-full-service-masih-dalam-antrian-ini-artinya](https://linkaja.id/artikel/upgrade-full-service-masih-dalam-antrian-ini-artinya) — `id`, 80 tokens, 0 env hits
13. [https://linkaja.id/artikel/kenapa-pengajuan-full-service-ditolak](https://linkaja.id/artikel/kenapa-pengajuan-full-service-ditolak) — `id`, 134 tokens, 0 env hits
14. [https://linkaja.id/artikel/4-layanan-customer-service-linkaja-cara-menghubunginya](https://linkaja.id/artikel/4-layanan-customer-service-linkaja-cara-menghubunginya) — `id`, 275 tokens, 0 env hits
15. [https://linkaja.id/artikel/cara-pemulihan-akun-ganti-nomor-full-service-dari-akun-basic-service](https://linkaja.id/artikel/cara-pemulihan-akun-ganti-nomor-full-service-dari-akun-basic-service) — `id`, 179 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 3
- `energy` × 1
- `solar` × 1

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
