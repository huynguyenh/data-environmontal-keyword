# Word Count Report: https://group.trip.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,122
- **env_word_count:** 48
- **env_orientation_raw:** 0.78%

## Multi-language alternates declared by site

- `en` → [https://group.trip.com/](https://group.trip.com/)

## Sources cited (pages crawled)

1. [https://group.trip.com/](https://group.trip.com/) — `en`, 300 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://group.trip.com/about/sustainability](https://group.trip.com/about/sustainability) — `en`, 1,431 tokens, 36 env hits — keywords: `sustainability`×8, `sustainable`×8, `carbon`×8, `emissions`×7, `environmental`×2, `ecological`×2, `environmentally`×1
3. [https://group.trip.com/about/story](https://group.trip.com/about/story) — `en`, 1,204 tokens, 3 env hits — keywords: `sustainability`×1, `sustainable`×1, `air`×1
4. [https://group.trip.com/about/leadership](https://group.trip.com/about/leadership) — `en`, 112 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://group.trip.com/about/equality](https://group.trip.com/about/equality) — `en`, 2,503 tokens, 4 env hits — keywords: `environment`×3, `sustainability`×1
6. [https://group.trip.com/about/leaderdetail?title=James%20Liang](https://group.trip.com/about/leaderdetail?title=James%20Liang) — `en`, 3 tokens, 0 env hits
7. [https://group.trip.com/about/leaderdetail?title=Jane%20Sun](https://group.trip.com/about/leaderdetail?title=Jane%20Sun) — `en`, 3 tokens, 0 env hits
8. [https://group.trip.com/about/leaderdetail?title=Xing%20Xiong](https://group.trip.com/about/leaderdetail?title=Xing%20Xiong) — `en`, 3 tokens, 0 env hits
9. [https://group.trip.com/about/leaderdetail?title=Cindy%20Wang](https://group.trip.com/about/leaderdetail?title=Cindy%20Wang) — `en`, 3 tokens, 0 env hits
10. [https://group.trip.com/about/leaderdetail?title=Bo%20Sun](https://group.trip.com/about/leaderdetail?title=Bo%20Sun) — `en`, 3 tokens, 0 env hits
11. [https://group.trip.com/about/iwd](https://group.trip.com/about/iwd) — `en`, 557 tokens, 3 env hits — keywords: `environment`×2, `sustainable`×1
12. [https://group.trip.com/partners/industries/flights](https://group.trip.com/partners/industries/flights) — `unknown`, 0 tokens, 0 env hits
13. [https://group.trip.com/partners/industries/tours](https://group.trip.com/partners/industries/tours) — `unknown`, 0 tokens, 0 env hits
14. [https://group.trip.com/partners/industries/cruises](https://group.trip.com/partners/industries/cruises) — `unknown`, 0 tokens, 0 env hits
15. [https://group.trip.com/partners/industries/trains](https://group.trip.com/partners/industries/trains) — `unknown`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 11
- `sustainability` × 11
- `carbon` × 8
- `emissions` × 7
- `environment` × 5
- `environmental` × 2
- `ecological` × 2
- `environmentally` × 1
- `air` × 1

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
