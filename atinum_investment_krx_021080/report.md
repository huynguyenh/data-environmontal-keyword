# Word Count Report: https://www.atinuminvest.co.kr

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 18,213
- **env_word_count:** 30
- **env_orientation_raw:** 0.16%

## Sources cited (pages crawled)

1. [https://atinuminvest.co.kr/](https://atinuminvest.co.kr/) — `ko`, 173 tokens, 0 env hits
2. [https://atinuminvest.co.kr/portfolio-type](https://atinuminvest.co.kr/portfolio-type) — `ko`, 2,426 tokens, 5 env hits — keywords: `carbon`×3, `solar`×2
3. [https://atinuminvest.co.kr/en/home-en](https://atinuminvest.co.kr/en/home-en) — `en`, 721 tokens, 0 env hits
4. [https://atinuminvest.co.kr/team](https://atinuminvest.co.kr/team) — `ko`, 264 tokens, 0 env hits
5. [https://atinuminvest.co.kr/ir](https://atinuminvest.co.kr/ir) — `ca`, 147 tokens, 0 env hits
6. [https://atinuminvest.co.kr/en/team-en](https://atinuminvest.co.kr/en/team-en) — `en`, 2,929 tokens, 3 env hits — keywords: `energy`×2, `environmental`×1
7. [https://atinuminvest.co.kr/en/portfolio-type-en](https://atinuminvest.co.kr/en/portfolio-type-en) — `en`, 10,330 tokens, 22 env hits — keywords: `natural`×5, `energy`×4, `carbon`×2, `sustainable`×2, `environment`×2, `eco-friendly`×2, `solar`×2, `waste`×1, `environmentally-conscious`×1, `environmental`×1
8. [https://atinuminvest.co.kr/ir/cms-4](https://atinuminvest.co.kr/ir/cms-4) — `mixed`, 142 tokens, 0 env hits
9. [https://atinuminvest.co.kr/ir/gieobyunri](https://atinuminvest.co.kr/ir/gieobyunri) — `mixed`, 131 tokens, 0 env hits
10. [https://atinuminvest.co.kr/ir/eitineominbeseuteumeonteu-yunrigyujeong](https://atinuminvest.co.kr/ir/eitineominbeseuteumeonteu-yunrigyujeong) — `ko`, 139 tokens, 0 env hits
11. [https://atinuminvest.co.kr/ir/cms1](https://atinuminvest.co.kr/ir/cms1) — `mixed`, 142 tokens, 0 env hits
12. [https://atinuminvest.co.kr/ir/jeonjajeunggweon-jeonhwan-daesang-jugweon-gweonrija-juju-boho-annae](https://atinuminvest.co.kr/ir/jeonjajeunggweon-jeonhwan-daesang-jugweon-gweonrija-juju-boho-annae) — `mixed`, 188 tokens, 0 env hits
13. [https://atinuminvest.co.kr/ir/content-2](https://atinuminvest.co.kr/ir/content-2) — `ko`, 103 tokens, 0 env hits
14. [https://atinuminvest.co.kr/ir/cms-3](https://atinuminvest.co.kr/ir/cms-3) — `ko`, 216 tokens, 0 env hits
15. [https://atinuminvest.co.kr/ir/je30gi-imsijujuconghoe-sojibtongjiseo](https://atinuminvest.co.kr/ir/je30gi-imsijujuconghoe-sojibtongjiseo) — `ko`, 162 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `carbon` × 5
- `natural` × 5
- `solar` × 4
- `environmental` × 2
- `sustainable` × 2
- `environment` × 2
- `eco-friendly` × 2
- `waste` × 1
- `environmentally-conscious` × 1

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
