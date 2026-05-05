# Word Count Report: https://www.rumahgroup.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,178
- **env_word_count:** 132
- **env_orientation_raw:** 2.55%

## Multi-language alternates declared by site

- `en` → [https://rumahgroup.com/](https://rumahgroup.com/)

## Sources cited (pages crawled)

1. [https://rumahgroup.com/](https://rumahgroup.com/) — `en`, 462 tokens, 8 env hits — keywords: `sustainable`×2, `climate`×2, `environment`×1, `environmentally-focused`×1, `carbon`×1, `sustainability`×1
2. [https://rumahgroup.com/esg-commitment](https://rumahgroup.com/esg-commitment) — `en`, 236 tokens, 4 env hits — keywords: `sustainability`×1, `environmental`×1, `environment`×1, `climate`×1
3. [https://rumahgroup.com/home](https://rumahgroup.com/home) — `en`, 462 tokens, 8 env hits — keywords: `sustainable`×2, `climate`×2, `environment`×1, `environmentally-focused`×1, `carbon`×1, `sustainability`×1
4. [https://rumahgroup.com/ocean-partners](https://rumahgroup.com/ocean-partners) — `en`, 1,296 tokens, 46 env hits — keywords: `conservation`×19, `sustainable`×10, `ecological`×4, `climate`×2, `conserves`×2, `environment`×2, `environmental`×2, `conserving`×1, `natural`×1, `carbon`×1, `preserve`×1, `waters`×1
5. [https://rumahgroup.com/funding-ocean-protection](https://rumahgroup.com/funding-ocean-protection) — `en`, 259 tokens, 5 env hits — keywords: `conservation`×4, `waters`×1
6. [https://rumahgroup.com/news](https://rumahgroup.com/news) — `en`, 1,747 tokens, 45 env hits — keywords: `climate`×11, `sustainable`×7, `conservation`×5, `environment`×4, `water`×3, `recycling`×2, `sustainability`×2, `waters`×2, `waste4change`×1, `eco-friendly`×1, `natural`×1, `waste`×1, `carbon`×1, `environmentally`×1, `preserving`×1, `recycleright`×1, `pollution`×1
7. [https://rumahgroup.com/ocean-grants](https://rumahgroup.com/ocean-grants) — `en`, 175 tokens, 8 env hits — keywords: `conservation`×6, `climate`×1, `pollution`×1
8. [https://rumahgroup.com/ocean](https://rumahgroup.com/ocean) — `en`, 259 tokens, 5 env hits — keywords: `conservation`×4, `waters`×1
9. [https://rumahgroup.com/team](https://rumahgroup.com/team) — `en`, 282 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
10. [https://rumahgroup.com/about-us/stanley-tan](https://rumahgroup.com/about-us/stanley-tan) — `?`, 0 tokens, 0 env hits
11. [https://rumahgroup.com/about-us/kathlyn-tan](https://rumahgroup.com/about-us/kathlyn-tan) — `?`, 0 tokens, 0 env hits
12. [https://rumahgroup.com/about-us/thomas-riber-knudsen](https://rumahgroup.com/about-us/thomas-riber-knudsen) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `conservation` × 38
- `sustainable` × 23
- `climate` × 19
- `environment` × 9
- `sustainability` × 6
- `waters` × 5
- `carbon` × 4
- `ecological` × 4
- `environmental` × 3
- `water` × 3
- `environmentally-focused` × 2
- `natural` × 2
- `conserves` × 2
- `recycling` × 2
- `pollution` × 2
- `conserving` × 1
- `preserve` × 1
- `waste4change` × 1
- `eco-friendly` × 1
- `waste` × 1
- `environmentally` × 1
- `preserving` × 1
- `recycleright` × 1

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
