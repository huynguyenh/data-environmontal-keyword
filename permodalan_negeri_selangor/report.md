# Word Count Report: https://www.pnsb.com.my

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,114
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://pnsb.com.my/](https://pnsb.com.my/)

## Sources cited (pages crawled)

1. [https://pnsb.com.my/](https://pnsb.com.my/) — `id`, 378 tokens, 0 env hits
2. [https://pnsb.com.my/modal-teroka](https://pnsb.com.my/modal-teroka) — `id`, 522 tokens, 0 env hits
3. [https://pnsb.com.my/kebajikan](https://pnsb.com.my/kebajikan) — `id`, 171 tokens, 0 env hits
4. [https://pnsb.com.my/pendidikan-kesihatan](https://pnsb.com.my/pendidikan-kesihatan) — `id`, 155 tokens, 0 env hits
5. [https://pnsb.com.my/tanggungjawab-sosial-korporat](https://pnsb.com.my/tanggungjawab-sosial-korporat) — `id`, 218 tokens, 0 env hits
6. [https://pnsb.com.my/majlis-pelancaran-identiti-korporat-baharu-pnsb](https://pnsb.com.my/majlis-pelancaran-identiti-korporat-baharu-pnsb) — `id`, 199 tokens, 0 env hits
7. [https://pnsb.com.my/infor-korporat](https://pnsb.com.my/infor-korporat) — `id`, 927 tokens, 0 env hits
8. [https://pnsb.com.my/pnsb-insurance-brokers-pib](https://pnsb.com.my/pnsb-insurance-brokers-pib) — `id`, 159 tokens, 0 env hits
9. [https://pnsb.com.my/sukan](https://pnsb.com.my/sukan) — `id`, 146 tokens, 0 env hits
10. [https://pnsb.com.my/aero-angkasa](https://pnsb.com.my/aero-angkasa) — `id`, 204 tokens, 0 env hits
11. [https://pnsb.com.my/alam-sekitar](https://pnsb.com.my/alam-sekitar) — `id`, 142 tokens, 0 env hits
12. [https://pnsb.com.my/hubungi-kami](https://pnsb.com.my/hubungi-kami) — `id`, 192 tokens, 0 env hits
13. [https://pnsb.com.my/berita](https://pnsb.com.my/berita) — `id`, 187 tokens, 0 env hits
14. [https://pnsb.com.my/idaman](https://pnsb.com.my/idaman) — `id`, 164 tokens, 0 env hits
15. [https://pnsb.com.my/integriti-governans](https://pnsb.com.my/integriti-governans) — `id`, 350 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
