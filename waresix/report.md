# Word Count Report: https://www.waresix.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 8,201
- **env_word_count:** 5
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `id` → [https://waresix.com](https://waresix.com)
- `en` → [https://waresix.com/en/](https://waresix.com/en/)

## Sources cited (pages crawled)

1. [https://waresix.com/](https://waresix.com/) — `id`, 1,447 tokens, 0 env hits
2. [https://waresix.com/en/about-us](https://waresix.com/en/about-us) — `en`, 445 tokens, 3 env hits — keywords: `sustainable`×2, `carbon`×1
3. [https://waresix.com/layanan-kami/saas-solution](https://waresix.com/layanan-kami/saas-solution) — `id`, 55 tokens, 0 env hits
4. [https://waresix.com/layanan-kami/layanan-pengangkutan-domestik](https://waresix.com/layanan-kami/layanan-pengangkutan-domestik) — `id`, 1,106 tokens, 0 env hits
5. [https://waresix.com/en](https://waresix.com/en) — `en`, 1,478 tokens, 0 env hits
6. [https://waresix.com/full-truck-load-adalah](https://waresix.com/full-truck-load-adalah) — `id`, 729 tokens, 0 env hits
7. [https://waresix.com/isms-policy](https://waresix.com/isms-policy) — `id`, 190 tokens, 0 env hits
8. [https://waresix.com/karir](https://waresix.com/karir) — `id`, 402 tokens, 2 env hits — keywords: `air`×2
9. [https://waresix.com/layanan-kami/pengiriman-alat-berat](https://waresix.com/layanan-kami/pengiriman-alat-berat) — `id`, 58 tokens, 0 env hits
10. [https://waresix.com/layanan-kami/jadi-mitra-kami](https://waresix.com/layanan-kami/jadi-mitra-kami) — `id`, 222 tokens, 0 env hits
11. [https://waresix.com/tentang-kami](https://waresix.com/tentang-kami) — `id`, 388 tokens, 0 env hits
12. [https://waresix.com/hubungi-kami](https://waresix.com/hubungi-kami) — `id`, 234 tokens, 0 env hits
13. [https://waresix.com/jadi-mitra-kami](https://waresix.com/jadi-mitra-kami) — `id`, 222 tokens, 0 env hits
14. [https://waresix.com/cold-chain-logistik-adalah](https://waresix.com/cold-chain-logistik-adalah) — `id`, 750 tokens, 0 env hits
15. [https://waresix.com/berita](https://waresix.com/berita) — `id`, 475 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `air` × 2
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
