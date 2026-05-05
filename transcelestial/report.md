# Word Count Report: https://www.transcelestial.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,533
- **env_word_count:** 46
- **env_orientation_raw:** 0.24%

## Multi-language alternates declared by site

- `en` → [https://transcelestial.com/](https://transcelestial.com/)

## Sources cited (pages crawled)

1. [https://transcelestial.com/](https://transcelestial.com/) — `en`, 1,091 tokens, 2 env hits — keywords: `environments`×1, `environmental`×1
2. [https://transcelestial.com/ethical-business-practice-policy](https://transcelestial.com/ethical-business-practice-policy) — `en`, 1,687 tokens, 2 env hits — keywords: `environments`×1, `environmental`×1
3. [https://transcelestial.com/internet-service-providers](https://transcelestial.com/internet-service-providers) — `en`, 1,530 tokens, 4 env hits — keywords: `environment`×2, `environments`×1, `environmental`×1
4. [https://transcelestial.com/disaster-recovery-solutions](https://transcelestial.com/disaster-recovery-solutions) — `en`, 1,257 tokens, 3 env hits — keywords: `solar`×1, `environments`×1, `environmental`×1
5. [https://transcelestial.com/demo](https://transcelestial.com/demo) — `en`, 989 tokens, 2 env hits — keywords: `environments`×1, `environmental`×1
6. [https://transcelestial.com/news](https://transcelestial.com/news) — `en`, 1,351 tokens, 2 env hits — keywords: `environments`×1, `environmental`×1
7. [https://transcelestial.com/ports-logistics](https://transcelestial.com/ports-logistics) — `en`, 1,415 tokens, 10 env hits — keywords: `environment`×4, `environments`×3, `sustainability`×1, `emissions`×1, `environmental`×1
8. [https://transcelestial.com/centauri-plus](https://transcelestial.com/centauri-plus) — `en`, 1,258 tokens, 2 env hits — keywords: `environments`×1, `environmental`×1
9. [https://transcelestial.com/call](https://transcelestial.com/call) — `en`, 989 tokens, 2 env hits — keywords: `environments`×1, `environmental`×1
10. [https://transcelestial.com/mobile-operators](https://transcelestial.com/mobile-operators) — `en`, 1,482 tokens, 3 env hits — keywords: `environments`×2, `environmental`×1
11. [https://transcelestial.com/hybrid](https://transcelestial.com/hybrid) — `en`, 852 tokens, 1 env hits — keywords: `preserving`×1
12. [https://transcelestial.com/centauri25g](https://transcelestial.com/centauri25g) — `en`, 1,397 tokens, 2 env hits — keywords: `environments`×1, `environmental`×1
13. [https://transcelestial.com/centauri-wireless-laser-comms](https://transcelestial.com/centauri-wireless-laser-comms) — `en`, 1,742 tokens, 5 env hits — keywords: `environments`×3, `environmental`×2
14. [https://transcelestial.com/education](https://transcelestial.com/education) — `en`, 1,394 tokens, 4 env hits — keywords: `environment`×2, `environments`×1, `environmental`×1
15. [https://transcelestial.com/partners](https://transcelestial.com/partners) — `en`, 1,099 tokens, 2 env hits — keywords: `environments`×1, `environmental`×1

## Env-word breakdown (matched, in original language)

- `environments` × 19
- `environmental` × 15
- `environment` × 8
- `solar` × 1
- `sustainability` × 1
- `emissions` × 1
- `preserving` × 1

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
