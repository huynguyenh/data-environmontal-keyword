# Word Count Report: https://www.vorwerkventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 4
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,538
- **env_word_count:** 74
- **env_orientation_raw:** 0.70%

## Multi-language alternates declared by site

- `en` → [https://vorwerkventures.com/](https://vorwerkventures.com/)

## Sources cited (pages crawled)

1. [https://vorwerkventures.com/](https://vorwerkventures.com/) — `en`, 2,549 tokens, 14 env hits — keywords: `sustainable`×3, `energy`×2, `recycling`×2, `natural`×2, `carbon`×1, `waste`×1, `solar`×1, `climate`×1, `sustainability`×1
2. [https://vorwerkventures.com/start](https://vorwerkventures.com/start) — `en`, 2,549 tokens, 14 env hits — keywords: `sustainable`×3, `energy`×2, `recycling`×2, `natural`×2, `carbon`×1, `waste`×1, `solar`×1, `climate`×1, `sustainability`×1
3. [https://vorwerkventures.com/%23elementor-action%3Aaction%3Dpopup%3Aclose%26settings%3DeyJkb19ub3Rfc2hvd19hZ2FpbiI6IiJ9](https://vorwerkventures.com/%23elementor-action%3Aaction%3Dpopup%3Aclose%26settings%3DeyJkb19ub3Rfc2hvd19hZ2FpbiI6IiJ9) — `?`, 0 tokens, 0 env hits
4. [https://vorwerkventures.com/sfdr](https://vorwerkventures.com/sfdr) — `en`, 3,571 tokens, 43 env hits — keywords: `environmental`×22, `sustainability`×13, `sustainable`×6, `environmentally`×1, `climate`×1
5. [https://vorwerkventures.com/imprint](https://vorwerkventures.com/imprint) — `en`, 1,869 tokens, 3 env hits — keywords: `climate`×1, `sustainable`×1, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `environmental` × 22
- `sustainability` × 16
- `sustainable` × 13
- `energy` × 4
- `recycling` × 4
- `natural` × 4
- `climate` × 4
- `carbon` × 2
- `waste` × 2
- `solar` × 2
- `environmentally` × 1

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
