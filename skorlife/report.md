# Word Count Report: https://www.skorlife.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 13,769
- **env_word_count:** 4
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `id` → [https://skorlife.com/id/](https://skorlife.com/id/)
- `en` → [https://skorlife.com/en/](https://skorlife.com/en/)

## Sources cited (pages crawled)

1. [https://skorlife.com/id](https://skorlife.com/id) — `id`, 1,247 tokens, 0 env hits
2. [https://skorlife.com/id/skorpintar](https://skorlife.com/id/skorpintar) — `id`, 304 tokens, 0 env hits
3. [https://skorlife.com/blog](https://skorlife.com/blog) — `id`, 1,128 tokens, 0 env hits
4. [https://skorlife.com/id/security-policy](https://skorlife.com/id/security-policy) — `id`, 562 tokens, 0 env hits
5. [https://skorlife.com/siapa-kami](https://skorlife.com/siapa-kami) — `id`, 1,302 tokens, 0 env hits
6. [https://skorlife.com/skorbantu](https://skorlife.com/skorbantu) — `?`, 0 tokens, 0 env hits
7. [https://skorlife.com/en](https://skorlife.com/en) — `en`, 1,369 tokens, 0 env hits
8. [https://skorlife.com/](https://skorlife.com/) — `id`, 1,247 tokens, 0 env hits
9. [https://skorlife.com/hubungi-kami](https://skorlife.com/hubungi-kami) — `id`, 171 tokens, 0 env hits
10. [https://skorlife.com/en/who-we-are](https://skorlife.com/en/who-we-are) — `en`, 1,534 tokens, 4 env hits — keywords: `environment`×4
11. [https://skorlife.com/who-we-are](https://skorlife.com/who-we-are) — `?`, 0 tokens, 0 env hits
12. [https://skorlife.com/id/siapa-kami](https://skorlife.com/id/siapa-kami) — `id`, 1,302 tokens, 0 env hits
13. [https://skorlife.com/id/bergabung-dengan-kami](https://skorlife.com/id/bergabung-dengan-kami) — `id`, 138 tokens, 0 env hits
14. [https://skorlife.com/id/hubungi-kami](https://skorlife.com/id/hubungi-kami) — `id`, 171 tokens, 0 env hits
15. [https://skorlife.com/id/pertanyaan-umum](https://skorlife.com/id/pertanyaan-umum) — `id`, 3,294 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4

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
