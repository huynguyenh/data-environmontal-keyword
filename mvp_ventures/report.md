# Word Count Report: https://www.mvp-vc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 7,850
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Sources cited (pages crawled)

1. [https://mvp-vc.com/](https://mvp-vc.com/) — `en`, 1,015 tokens, 0 env hits
2. [https://mvp-vc.com/team-member/jonathan-edelman](https://mvp-vc.com/team-member/jonathan-edelman) — `en`, 388 tokens, 0 env hits
3. [https://mvp-vc.com/story](https://mvp-vc.com/story) — `ca`, 1,189 tokens, 0 env hits
4. [https://mvp-vc.com/team-member/weston-moyer](https://mvp-vc.com/team-member/weston-moyer) — `en`, 631 tokens, 0 env hits
5. [https://mvp-vc.com/team-member/kevin-he](https://mvp-vc.com/team-member/kevin-he) — `en`, 179 tokens, 0 env hits
6. [https://mvp-vc.com/blog](https://mvp-vc.com/blog) — `en`, 81 tokens, 0 env hits
7. [https://mvp-vc.com/team-member/matt](https://mvp-vc.com/team-member/matt) — `en`, 473 tokens, 0 env hits
8. [https://mvp-vc.com/team-member/jason-mintz](https://mvp-vc.com/team-member/jason-mintz) — `en`, 546 tokens, 0 env hits
9. [https://mvp-vc.com/team-member/kevin-fong](https://mvp-vc.com/team-member/kevin-fong) — `en`, 771 tokens, 0 env hits
10. [https://mvp-vc.com/team-member/david-fried](https://mvp-vc.com/team-member/david-fried) — `en`, 365 tokens, 0 env hits
11. [https://mvp-vc.com/team-member/gray-kinsella](https://mvp-vc.com/team-member/gray-kinsella) — `en`, 430 tokens, 0 env hits
12. [https://mvp-vc.com/team](https://mvp-vc.com/team) — `en`, 154 tokens, 0 env hits
13. [https://mvp-vc.com/team-member/andre-de-baubigny](https://mvp-vc.com/team-member/andre-de-baubigny) — `en`, 584 tokens, 0 env hits
14. [https://mvp-vc.com/team-member/nico-besselaar](https://mvp-vc.com/team-member/nico-besselaar) — `en`, 571 tokens, 1 env hits — keywords: `environments`×1
15. [https://mvp-vc.com/team-member/daniel](https://mvp-vc.com/team-member/daniel) — `en`, 473 tokens, 2 env hits — keywords: `energy`×1, `environmental`×1

## Env-word breakdown (matched, in original language)

- `environments` × 1
- `energy` × 1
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
