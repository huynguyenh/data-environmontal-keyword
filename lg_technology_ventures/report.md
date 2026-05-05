# Word Count Report: https://www.lgtechventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,236
- **env_word_count:** 14
- **env_orientation_raw:** 0.43%

## Multi-language alternates declared by site

- `en` → [https://lgtechventures.com/](https://lgtechventures.com/)

## Sources cited (pages crawled)

1. [https://lgtechventures.com/](https://lgtechventures.com/) — `en`, 655 tokens, 1 env hits — keywords: `energy`×1
2. [https://lgtechventures.com/krishna-ramachandran](https://lgtechventures.com/krishna-ramachandran) — `en`, 153 tokens, 0 env hits
3. [https://lgtechventures.com/hyeonjeong-son](https://lgtechventures.com/hyeonjeong-son) — `en`, 201 tokens, 0 env hits
4. [https://lgtechventures.com/yoonsung-jung](https://lgtechventures.com/yoonsung-jung) — `en`, 144 tokens, 0 env hits
5. [https://lgtechventures.com/dong-su-kim-phd](https://lgtechventures.com/dong-su-kim-phd) — `en`, 308 tokens, 2 env hits — keywords: `energy`×1, `air`×1
6. [https://lgtechventures.com/taehwan-lee](https://lgtechventures.com/taehwan-lee) — `en`, 181 tokens, 0 env hits
7. [https://lgtechventures.com/team](https://lgtechventures.com/team) — `en`, 158 tokens, 0 env hits
8. [https://lgtechventures.com/youngjun-kong](https://lgtechventures.com/youngjun-kong) — `en`, 107 tokens, 0 env hits
9. [https://lgtechventures.com/frederick-dopfel](https://lgtechventures.com/frederick-dopfel) — `en`, 185 tokens, 0 env hits
10. [https://lgtechventures.com/seonghwan-lee](https://lgtechventures.com/seonghwan-lee) — `en`, 183 tokens, 4 env hits — keywords: `energy`×2, `sustainable`×1, `water`×1
11. [https://lgtechventures.com/mark-kim](https://lgtechventures.com/mark-kim) — `en`, 140 tokens, 2 env hits — keywords: `energy`×2
12. [https://lgtechventures.com/sungmin-kim](https://lgtechventures.com/sungmin-kim) — `en`, 173 tokens, 0 env hits
13. [https://lgtechventures.com/robert-mcintyre](https://lgtechventures.com/robert-mcintyre) — `en`, 213 tokens, 2 env hits — keywords: `energy`×2
14. [https://lgtechventures.com/jinha-kim](https://lgtechventures.com/jinha-kim) — `en`, 272 tokens, 0 env hits
15. [https://lgtechventures.com/portfolio](https://lgtechventures.com/portfolio) — `en`, 163 tokens, 3 env hits — keywords: `energy`×3

## Env-word breakdown (matched, in original language)

- `energy` × 11
- `air` × 1
- `sustainable` × 1
- `water` × 1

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
