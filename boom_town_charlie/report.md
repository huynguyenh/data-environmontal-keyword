# Word Count Report: https://carblicity.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 63,601
- **env_word_count:** 4
- **env_orientation_raw:** 0.01%

## Sources cited (pages crawled)

1. [https://carblicity.com/](https://carblicity.com/) — `en`, 2,130 tokens, 0 env hits
2. [https://carblicity.com/user/activation](https://carblicity.com/user/activation) — `en`, 2,127 tokens, 0 env hits
3. [https://carblicity.com/page/advertisers](https://carblicity.com/page/advertisers) — `en`, 3,505 tokens, 0 env hits
4. [https://carblicity.com/user/password/forgot](https://carblicity.com/user/password/forgot) — `en`, 2,122 tokens, 0 env hits
5. [https://carblicity.com/page/drivers](https://carblicity.com/page/drivers) — `en`, 1,060 tokens, 2 env hits — keywords: `air`×2
6. [https://carblicity.com/page/learn-more](https://carblicity.com/page/learn-more) — `en`, 4,173 tokens, 2 env hits — keywords: `water`×1, `air`×1
7. [https://carblicity.com/pages/business-solutions](https://carblicity.com/pages/business-solutions) — `?`, 0 tokens, 0 env hits
8. [https://carblicity.com/pages/service-provider](https://carblicity.com/pages/service-provider) — `?`, 0 tokens, 0 env hits
9. [https://carblicity.com/request-for-quote](https://carblicity.com/request-for-quote) — `en`, 2,119 tokens, 0 env hits
10. [https://carblicity.com/advertiser/job/f0ec7690-61ca-4935-a0b0-1ff949f461a6](https://carblicity.com/advertiser/job/f0ec7690-61ca-4935-a0b0-1ff949f461a6) — `en`, 7,664 tokens, 0 env hits
11. [https://carblicity.com/advertiser/job/017ece9f-8d6b-4f5b-b7fc-88d96ceb44fe](https://carblicity.com/advertiser/job/017ece9f-8d6b-4f5b-b7fc-88d96ceb44fe) — `en`, 7,698 tokens, 0 env hits
12. [https://carblicity.com/advertiser/job/0324c88a-da99-4294-b2ab-7bd0962d0867](https://carblicity.com/advertiser/job/0324c88a-da99-4294-b2ab-7bd0962d0867) — `en`, 7,815 tokens, 0 env hits
13. [https://carblicity.com/advertiser/job/1ed31b87-b64f-40ea-9a1a-a5daa850cabf](https://carblicity.com/advertiser/job/1ed31b87-b64f-40ea-9a1a-a5daa850cabf) — `en`, 7,811 tokens, 0 env hits
14. [https://carblicity.com/advertiser/job/0809c594-0a82-4ff3-b5f4-e77f6ceecea1](https://carblicity.com/advertiser/job/0809c594-0a82-4ff3-b5f4-e77f6ceecea1) — `en`, 7,714 tokens, 0 env hits
15. [https://carblicity.com/advertiser/job/69ae436b-1bd9-43bf-b837-ffc34a56b216](https://carblicity.com/advertiser/job/69ae436b-1bd9-43bf-b837-ffc34a56b216) — `en`, 7,663 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 3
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
