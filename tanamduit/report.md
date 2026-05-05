# Word Count Report: https://www.tanamduit.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 24,060
- **env_word_count:** 10
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `id` → [https://tanamduit.com/](https://tanamduit.com/)

## Sources cited (pages crawled)

1. [https://tanamduit.com/](https://tanamduit.com/) — `id`, 1,249 tokens, 0 env hits
2. [https://tanamduit.com/belajar/inspirasi/esg-adalah-pedoman-wajib-bagi-pengusaha](https://tanamduit.com/belajar/inspirasi/esg-adalah-pedoman-wajib-bagi-pengusaha) — `id`, 770 tokens, 4 env hits — keywords: `environmental`×4
3. [https://tanamduit.com/belajar/reksa-dana/bnp-paribas-indonesia-esg-equity](https://tanamduit.com/belajar/reksa-dana/bnp-paribas-indonesia-esg-equity) — `id`, 531 tokens, 5 env hits — keywords: `emiten`×2, `environment`×2, `sustainable`×1
4. [https://tanamduit.com/bantuan](https://tanamduit.com/bantuan) — `?`, 0 tokens, 0 env hits
5. [https://tanamduit.com/promo](https://tanamduit.com/promo) — `id`, 520 tokens, 0 env hits
6. [https://tanamduit.com/kebijakan-privasi](https://tanamduit.com/kebijakan-privasi) — `id`, 3,687 tokens, 0 env hits
7. [https://tanamduit.com/emas](https://tanamduit.com/emas) — `id`, 889 tokens, 0 env hits
8. [https://tanamduit.com/daftar-istilah](https://tanamduit.com/daftar-istilah) — `id`, 3,773 tokens, 1 env hits — keywords: `emiten`×1
9. [https://tanamduit.com/reksa-dana](https://tanamduit.com/reksa-dana) — `id`, 1,361 tokens, 0 env hits
10. [https://tanamduit.com/hubungi-kami](https://tanamduit.com/hubungi-kami) — `id`, 523 tokens, 0 env hits
11. [https://tanamduit.com/belajar](https://tanamduit.com/belajar) — `id`, 511 tokens, 0 env hits
12. [https://tanamduit.com/syarat-ketentuan](https://tanamduit.com/syarat-ketentuan) — `id`, 7,080 tokens, 0 env hits
13. [https://tanamduit.com/sbn](https://tanamduit.com/sbn) — `id`, 1,364 tokens, 0 env hits
14. [https://tanamduit.com/bisnis](https://tanamduit.com/bisnis) — `id`, 1,038 tokens, 0 env hits
15. [https://tanamduit.com/tentang-kami](https://tanamduit.com/tentang-kami) — `id`, 764 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 4
- `emiten` × 3
- `environment` × 2
- `sustainable` × 1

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
