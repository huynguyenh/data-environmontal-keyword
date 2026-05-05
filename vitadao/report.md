# Word Count Report: https://www.vitadao.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,275
- **env_word_count:** 10
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://vitadao.com/](https://vitadao.com/)

## Sources cited (pages crawled)

1. [https://vitadao.com/](https://vitadao.com/) — `en`, 481 tokens, 0 env hits
2. [https://vitadao.com/store](https://vitadao.com/store) — `en`, 58 tokens, 0 env hits
3. [https://vitadao.com/vita-token](https://vitadao.com/vita-token) — `en`, 297 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://vitadao.com/blog](https://vitadao.com/blog) — `en`, 164 tokens, 0 env hits
5. [https://vitadao.com/research](https://vitadao.com/research) — `en`, 1,813 tokens, 0 env hits
6. [https://vitadao.com/vita-labs](https://vitadao.com/vita-labs) — `en`, 571 tokens, 1 env hits — keywords: `environment`×1
7. [https://vitadao.com/why-longevity](https://vitadao.com/why-longevity) — `en`, 633 tokens, 1 env hits — keywords: `preserving`×1
8. [https://vitadao.com/terminal](https://vitadao.com/terminal) — `mixed`, 3 tokens, 0 env hits
9. [https://vitadao.com/projects](https://vitadao.com/projects) — `en`, 343 tokens, 0 env hits
10. [https://vitadao.com/projects/gero-physics-and-ai-technology-platform-for-aging-and-age-related-disease](https://vitadao.com/projects/gero-physics-and-ai-technology-platform-for-aging-and-age-related-disease) — `en`, 647 tokens, 0 env hits
11. [https://vitadao.com/projects/rubedo-life](https://vitadao.com/projects/rubedo-life) — `en`, 790 tokens, 0 env hits
12. [https://vitadao.com/projects/vitastem](https://vitadao.com/projects/vitastem) — `en`, 463 tokens, 1 env hits — keywords: `toxicity`×1
13. [https://vitadao.com/projects/artan-bio-mutation-specific-codon-suppression-for-aging-and-longevity](https://vitadao.com/projects/artan-bio-mutation-specific-codon-suppression-for-aging-and-longevity) — `en`, 760 tokens, 3 env hits — keywords: `natural`×2, `toxicity`×1
14. [https://vitadao.com/projects/korolchuk-lab](https://vitadao.com/projects/korolchuk-lab) — `en`, 719 tokens, 2 env hits — keywords: `recycle`×1, `toxicity`×1
15. [https://vitadao.com/projects/matrix-bio](https://vitadao.com/projects/matrix-bio) — `en`, 533 tokens, 1 env hits — keywords: `toxicity`×1

## Env-word breakdown (matched, in original language)

- `toxicity` × 4
- `natural` × 2
- `sustainable` × 1
- `environment` × 1
- `preserving` × 1
- `recycle` × 1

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
