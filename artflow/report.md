# Word Count Report: https://www.app.artflow.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,088
- **env_word_count:** 15
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://app.artflow.ai:443/](https://app.artflow.ai:443/)

## Sources cited (pages crawled)

1. [https://app.artflow.ai:443/](https://app.artflow.ai:443/) — `en`, 108 tokens, 0 env hits
2. [https://app.artflow.ai:443/about](https://app.artflow.ai:443/about) — `en`, 5,711 tokens, 0 env hits
3. [https://app.artflow.ai:443/tutorials](https://app.artflow.ai:443/tutorials) — `en`, 755 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
4. [https://app.artflow.ai:443/home](https://app.artflow.ai:443/home) — `en`, 191 tokens, 0 env hits
5. [https://app.artflow.ai:443/actor-studio](https://app.artflow.ai:443/actor-studio) — `en`, 439 tokens, 0 env hits
6. [https://app.artflow.ai:443/releases](https://app.artflow.ai:443/releases) — `en`, 645 tokens, 4 env hits — keywords: `natural`×2, `preserved`×1, `preservation`×1
7. [https://app.artflow.ai:443/my-creations](https://app.artflow.ai:443/my-creations) — `en`, 12 tokens, 0 env hits
8. [https://app.artflow.ai:443/pricing](https://app.artflow.ai:443/pricing) — `en`, 12 tokens, 0 env hits
9. [https://app.artflow.ai:443/affiliate](https://app.artflow.ai:443/affiliate) — `en`, 300 tokens, 0 env hits
10. [https://app.artflow.ai:443/resources/tutorial%20edit_instruct_guide%202025-09-26](https://app.artflow.ai:443/resources/tutorial%20edit_instruct_guide%202025-09-26) — `en`, 755 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
11. [https://app.artflow.ai:443/resources/tutorial%20ai_video_guide%202025-09-02](https://app.artflow.ai:443/resources/tutorial%20ai_video_guide%202025-09-02) — `en`, 1,095 tokens, 3 env hits — keywords: `natural`×2, `water`×1
12. [https://app.artflow.ai:443/resources/tutorial%20add_yourself_to_any_image%202024-10-22](https://app.artflow.ai:443/resources/tutorial%20add_yourself_to_any_image%202024-10-22) — `en`, 534 tokens, 0 env hits
13. [https://app.artflow.ai:443/resources/tutorial%20personalized_linkedin%202024-10-22](https://app.artflow.ai:443/resources/tutorial%20personalized_linkedin%202024-10-22) — `en`, 989 tokens, 0 env hits
14. [https://app.artflow.ai:443/resources/tutorial%20group_images%202024-10-22](https://app.artflow.ai:443/resources/tutorial%20group_images%202024-10-22) — `en`, 897 tokens, 0 env hits
15. [https://app.artflow.ai:443/resources/release%203.19%202026-01-30](https://app.artflow.ai:443/resources/release%203.19%202026-01-30) — `en`, 645 tokens, 4 env hits — keywords: `natural`×2, `preserved`×1, `preservation`×1

## Env-word breakdown (matched, in original language)

- `natural` × 8
- `environment` × 2
- `preserved` × 2
- `preservation` × 2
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
