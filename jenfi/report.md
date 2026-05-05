# Word Count Report: https://www.jenfi.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id, vi, scn, my (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,658
- **env_word_count:** 8
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://jenfi.com/](https://jenfi.com/)
- `id` → [https://jenfi.com/id/](https://jenfi.com/id/)
- `vi` → [https://jenfi.com/vi/](https://jenfi.com/vi/)
- `scn` → [https://jenfi.com/scn/](https://jenfi.com/scn/)
- `my` → [https://jenfi.com/my/](https://jenfi.com/my/)

## Sources cited (pages crawled)

1. [https://jenfi.com/](https://jenfi.com/) — `en`, 1,099 tokens, 0 env hits
2. [https://jenfi.com/about-us](https://jenfi.com/about-us) — `en`, 480 tokens, 1 env hits — keywords: `environment`×1
3. [https://jenfi.com/vi/about](https://jenfi.com/vi/about) — `vi`, 540 tokens, 2 env hits — keywords: `môi trường`×1, `nước`×1
4. [https://jenfi.com/blog](https://jenfi.com/blog) — `en`, 834 tokens, 4 env hits — keywords: `climate`×4
5. [https://jenfi.com/boost](https://jenfi.com/boost) — `en`, 629 tokens, 0 env hits
6. [https://jenfi.com/saas](https://jenfi.com/saas) — `en`, 417 tokens, 0 env hits
7. [https://jenfi.com/referral-program](https://jenfi.com/referral-program) — `en`, 472 tokens, 0 env hits
8. [https://jenfi.com/scn](https://jenfi.com/scn) — `en`, 307 tokens, 0 env hits
9. [https://jenfi.com/e-commerce](https://jenfi.com/e-commerce) — `en`, 448 tokens, 0 env hits
10. [https://jenfi.com/partner-with-jenfi](https://jenfi.com/partner-with-jenfi) — `en`, 357 tokens, 0 env hits
11. [https://jenfi.com/vi](https://jenfi.com/vi) — `vi`, 1,208 tokens, 1 env hits — keywords: `nước`×1
12. [https://jenfi.com/id](https://jenfi.com/id) — `id`, 701 tokens, 0 env hits
13. [https://jenfi.com/my](https://jenfi.com/my) — `id`, 1,057 tokens, 0 env hits
14. [https://jenfi.com/obtaining-a-companys-financial-statements-in-singapore](https://jenfi.com/obtaining-a-companys-financial-statements-in-singapore) — `en`, 845 tokens, 0 env hits
15. [https://jenfi.com/flexible-work-arrangements-balancing-productivity-and-well-being](https://jenfi.com/flexible-work-arrangements-balancing-productivity-and-well-being) — `en`, 1,264 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 4
- `nước` × 2
- `environment` × 1
- `môi trường` × 1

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
