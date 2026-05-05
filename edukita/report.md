# Word Count Report: https://www.edukita.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,942
- **env_word_count:** 9
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://edukita.com/](https://edukita.com/)

## Sources cited (pages crawled)

1. [https://edukita.com/](https://edukita.com/) — `en`, 928 tokens, 3 env hits — keywords: `environment`×3
2. [https://edukita.com/early-childhood-development](https://edukita.com/early-childhood-development) — `en`, 12 tokens, 0 env hits
3. [https://edukita.com/blog-socialmedia](https://edukita.com/blog-socialmedia) — `id`, 707 tokens, 0 env hits
4. [https://edukita.com/professional-upskilling](https://edukita.com/professional-upskilling) — `en`, 1,000 tokens, 0 env hits
5. [https://edukita.com/english-with-native-speakers](https://edukita.com/english-with-native-speakers) — `en`, 1,464 tokens, 3 env hits — keywords: `environment`×3
6. [https://edukita.com/japanese-mathematics](https://edukita.com/japanese-mathematics) — `en`, 1,939 tokens, 3 env hits — keywords: `environment`×3
7. [https://edukita.com/post/platform-belajar-bahasa-inggris-lewat-game-untuk-anak-anak](https://edukita.com/post/platform-belajar-bahasa-inggris-lewat-game-untuk-anak-anak) — `id`, 859 tokens, 0 env hits
8. [https://edukita.com/blog-socialmedia/categories/edukasi](https://edukita.com/blog-socialmedia/categories/edukasi) — `id`, 634 tokens, 0 env hits
9. [https://edukita.com/blog-socialmedia/categories/tutorial](https://edukita.com/blog-socialmedia/categories/tutorial) — `id`, 50 tokens, 0 env hits
10. [https://edukita.com/blog-socialmedia/categories/tips](https://edukita.com/blog-socialmedia/categories/tips) — `id`, 331 tokens, 0 env hits
11. [https://edukita.com/post/manfaat-belajar-online-bagi-anak-yang-penting-diketahui](https://edukita.com/post/manfaat-belajar-online-bagi-anak-yang-penting-diketahui) — `id`, 814 tokens, 0 env hits
12. [https://edukita.com/post/belajar-grammar-bahasa-inggris-dengan-mudah-untuk-pemula](https://edukita.com/post/belajar-grammar-bahasa-inggris-dengan-mudah-untuk-pemula) — `id`, 714 tokens, 0 env hits
13. [https://edukita.com/post/gaya-belajar-anak-dan-cara-mengembangkannya-secara-individual](https://edukita.com/post/gaya-belajar-anak-dan-cara-mengembangkannya-secara-individual) — `id`, 932 tokens, 0 env hits
14. [https://edukita.com/post/cara-meningkatkan-konsentrasi-belajar-pada-anak-tanpa-memaksa](https://edukita.com/post/cara-meningkatkan-konsentrasi-belajar-pada-anak-tanpa-memaksa) — `id`, 824 tokens, 0 env hits
15. [https://edukita.com/post/masih-amatir-berbahasa-inggris-simak-cara-belajar-bahasa-inggris-untuk-pemula-ini](https://edukita.com/post/masih-amatir-berbahasa-inggris-simak-cara-belajar-bahasa-inggris-untuk-pemula-ini) — `id`, 734 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 9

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
