# Word Count Report: https://www.spiral-cap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,914
- **env_word_count:** 51
- **env_orientation_raw:** 0.43%

## Multi-language alternates declared by site

- `en` → [https://spiral-cap.com/en/](https://spiral-cap.com/en/)
- `ja` → [https://spiral-cap.com/](https://spiral-cap.com/)

## Sources cited (pages crawled)

1. [https://spiral-cap.com/en](https://spiral-cap.com/en) — `en`, 567 tokens, 2 env hits — keywords: `energy`×1, `natural`×1
2. [https://spiral-cap.com/en/about](https://spiral-cap.com/en/about) — `en`, 786 tokens, 0 env hits
3. [https://spiral-cap.com/about](https://spiral-cap.com/about) — `ja`, 435 tokens, 0 env hits
4. [https://spiral-cap.com/en/portfolio?company=sc](https://spiral-cap.com/en/portfolio?company=sc) — `en`, 558 tokens, 7 env hits — keywords: `energy`×4, `carbon`×2, `solar`×1
5. [https://spiral-cap.com/en/portfolio?company=sip](https://spiral-cap.com/en/portfolio?company=sip) — `en`, 545 tokens, 8 env hits — keywords: `energy`×2, `sustainable`×2, `solar`×1, `eco-friendly`×1, `waterproof`×1, `waterless-dyed`×1
6. [https://spiral-cap.com/en/fund](https://spiral-cap.com/en/fund) — `en`, 731 tokens, 1 env hits — keywords: `environmental`×1
7. [https://spiral-cap.com/en/support](https://spiral-cap.com/en/support) — `en`, 393 tokens, 0 env hits
8. [https://spiral-cap.com/en/articles](https://spiral-cap.com/en/articles) — `en`, 104 tokens, 0 env hits
9. [https://spiral-cap.com/en/team](https://spiral-cap.com/en/team) — `en`, 5,549 tokens, 13 env hits — keywords: `environmental`×5, `recharge`×3, `energy`×3, `sustainability`×1, `environment`×1
10. [https://spiral-cap.com/en/article/2025/10/10/6347](https://spiral-cap.com/en/article/2025/10/10/6347) — `ja`, 184 tokens, 0 env hits
11. [https://spiral-cap.com/en/article/2025/10/10/6350](https://spiral-cap.com/en/article/2025/10/10/6350) — `ja`, 187 tokens, 0 env hits
12. [https://spiral-cap.com/en/article/2025/08/05/5923](https://spiral-cap.com/en/article/2025/08/05/5923) — `ja`, 179 tokens, 0 env hits
13. [https://spiral-cap.com/](https://spiral-cap.com/) — `en`, 567 tokens, 2 env hits — keywords: `energy`×1, `natural`×1
14. [https://spiral-cap.com/en/portfolio](https://spiral-cap.com/en/portfolio) — `en`, 564 tokens, 9 env hits — keywords: `energy`×3, `sustainable`×2, `solar`×1, `eco-friendly`×1, `waterproof`×1, `waterless-dyed`×1
15. [https://spiral-cap.com/en/portfolio?type=current](https://spiral-cap.com/en/portfolio?type=current) — `en`, 565 tokens, 9 env hits — keywords: `energy`×3, `sustainable`×2, `solar`×1, `eco-friendly`×1, `waterproof`×1, `waterless-dyed`×1

## Env-word breakdown (matched, in original language)

- `energy` × 17
- `sustainable` × 6
- `environmental` × 6
- `solar` × 4
- `eco-friendly` × 3
- `waterproof` × 3
- `waterless-dyed` × 3
- `recharge` × 3
- `natural` × 2
- `carbon` × 2
- `sustainability` × 1
- `environment` × 1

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
