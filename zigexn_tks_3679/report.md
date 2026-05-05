# Word Count Report: https://www.zigexn.co.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 12,467
- **env_word_count:** 12
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `ja` → [https://zigexn.co.jp/](https://zigexn.co.jp/)

## Sources cited (pages crawled)

1. [https://zigexn.co.jp/](https://zigexn.co.jp/) — `ja`, 829 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://zigexn.co.jp/ir/esg](https://zigexn.co.jp/ir/esg) — `ja`, 781 tokens, 3 env hits — keywords: `environment`×2, `sustainability`×1
3. [https://zigexn.co.jp/about/group](https://zigexn.co.jp/about/group) — `ja`, 719 tokens, 0 env hits
4. [https://zigexn.co.jp/about](https://zigexn.co.jp/about) — `ja`, 714 tokens, 0 env hits
5. [https://zigexn.co.jp/ir/esg/esg-e](https://zigexn.co.jp/ir/esg/esg-e) — `ja`, 922 tokens, 1 env hits — keywords: `environment`×1
6. [https://zigexn.co.jp/ir/esg/esg-s](https://zigexn.co.jp/ir/esg/esg-s) — `ja`, 999 tokens, 0 env hits
7. [https://zigexn.co.jp/about/management_team](https://zigexn.co.jp/about/management_team) — `ja`, 760 tokens, 0 env hits
8. [https://zigexn.co.jp/about/company](https://zigexn.co.jp/about/company) — `ja`, 773 tokens, 0 env hits
9. [https://zigexn.co.jp/about/awards](https://zigexn.co.jp/about/awards) — `ja`, 1,062 tokens, 0 env hits
10. [https://zigexn.co.jp/ir/esg/esg-g](https://zigexn.co.jp/ir/esg/esg-g) — `ja`, 846 tokens, 0 env hits
11. [https://zigexn.co.jp/sustainability](https://zigexn.co.jp/sustainability) — `ja`, 916 tokens, 7 env hits — keywords: `sustainability`×7
12. [https://zigexn.co.jp/external_transmission_policy](https://zigexn.co.jp/external_transmission_policy) — `ja`, 823 tokens, 0 env hits
13. [https://zigexn.co.jp/about/history](https://zigexn.co.jp/about/history) — `ja`, 808 tokens, 0 env hits
14. [https://zigexn.co.jp/sustainability/3x3](https://zigexn.co.jp/sustainability/3x3) — `ja`, 731 tokens, 0 env hits
15. [https://zigexn.co.jp/about/philosophy](https://zigexn.co.jp/about/philosophy) — `ja`, 784 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 9
- `environment` × 3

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
