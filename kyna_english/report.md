# Word Count Report: https://www.kynaenglish.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,798
- **env_word_count:** 10
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://kynaenglish.com](https://kynaenglish.com)

## Sources cited (pages crawled)

1. [https://kynaenglish.com/](https://kynaenglish.com/) — `en`, 476 tokens, 0 env hits
2. [https://kynaenglish.com/about](https://kynaenglish.com/about) — `en`, 267 tokens, 1 env hits — keywords: `environment`×1
3. [https://kynaenglish.com/kyna-english-teachers/profile/gge-fs-eryan-tjxc](https://kynaenglish.com/kyna-english-teachers/profile/gge-fs-eryan-tjxc) — `en`, 25 tokens, 0 env hits
4. [https://kynaenglish.com/tieng-anh-nguoi-lon/tieng-anh-doi-song](https://kynaenglish.com/tieng-anh-nguoi-lon/tieng-anh-doi-song) — `en`, 746 tokens, 1 env hits — keywords: `natural`×1
5. [https://kynaenglish.com/aitutor-v2](https://kynaenglish.com/aitutor-v2) — `en`, 1,480 tokens, 5 env hits — keywords: `natural`×4, `sustainable`×1
6. [https://kynaenglish.com/recruitment-teachers](https://kynaenglish.com/recruitment-teachers) — `en`, 104 tokens, 0 env hits
7. [https://kynaenglish.com/tieng-anh-k12/tieng-anh-cambridge-thieu-nien](https://kynaenglish.com/tieng-anh-k12/tieng-anh-cambridge-thieu-nien) — `en`, 859 tokens, 0 env hits
8. [https://kynaenglish.com/luyen-thi-ielts/ielts-listening-reading](https://kynaenglish.com/luyen-thi-ielts/ielts-listening-reading) — `en`, 753 tokens, 0 env hits
9. [https://kynaenglish.com/tieng-anh-nguoi-lon](https://kynaenglish.com/tieng-anh-nguoi-lon) — `en`, 703 tokens, 1 env hits — keywords: `natural`×1
10. [https://kynaenglish.com/kyna-english-teachers/profile/mp-laura](https://kynaenglish.com/kyna-english-teachers/profile/mp-laura) — `en`, 25 tokens, 0 env hits
11. [https://kynaenglish.com/luyen-thi-ielts/ielts-speaking](https://kynaenglish.com/luyen-thi-ielts/ielts-speaking) — `en`, 742 tokens, 0 env hits
12. [https://kynaenglish.com/kyna-english-teachers/profile/mp-quin](https://kynaenglish.com/kyna-english-teachers/profile/mp-quin) — `en`, 25 tokens, 0 env hits
13. [https://kynaenglish.com/referral-policy](https://kynaenglish.com/referral-policy) — `en`, 96 tokens, 0 env hits
14. [https://kynaenglish.com/tieng-anh-k12](https://kynaenglish.com/tieng-anh-k12) — `en`, 746 tokens, 2 env hits — keywords: `natural`×2
15. [https://kynaenglish.com/tieng-anh-nguoi-lon/luyen-thi-toeic](https://kynaenglish.com/tieng-anh-nguoi-lon/luyen-thi-toeic) — `en`, 751 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 8
- `environment` × 1
- `sustainable` × 1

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
