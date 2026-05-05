# Word Count Report: https://www.animocabrands.co.jp

## Summary

- **crawl_status:** partial
- **pages_crawled:** 6
- **language_detected:** ja
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 1,072
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `ja` → [https://animocabrands.co.jp:443/](https://animocabrands.co.jp:443/)

## Sources cited (pages crawled)

1. [https://animocabrands.co.jp:443/](https://animocabrands.co.jp:443/) — `ja`, 128 tokens, 0 env hits
2. [https://animocabrands.co.jp:443/services](https://animocabrands.co.jp:443/services) — `?`, 0 tokens, 0 env hits
3. [https://animocabrands.co.jp:443/whatsnew/11nHudhcf1dpdVe1bVpoSD](https://animocabrands.co.jp:443/whatsnew/11nHudhcf1dpdVe1bVpoSD) — `ja`, 189 tokens, 0 env hits
4. [https://animocabrands.co.jp:443/whatsnew/1swvNBvpzqLKPIlmGhpgFD](https://animocabrands.co.jp:443/whatsnew/1swvNBvpzqLKPIlmGhpgFD) — `ja`, 156 tokens, 0 env hits
5. [https://animocabrands.co.jp:443/whatsnew](https://animocabrands.co.jp:443/whatsnew) — `?`, 0 tokens, 0 env hits
6. [https://animocabrands.co.jp:443/whatsnew/6oJuNvqDyNpTo2nK80ZSIY](https://animocabrands.co.jp:443/whatsnew/6oJuNvqDyNpTo2nK80ZSIY) — `ja`, 205 tokens, 0 env hits
7. [https://animocabrands.co.jp:443/commercial_transactions](https://animocabrands.co.jp:443/commercial_transactions) — `?`, 0 tokens, 0 env hits
8. [https://animocabrands.co.jp:443/whatsnew/B8QNk1H6GlHAGQ44IUH6k](https://animocabrands.co.jp:443/whatsnew/B8QNk1H6GlHAGQ44IUH6k) — `ja`, 177 tokens, 0 env hits
9. [https://animocabrands.co.jp:443/en](https://animocabrands.co.jp:443/en) — `?`, 0 tokens, 0 env hits
10. [https://animocabrands.co.jp:443/whatsnew/2P4M7N2aKZAf4lhIrg3gyN](https://animocabrands.co.jp:443/whatsnew/2P4M7N2aKZAf4lhIrg3gyN) — `ja`, 217 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
