# Word Count Report: https://www.bombom.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,716
- **env_word_count:** 67
- **env_orientation_raw:** 0.49%

## Multi-language alternates declared by site

- `en` → [https://bombom.com/](https://bombom.com/)

## Sources cited (pages crawled)

1. [https://bombom.com/](https://bombom.com/) — `en`, 2,596 tokens, 7 env hits — keywords: `natural`×4, `water`×2, `water-soluble`×1
2. [https://bombom.com/about](https://bombom.com/about) — `en`, 523 tokens, 0 env hits
3. [https://bombom.com/support](https://bombom.com/support) — `en`, 1,753 tokens, 4 env hits — keywords: `natural`×2, `water`×2
4. [https://bombom.com/team](https://bombom.com/team) — `en`, 1,633 tokens, 2 env hits — keywords: `natural`×2
5. [https://bombom.com/raw-food-for-cats](https://bombom.com/raw-food-for-cats) — `en`, 1,137 tokens, 14 env hits — keywords: `natural`×8, `water`×4, `environmental`×1, `energy`×1
6. [https://bombom.com/cooked-food-for-cats](https://bombom.com/cooked-food-for-cats) — `en`, 930 tokens, 8 env hits — keywords: `natural`×5, `water-soluble`×1, `air`×1, `environment`×1
7. [https://bombom.com/capabilities](https://bombom.com/capabilities) — `en`, 416 tokens, 0 env hits
8. [https://bombom.com/blog](https://bombom.com/blog) — `en`, 299 tokens, 2 env hits — keywords: `waste`×1, `natural`×1
9. [https://bombom.com/sitemap](https://bombom.com/sitemap) — `en`, 51 tokens, 0 env hits
10. [https://bombom.com/cooked-food-for-dogs](https://bombom.com/cooked-food-for-dogs) — `en`, 1,153 tokens, 9 env hits — keywords: `natural`×6, `water-soluble`×1, `air`×1, `environment`×1
11. [https://bombom.com/raw-food-for-dogs](https://bombom.com/raw-food-for-dogs) — `en`, 1,341 tokens, 11 env hits — keywords: `natural`×7, `water`×4
12. [https://bombom.com/stories](https://bombom.com/stories) — `?`, 0 tokens, 0 env hits
13. [https://bombom.com/Auth/ForgetPassword](https://bombom.com/Auth/ForgetPassword) — `en`, 12 tokens, 0 env hits
14. [https://bombom.com/can-adult-dogs-and-cats-drink-milk](https://bombom.com/can-adult-dogs-and-cats-drink-milk) — `en`, 806 tokens, 3 env hits — keywords: `natural`×3
15. [https://bombom.com/how-to-choose-the-right-diet-for-pets-recovering-from-illness-or-surgery](https://bombom.com/how-to-choose-the-right-diet-for-pets-recovering-from-illness-or-surgery) — `en`, 1,066 tokens, 7 env hits — keywords: `energy`×4, `natural`×3

## Env-word breakdown (matched, in original language)

- `natural` × 41
- `water` × 12
- `energy` × 5
- `water-soluble` × 3
- `air` × 2
- `environment` × 2
- `environmental` × 1
- `waste` × 1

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
