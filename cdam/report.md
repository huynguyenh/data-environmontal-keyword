# Word Count Report: https://cdam.co.uk

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,087
- **env_word_count:** 4
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://cdam.co.uk/](https://cdam.co.uk/)

## Sources cited (pages crawled)

1. [https://cdam.co.uk/](https://cdam.co.uk/) — `en`, 258 tokens, 0 env hits
2. [https://cdam.co.uk/about-us](https://cdam.co.uk/about-us) — `en`, 392 tokens, 2 env hits — keywords: `environment`×1, `preserve`×1
3. [https://cdam.co.uk/investment-approach](https://cdam.co.uk/investment-approach) — `en`, 748 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
4. [https://cdam.co.uk/our-team/dominique-levy](https://cdam.co.uk/our-team/dominique-levy) — `en`, 174 tokens, 0 env hits
5. [https://cdam.co.uk/insights](https://cdam.co.uk/insights) — `en`, 140 tokens, 0 env hits
6. [https://cdam.co.uk/our-team](https://cdam.co.uk/our-team) — `en`, 82 tokens, 0 env hits
7. [https://cdam.co.uk/our-team/adam-chamberlain](https://cdam.co.uk/our-team/adam-chamberlain) — `en`, 148 tokens, 0 env hits
8. [https://cdam.co.uk/our-team/scott-davies](https://cdam.co.uk/our-team/scott-davies) — `en`, 173 tokens, 0 env hits
9. [https://cdam.co.uk/regulatory-disclosures](https://cdam.co.uk/regulatory-disclosures) — `en`, 1,153 tokens, 0 env hits
10. [https://cdam.co.uk/our-team/george-chamberlain](https://cdam.co.uk/our-team/george-chamberlain) — `en`, 155 tokens, 0 env hits
11. [https://cdam.co.uk/our-team/chuck-chmura](https://cdam.co.uk/our-team/chuck-chmura) — `en`, 113 tokens, 0 env hits
12. [https://cdam.co.uk/our-team/cyrus-jahanchahi](https://cdam.co.uk/our-team/cyrus-jahanchahi) — `en`, 159 tokens, 0 env hits
13. [https://cdam.co.uk/our-team/faye-ye](https://cdam.co.uk/our-team/faye-ye) — `en`, 195 tokens, 0 env hits
14. [https://cdam.co.uk/our-team/louis-hazell](https://cdam.co.uk/our-team/louis-hazell) — `en`, 86 tokens, 0 env hits
15. [https://cdam.co.uk/our-team/emily-hopekibble](https://cdam.co.uk/our-team/emily-hopekibble) — `en`, 111 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1
- `preserve` × 1
- `sustainable` × 1
- `sustainability` × 1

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
