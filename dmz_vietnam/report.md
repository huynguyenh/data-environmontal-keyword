# Word Count Report: https://www.dmzventuresvietnam.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,284
- **env_word_count:** 4
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://dmzventuresvietnam.com/](https://dmzventuresvietnam.com/)

## Sources cited (pages crawled)

1. [https://dmzventuresvietnam.com/](https://dmzventuresvietnam.com/) — `en`, 749 tokens, 0 env hits
2. [https://dmzventuresvietnam.com/about-us](https://dmzventuresvietnam.com/about-us) — `en`, 660 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://dmzventuresvietnam.com/empower](https://dmzventuresvietnam.com/empower) — `en`, 346 tokens, 0 env hits
4. [https://dmzventuresvietnam.com/b2b-tech-accelerator](https://dmzventuresvietnam.com/b2b-tech-accelerator) — `en`, 572 tokens, 1 env hits — keywords: `climate`×1
5. [https://dmzventuresvietnam.com/portfolio](https://dmzventuresvietnam.com/portfolio) — `en`, 405 tokens, 0 env hits
6. [https://dmzventuresvietnam.com/our-people](https://dmzventuresvietnam.com/our-people) — `en`, 433 tokens, 0 env hits
7. [https://dmzventuresvietnam.com/startups-visa](https://dmzventuresvietnam.com/startups-visa) — `en`, 362 tokens, 0 env hits
8. [https://dmzventuresvietnam.com/discovery](https://dmzventuresvietnam.com/discovery) — `en`, 240 tokens, 0 env hits
9. [https://dmzventuresvietnam.com/global-expand-trip](https://dmzventuresvietnam.com/global-expand-trip) — `en`, 221 tokens, 0 env hits
10. [https://dmzventuresvietnam.com/our-vc](https://dmzventuresvietnam.com/our-vc) — `en`, 141 tokens, 0 env hits
11. [https://dmzventuresvietnam.com/zone-basecamp](https://dmzventuresvietnam.com/zone-basecamp) — `en`, 459 tokens, 0 env hits
12. [https://dmzventuresvietnam.com/partnership](https://dmzventuresvietnam.com/partnership) — `en`, 187 tokens, 0 env hits
13. [https://dmzventuresvietnam.com/tu-hat-giong-den-tang-truong-nguon-von-nao-phu-hop-cho-startup-cua-ban](https://dmzventuresvietnam.com/tu-hat-giong-den-tang-truong-nguon-von-nao-phu-hop-cho-startup-cua-ban) — `vi`, 200 tokens, 0 env hits
14. [https://dmzventuresvietnam.com/10-thong-tin-startup-can-luu-tam-khi-xay-dung-pitch-deck](https://dmzventuresvietnam.com/10-thong-tin-startup-can-luu-tam-khi-xay-dung-pitch-deck) — `vi`, 1,081 tokens, 2 env hits — keywords: `môi trường`×1, `bảo vệ`×1
15. [https://dmzventuresvietnam.com/business-model](https://dmzventuresvietnam.com/business-model) — `vi`, 228 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `climate` × 1
- `môi trường` × 1
- `bảo vệ` × 1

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
