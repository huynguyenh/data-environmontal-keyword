# Word Count Report: https://www.infinid.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,899
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://infinid.id/](https://infinid.id/)

## Sources cited (pages crawled)

1. [https://infinid.id/](https://infinid.id/) — `id`, 609 tokens, 0 env hits
2. [https://infinid.id/about-us](https://infinid.id/about-us) — `en`, 272 tokens, 0 env hits
3. [https://infinid.id/syarat-ketentuan](https://infinid.id/syarat-ketentuan) — `id`, 6,488 tokens, 0 env hits
4. [https://infinid.id/cara-kerja](https://infinid.id/cara-kerja) — `id`, 322 tokens, 0 env hits
5. [https://infinid.id/kredit-pelunasan-utang](https://infinid.id/kredit-pelunasan-utang) — `id`, 325 tokens, 0 env hits
6. [https://infinid.id/infinid-aman](https://infinid.id/infinid-aman) — `id`, 157 tokens, 0 env hits
7. [https://infinid.id/pemberitahuan-privasi](https://infinid.id/pemberitahuan-privasi) — `id`, 3,620 tokens, 0 env hits
8. [https://infinid.id/cdn-cgi/l/email-protection](https://infinid.id/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
9. [https://infinid.id/blog](https://infinid.id/blog) — `id`, 52 tokens, 0 env hits
10. [https://infinid.id/bug-bounty](https://infinid.id/bug-bounty) — `en`, 106 tokens, 0 env hits
11. [https://infinid.id/how-it-works](https://infinid.id/how-it-works) — `en`, 342 tokens, 0 env hits
12. [https://infinid.id/cekaja](https://infinid.id/cekaja) — `id`, 159 tokens, 0 env hits
13. [https://infinid.id/cermati](https://infinid.id/cermati) — `id`, 150 tokens, 0 env hits
14. [https://infinid.id/hipajak](https://infinid.id/hipajak) — `id`, 152 tokens, 0 env hits
15. [https://infinid.id/majoo](https://infinid.id/majoo) — `id`, 145 tokens, 0 env hits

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
