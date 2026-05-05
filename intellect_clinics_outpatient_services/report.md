# Word Count Report: https://www.intellect.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,871
- **env_word_count:** 8
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://intellect.co/](https://intellect.co/)
- `ja` → [http://jp.intellect.co/](http://jp.intellect.co/)

## Sources cited (pages crawled)

1. [https://intellect.co/](https://intellect.co/) — `en`, 923 tokens, 0 env hits
2. [https://intellect.co/about-us](https://intellect.co/about-us) — `en`, 330 tokens, 0 env hits
3. [https://intellect.co/our-impact](https://intellect.co/our-impact) — `en`, 738 tokens, 0 env hits
4. [https://intellect.co/user-rights-responsibilities](https://intellect.co/user-rights-responsibilities) — `en`, 630 tokens, 1 env hits — keywords: `environment`×1
5. [https://intellect.co/read/impact-of-mental-health-on-assuring-accuracy-and-precision-of-work-in-the-manufacturing-and-logistics-industry](https://intellect.co/read/impact-of-mental-health-on-assuring-accuracy-and-precision-of-work-in-the-manufacturing-and-logistics-industry) — `en`, 477 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://intellect.co/read/retain-employees-values-alignment](https://intellect.co/read/retain-employees-values-alignment) — `en`, 1,522 tokens, 5 env hits — keywords: `environmental`×1, `water`×1, `carbon`×1, `emissions`×1, `sustainability`×1
7. [https://intellect.co/read/juggling-responsibilities-and-work-ways-to-create-a-thriving-work-culture-for-women](https://intellect.co/read/juggling-responsibilities-and-work-ways-to-create-a-thriving-work-culture-for-women) — `en`, 575 tokens, 0 env hits
8. [https://intellect.co/read/the-hard-question-how-do-i-talk-to-my-manager-about-my-mental-health](https://intellect.co/read/the-hard-question-how-do-i-talk-to-my-manager-about-my-mental-health) — `en`, 1,420 tokens, 0 env hits
9. [https://intellect.co/read/talking-about-mental-health](https://intellect.co/read/talking-about-mental-health) — `vi`, 1,356 tokens, 0 env hits
10. [https://intellect.co/our-products](https://intellect.co/our-products) — `en`, 434 tokens, 0 env hits
11. [https://intellect.co/b2b-privacy-policy](https://intellect.co/b2b-privacy-policy) — `en`, 3,949 tokens, 0 env hits
12. [https://intellect.co/providers](https://intellect.co/providers) — `en`, 2,030 tokens, 1 env hits — keywords: `environment`×1
13. [https://intellect.co/book-a-demo](https://intellect.co/book-a-demo) — `en`, 193 tokens, 0 env hits
14. [https://intellect.co/intellect-holistic-healthcare](https://intellect.co/intellect-holistic-healthcare) — `en`, 422 tokens, 0 env hits
15. [https://intellect.co/press-centre](https://intellect.co/press-centre) — `en`, 1,872 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `sustainable` × 1
- `environmental` × 1
- `water` × 1
- `carbon` × 1
- `emissions` × 1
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
