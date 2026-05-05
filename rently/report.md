# Word Count Report: https://www.rently.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,787
- **env_word_count:** 12
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://rently.sg/](https://rently.sg/)

## Sources cited (pages crawled)

1. [https://rently.sg/](https://rently.sg/) — `en`, 1,496 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
2. [https://rently.sg/stories/jm-faz-turned-their-loss-into-mission](https://rently.sg/stories/jm-faz-turned-their-loss-into-mission) — `en`, 1,466 tokens, 0 env hits
3. [https://rently.sg/newsroom](https://rently.sg/newsroom) — `en`, 452 tokens, 1 env hits — keywords: `environment`×1
4. [https://rently.sg/earn-rewards](https://rently.sg/earn-rewards) — `en`, 1,672 tokens, 0 env hits
5. [https://rently.sg/stories](https://rently.sg/stories) — `en`, 835 tokens, 0 env hits
6. [https://rently.sg/blog](https://rently.sg/blog) — `en`, 805 tokens, 3 env hits — keywords: `air`×2, `environment`×1
7. [https://rently.sg/delay-rent](https://rently.sg/delay-rent) — `en`, 849 tokens, 0 env hits
8. [https://rently.sg/lower-move-in-costs](https://rently.sg/lower-move-in-costs) — `en`, 1,039 tokens, 0 env hits
9. [https://rently.sg/crescendas](https://rently.sg/crescendas) — `en`, 210 tokens, 0 env hits
10. [https://rently.sg/stories/creative-cautions-cleaning-obssessed](https://rently.sg/stories/creative-cautions-cleaning-obssessed) — `en`, 895 tokens, 0 env hits
11. [https://rently.sg/stories/from-accountant-to-agent-summers-journey-a-rental-scam-cautionary-tale](https://rently.sg/stories/from-accountant-to-agent-summers-journey-a-rental-scam-cautionary-tale) — `en`, 1,007 tokens, 0 env hits
12. [https://rently.sg/stories/from-swiss-alps-to-singapore-hdbs-a-rent-tastic-journey-with-marion-and-dominic](https://rently.sg/stories/from-swiss-alps-to-singapore-hdbs-a-rent-tastic-journey-with-marion-and-dominic) — `en`, 1,548 tokens, 1 env hits — keywords: `water`×1
13. [https://rently.sg/stories/habyts-jonathan-wong-on-co-living-creativity-and-missing-persons](https://rently.sg/stories/habyts-jonathan-wong-on-co-living-creativity-and-missing-persons) — `en`, 1,325 tokens, 2 env hits — keywords: `water`×1, `recharge`×1
14. [https://rently.sg/stories/rental-horror-stories-mushrooms-cheating-exes-and-the-wild-world-of-singapore-rentals](https://rently.sg/stories/rental-horror-stories-mushrooms-cheating-exes-and-the-wild-world-of-singapore-rentals) — `en`, 1,516 tokens, 3 env hits — keywords: `water`×2, `toxic`×1
15. [https://rently.sg/solutions/rently-pay](https://rently.sg/solutions/rently-pay) — `en`, 1,672 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 4
- `environment` × 3
- `air` × 2
- `natural` × 1
- `recharge` × 1
- `toxic` × 1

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
