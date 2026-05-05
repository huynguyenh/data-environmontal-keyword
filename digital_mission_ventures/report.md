# Word Count Report: https://digitalmissionventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,170
- **env_word_count:** 18
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://digitalmissionventures.com/](https://digitalmissionventures.com/)

## Sources cited (pages crawled)

1. [https://digitalmissionventures.com/](https://digitalmissionventures.com/) — `en`, 114 tokens, 0 env hits
2. [https://digitalmissionventures.com/dmv-labs](https://digitalmissionventures.com/dmv-labs) — `en`, 3,002 tokens, 3 env hits — keywords: `sustainable`×1, `environment-social-governance`×1, `climate`×1
3. [https://digitalmissionventures.com/dmv-investments](https://digitalmissionventures.com/dmv-investments) — `en`, 1,240 tokens, 8 env hits — keywords: `carbon`×4, `environmental`×1, `climate`×1, `sustainability`×1, `emissions`×1
4. [https://digitalmissionventures.com/about-us](https://digitalmissionventures.com/about-us) — `en`, 145 tokens, 0 env hits
5. [https://digitalmissionventures.com/blog](https://digitalmissionventures.com/blog) — `en`, 145 tokens, 1 env hits — keywords: `environmental`×1
6. [https://digitalmissionventures.com/ori](https://digitalmissionventures.com/ori) — `en`, 310 tokens, 2 env hits — keywords: `environment`×1, `eroding`×1
7. [https://digitalmissionventures.com/events](https://digitalmissionventures.com/events) — `en`, 87 tokens, 0 env hits
8. [https://digitalmissionventures.com/resource](https://digitalmissionventures.com/resource) — `en`, 913 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://digitalmissionventures.com/post/digital-mission-ventures-community-newsletter-q3](https://digitalmissionventures.com/post/digital-mission-ventures-community-newsletter-q3) — `en`, 1,414 tokens, 1 env hits — keywords: `environmental`×1
10. [https://digitalmissionventures.com/post/digital-mission-ventures-community-newsletter-may-2024](https://digitalmissionventures.com/post/digital-mission-ventures-community-newsletter-may-2024) — `en`, 1,044 tokens, 1 env hits — keywords: `environmental`×1
11. [https://digitalmissionventures.com/post/announcing-dmv-pitch-days](https://digitalmissionventures.com/post/announcing-dmv-pitch-days) — `en`, 653 tokens, 1 env hits — keywords: `environmental`×1
12. [https://digitalmissionventures.com/post/you-ve-heard-of-ethical-businesses-but-what-is-a-redemptive-business](https://digitalmissionventures.com/post/you-ve-heard-of-ethical-businesses-but-what-is-a-redemptive-business) — `unknown`, 0 tokens, 0 env hits
13. [https://digitalmissionventures.com/items/praxis](https://digitalmissionventures.com/items/praxis) — `en`, 43 tokens, 0 env hits
14. [https://digitalmissionventures.com/items/first-rate-connect](https://digitalmissionventures.com/items/first-rate-connect) — `en`, 36 tokens, 0 env hits
15. [https://digitalmissionventures.com/items/xwine](https://digitalmissionventures.com/items/xwine) — `en`, 24 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 5
- `carbon` × 4
- `sustainable` × 2
- `climate` × 2
- `environment-social-governance` × 1
- `sustainability` × 1
- `emissions` × 1
- `environment` × 1
- `eroding` × 1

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
