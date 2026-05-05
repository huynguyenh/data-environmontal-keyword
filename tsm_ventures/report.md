# Word Count Report: https://tsmventures.net

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,440
- **env_word_count:** 1
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://tsmventures.net/](https://tsmventures.net/)

## Sources cited (pages crawled)

1. [https://tsmventures.net/](https://tsmventures.net/) — `en`, 198 tokens, 0 env hits
2. [https://tsmventures.net/about](https://tsmventures.net/about) — `en`, 135 tokens, 0 env hits
3. [https://tsmventures.net/investments](https://tsmventures.net/investments) — `en`, 88 tokens, 0 env hits
4. [https://tsmventures.net/sitemap](https://tsmventures.net/sitemap) — `en`, 87 tokens, 0 env hits
5. [https://tsmventures.net/real-estate](https://tsmventures.net/real-estate) — `en`, 732 tokens, 0 env hits
6. [https://tsmventures.net/our-team](https://tsmventures.net/our-team) — `en`, 123 tokens, 0 env hits
7. [https://tsmventures.net/our-team/profile/h2-jon-stewart-h2](https://tsmventures.net/our-team/profile/h2-jon-stewart-h2) — `en`, 124 tokens, 0 env hits
8. [https://tsmventures.net/our-team/profile/h2-chuck-mcreaken-h2](https://tsmventures.net/our-team/profile/h2-chuck-mcreaken-h2) — `en`, 122 tokens, 0 env hits
9. [https://tsmventures.net/our-team/profile/h2-parker-stewart-h2](https://tsmventures.net/our-team/profile/h2-parker-stewart-h2) — `en`, 116 tokens, 0 env hits
10. [https://tsmventures.net/our-team/profile/connor-stewart](https://tsmventures.net/our-team/profile/connor-stewart) — `en`, 109 tokens, 1 env hits — keywords: `environmental`×1
11. [https://tsmventures.net/our-team/profile/h2-amanda-marry-h2](https://tsmventures.net/our-team/profile/h2-amanda-marry-h2) — `en`, 113 tokens, 0 env hits
12. [https://tsmventures.net/our-team/profile/h2-lori-carter-h2](https://tsmventures.net/our-team/profile/h2-lori-carter-h2) — `en`, 111 tokens, 0 env hits
13. [https://tsmventures.net/cdn-cgi/l/email-protection](https://tsmventures.net/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
14. [https://tsmventures.net/real-estate/category/arizona](https://tsmventures.net/real-estate/category/arizona) — `en`, 233 tokens, 0 env hits
15. [https://tsmventures.net/real-estate/category/colorado](https://tsmventures.net/real-estate/category/colorado) — `en`, 149 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 1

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
