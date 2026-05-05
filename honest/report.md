# Word Count Report: https://www.honest.co.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 18,083
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `id` → [https://www.honest.co.id/](https://www.honest.co.id/)
- `en` → [https://www.honest.co.id/en](https://www.honest.co.id/en)

## Sources cited (pages crawled)

1. [https://honest.co.id/](https://honest.co.id/) — `id`, 1,284 tokens, 0 env hits
2. [https://honest.co.id/en/about-honest](https://honest.co.id/en/about-honest) — `en`, 491 tokens, 0 env hits
3. [https://honest.co.id/vulnerability-disclosure-policy](https://honest.co.id/vulnerability-disclosure-policy) — `id`, 885 tokens, 0 env hits
4. [https://honest.co.id/berita](https://honest.co.id/berita) — `id`, 901 tokens, 0 env hits
5. [https://honest.co.id/promo/restoran-makan-kartu-kredit](https://honest.co.id/promo/restoran-makan-kartu-kredit) — `id`, 997 tokens, 0 env hits
6. [https://honest.co.id/promos/honest-x-cgv-cashback-tiket](https://honest.co.id/promos/honest-x-cgv-cashback-tiket) — `id`, 4,092 tokens, 0 env hits
7. [https://honest.co.id/promos/baskin-robbins-diskon-25-persen](https://honest.co.id/promos/baskin-robbins-diskon-25-persen) — `id`, 676 tokens, 0 env hits
8. [https://honest.co.id/blog](https://honest.co.id/blog) — `id`, 706 tokens, 0 env hits
9. [https://honest.co.id/cara-mengajukan-kartu-kredit-honest](https://honest.co.id/cara-mengajukan-kartu-kredit-honest) — `id`, 431 tokens, 0 env hits
10. [https://honest.co.id/promos/paris-baguette-diskon-15-persen](https://honest.co.id/promos/paris-baguette-diskon-15-persen) — `id`, 652 tokens, 0 env hits
11. [https://honest.co.id/promo/lainnya](https://honest.co.id/promo/lainnya) — `id`, 67 tokens, 0 env hits
12. [https://honest.co.id/fitur-kartu-kredit/biaya-bulanan](https://honest.co.id/fitur-kartu-kredit/biaya-bulanan) — `id`, 319 tokens, 0 env hits
13. [https://honest.co.id/en](https://honest.co.id/en) — `en`, 1,404 tokens, 0 env hits
14. [https://honest.co.id/perjanjian-pemegang-kartu](https://honest.co.id/perjanjian-pemegang-kartu) — `id`, 4,120 tokens, 0 env hits
15. [https://honest.co.id/promos](https://honest.co.id/promos) — `id`, 1,058 tokens, 0 env hits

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
