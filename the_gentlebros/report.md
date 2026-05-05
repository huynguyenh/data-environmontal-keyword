# Word Count Report: https://www.thegentlebros.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,849
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://thegentlebros.com/](https://thegentlebros.com/)

## Sources cited (pages crawled)

1. [https://thegentlebros.com/](https://thegentlebros.com/) — `en`, 440 tokens, 0 env hits
2. [https://thegentlebros.com/about-us](https://thegentlebros.com/about-us) — `en`, 151 tokens, 1 env hits — keywords: `environment`×1
3. [https://thegentlebros.com/catquest](https://thegentlebros.com/catquest) — `en`, 349 tokens, 0 env hits
4. [https://thegentlebros.com/catquest/presskit](https://thegentlebros.com/catquest/presskit) — `en`, 279 tokens, 0 env hits
5. [https://thegentlebros.com/support](https://thegentlebros.com/support) — `en`, 200 tokens, 0 env hits
6. [https://thegentlebros.com/slashyhero/presskit](https://thegentlebros.com/slashyhero/presskit) — `en`, 214 tokens, 0 env hits
7. [https://thegentlebros.com/catquest2/presskit](https://thegentlebros.com/catquest2/presskit) — `en`, 245 tokens, 0 env hits
8. [https://thegentlebros.com/physical-release-cat-quest-pawsome-pack-is-out](https://thegentlebros.com/physical-release-cat-quest-pawsome-pack-is-out) — `en`, 123 tokens, 0 env hits
9. [https://thegentlebros.com/blog](https://thegentlebros.com/blog) — `en`, 499 tokens, 0 env hits
10. [https://thegentlebros.com/slashyhero](https://thegentlebros.com/slashyhero) — `en`, 187 tokens, 0 env hits
11. [https://thegentlebros.com/making-sequel-postmortem-cat-quest-2](https://thegentlebros.com/making-sequel-postmortem-cat-quest-2) — `en`, 1,844 tokens, 1 env hits — keywords: `waters`×1
12. [https://thegentlebros.com/introducing-the-third-installment-in-the-cat-quest-series-cat-quest-pirates-of-the-purribean](https://thegentlebros.com/introducing-the-third-installment-in-the-cat-quest-series-cat-quest-pirates-of-the-purribean) — `en`, 310 tokens, 0 env hits
13. [https://thegentlebros.com/giveaway-terms-and-conditions](https://thegentlebros.com/giveaway-terms-and-conditions) — `en`, 245 tokens, 0 env hits
14. [https://thegentlebros.com/catquest2](https://thegentlebros.com/catquest2) — `en`, 239 tokens, 0 env hits
15. [https://thegentlebros.com/the-gentlebros-is-leveling-up](https://thegentlebros.com/the-gentlebros-is-leveling-up) — `en`, 524 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1
- `waters` × 1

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
