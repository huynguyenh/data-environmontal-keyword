# Word Count Report: https://www.unicorn-partners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,873
- **env_word_count:** 1
- **env_orientation_raw:** 0.03%

## Sources cited (pages crawled)

1. [https://unicorn-partners.com/](https://unicorn-partners.com/) — `en`, 426 tokens, 0 env hits
2. [https://unicorn-partners.com/join-unicorns-insights](https://unicorn-partners.com/join-unicorns-insights) — `en`, 5 tokens, 0 env hits
3. [https://unicorn-partners.com/team/shaun-chui](https://unicorn-partners.com/team/shaun-chui) — `en`, 161 tokens, 0 env hits
4. [https://unicorn-partners.com/team/philip-ma](https://unicorn-partners.com/team/philip-ma) — `en`, 171 tokens, 0 env hits
5. [https://unicorn-partners.com/team/carol-guan](https://unicorn-partners.com/team/carol-guan) — `en`, 189 tokens, 0 env hits
6. [https://unicorn-partners.com/team/wen-wen](https://unicorn-partners.com/team/wen-wen) — `en`, 177 tokens, 0 env hits
7. [https://unicorn-partners.com/team/tommy-yip](https://unicorn-partners.com/team/tommy-yip) — `en`, 262 tokens, 1 env hits — keywords: `energy`×1
8. [https://unicorn-partners.com/team/norman-tse](https://unicorn-partners.com/team/norman-tse) — `en`, 216 tokens, 0 env hits
9. [https://unicorn-partners.com/team/eric-chang](https://unicorn-partners.com/team/eric-chang) — `en`, 200 tokens, 0 env hits
10. [https://unicorn-partners.com/team/alice-chan](https://unicorn-partners.com/team/alice-chan) — `en`, 251 tokens, 0 env hits
11. [https://unicorn-partners.com/team/fiona-so](https://unicorn-partners.com/team/fiona-so) — `en`, 162 tokens, 0 env hits
12. [https://unicorn-partners.com/team/gigi-lam](https://unicorn-partners.com/team/gigi-lam) — `en`, 158 tokens, 0 env hits
13. [https://unicorn-partners.com/team/chloe-zhang](https://unicorn-partners.com/team/chloe-zhang) — `en`, 158 tokens, 0 env hits
14. [https://unicorn-partners.com/team/gemma-cheung](https://unicorn-partners.com/team/gemma-cheung) — `en`, 166 tokens, 0 env hits
15. [https://unicorn-partners.com/team/kaho-mak](https://unicorn-partners.com/team/kaho-mak) — `en`, 171 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 1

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
