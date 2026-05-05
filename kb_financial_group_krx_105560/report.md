# Word Count Report: https://www.kbfg.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 7,519
- **env_word_count:** 133
- **env_orientation_raw:** 1.77%

## Sources cited (pages crawled)

1. [https://kbfg.com/](https://kbfg.com/) — `unknown`, 0 tokens, 0 env hits
2. [https://kbfg.com/kor/about/group/info.htm](https://kbfg.com/kor/about/group/info.htm) — `mixed`, 296 tokens, 0 env hits
3. [https://kbfg.com/kor/esg/strategy/info.htm](https://kbfg.com/kor/esg/strategy/info.htm) — `ko`, 233 tokens, 4 env hits — keywords: `environment`×4
4. [https://kbfg.com/eng/about/group/info.htm](https://kbfg.com/eng/about/group/info.htm) — `en`, 568 tokens, 3 env hits — keywords: `sustainability`×2, `environment`×1
5. [https://kbfg.com/eng/esg/strategy/info.htm](https://kbfg.com/eng/esg/strategy/info.htm) — `en`, 952 tokens, 40 env hits — keywords: `environment`×11, `environmental`×6, `carbon`×5, `emissions`×4, `climate`×4, `sustainable`×3, `sustainability`×2, `emission`×2, `eco-friendly`×2, `environmentally`×1
6. [https://kbfg.com/idn/about/group/info.htm](https://kbfg.com/idn/about/group/info.htm) — `id`, 615 tokens, 0 env hits
7. [https://kbfg.com/idn/esg/strategy/info.htm](https://kbfg.com/idn/esg/strategy/info.htm) — `id`, 992 tokens, 0 env hits
8. [https://kbfg.com/jpn/about/group/info.htm](https://kbfg.com/jpn/about/group/info.htm) — `en`, 298 tokens, 2 env hits — keywords: `sustainability`×2
9. [https://kbfg.com/jpn/esg/strategy/info.htm](https://kbfg.com/jpn/esg/strategy/info.htm) — `en`, 796 tokens, 40 env hits — keywords: `environment`×11, `environmental`×6, `carbon`×5, `emissions`×4, `climate`×4, `sustainable`×3, `sustainability`×2, `emission`×2, `eco-friendly`×2, `environmentally`×1
10. [https://kbfg.com/chn/about/group/info.htm](https://kbfg.com/chn/about/group/info.htm) — `en`, 304 tokens, 2 env hits — keywords: `sustainability`×2
11. [https://kbfg.com/chn/esg/strategy/info.htm](https://kbfg.com/chn/esg/strategy/info.htm) — `en`, 790 tokens, 40 env hits — keywords: `environment`×11, `environmental`×6, `carbon`×5, `emissions`×4, `climate`×4, `sustainable`×3, `sustainability`×2, `emission`×2, `eco-friendly`×2, `environmentally`×1
12. [https://kbfg.com/kor/about/group/value.htm](https://kbfg.com/kor/about/group/value.htm) — `ko`, 191 tokens, 0 env hits
13. [https://kbfg.com/kor/about/group/history/jump.htm](https://kbfg.com/kor/about/group/history/jump.htm) — `ko`, 1,055 tokens, 2 env hits — keywords: `climate`×2
14. [https://kbfg.com/kor/about/group/organization.htm](https://kbfg.com/kor/about/group/organization.htm) — `mixed`, 246 tokens, 0 env hits
15. [https://kbfg.com/kor/about/management/ceo.htm](https://kbfg.com/kor/about/management/ceo.htm) — `ko`, 183 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 38
- `environmental` × 18
- `carbon` × 15
- `climate` × 14
- `sustainability` × 12
- `emissions` × 12
- `sustainable` × 9
- `emission` × 6
- `eco-friendly` × 6
- `environmentally` × 3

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
