# Word Count Report: https://www.beamspace.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,617
- **env_word_count:** 1
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://www.beamspace.com/my](https://www.beamspace.com/my)

## Sources cited (pages crawled)

1. [https://beamspace.com/sg](https://beamspace.com/sg) — `en`, 4,864 tokens, 1 env hits — keywords: `energy`×1
2. [https://beamspace.com/sg/about](https://beamspace.com/sg/about) — `en`, 2,193 tokens, 0 env hits
3. [https://beamspace.com/my/about](https://beamspace.com/my/about) — `en`, 2,045 tokens, 0 env hits
4. [https://beamspace.com/user/schedule?plan=15sf](https://beamspace.com/user/schedule?plan=15sf) — `en`, 39 tokens, 0 env hits
5. [https://beamspace.com/user/schedule?plan=50sf](https://beamspace.com/user/schedule?plan=50sf) — `en`, 39 tokens, 0 env hits
6. [https://beamspace.com/sg/sitemap](https://beamspace.com/sg/sitemap) — `en`, 864 tokens, 0 env hits
7. [https://beamspace.com/user/schedule](https://beamspace.com/user/schedule) — `en`, 39 tokens, 0 env hits
8. [https://beamspace.com/sg/personal/decluttering](https://beamspace.com/sg/personal/decluttering) — `en`, 1,572 tokens, 0 env hits
9. [https://beamspace.com/sg/personal/student-storage](https://beamspace.com/sg/personal/student-storage) — `en`, 1,555 tokens, 0 env hits
10. [https://beamspace.com/user/schedule?plan=100sf](https://beamspace.com/user/schedule?plan=100sf) — `en`, 39 tokens, 0 env hits
11. [https://beamspace.com/sg/quote](https://beamspace.com/sg/quote) — `en`, 859 tokens, 0 env hits
12. [https://beamspace.com/sg/business/office-furniture](https://beamspace.com/sg/business/office-furniture) — `en`, 1,040 tokens, 0 env hits
13. [https://beamspace.com/sg/pricing](https://beamspace.com/sg/pricing) — `en`, 3,864 tokens, 0 env hits
14. [https://beamspace.com/user/schedule?plan=115sf](https://beamspace.com/user/schedule?plan=115sf) — `en`, 39 tokens, 0 env hits
15. [https://beamspace.com/sg/personal/temporary-storage](https://beamspace.com/sg/personal/temporary-storage) — `en`, 1,566 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 1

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
