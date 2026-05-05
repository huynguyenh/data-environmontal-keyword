# Word Count Report: https://www.kindredventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,008
- **env_word_count:** 33
- **env_orientation_raw:** 0.41%

## Multi-language alternates declared by site

- `en` → [https://kindredventures.com/](https://kindredventures.com/)

## Sources cited (pages crawled)

1. [https://kindredventures.com/](https://kindredventures.com/) — `en`, 1,737 tokens, 21 env hits — keywords: `climate`×8, `environment`×6, `air`×2, `sustainable`×1, `recycled`×1, `recycling`×1, `environmental`×1, `watershed`×1
2. [https://kindredventures.com/mission/advancing-human-health](https://kindredventures.com/mission/advancing-human-health) — `en`, 449 tokens, 0 env hits
3. [https://kindredventures.com/mission/ai-new-computing](https://kindredventures.com/mission/ai-new-computing) — `en`, 457 tokens, 0 env hits
4. [https://kindredventures.com/about](https://kindredventures.com/about) — `en`, 490 tokens, 0 env hits
5. [https://kindredventures.com/mission/securing-life-environment](https://kindredventures.com/mission/securing-life-environment) — `en`, 457 tokens, 1 env hits — keywords: `environment`×1
6. [https://kindredventures.com/mission/productivity-efficiency](https://kindredventures.com/mission/productivity-efficiency) — `en`, 456 tokens, 0 env hits
7. [https://kindredventures.com/mission/creativity-expression](https://kindredventures.com/mission/creativity-expression) — `en`, 456 tokens, 0 env hits
8. [https://kindredventures.com/mission/collaboration-commerce](https://kindredventures.com/mission/collaboration-commerce) — `en`, 263 tokens, 0 env hits
9. [https://kindredventures.com/about/steve-jang](https://kindredventures.com/about/steve-jang) — `en`, 233 tokens, 0 env hits
10. [https://kindredventures.com/about/kanyi-maqubela](https://kindredventures.com/about/kanyi-maqubela) — `en`, 210 tokens, 0 env hits
11. [https://kindredventures.com/research?_sft_mission=advancing-human-health](https://kindredventures.com/research?_sft_mission=advancing-human-health) — `en`, 78 tokens, 0 env hits
12. [https://kindredventures.com/portfolio?_sft_mission=advancing-human-health](https://kindredventures.com/portfolio?_sft_mission=advancing-human-health) — `en`, 1,294 tokens, 5 env hits — keywords: `environment`×3, `climate`×2
13. [https://kindredventures.com/research?_sft_mission=ai-new-computing](https://kindredventures.com/research?_sft_mission=ai-new-computing) — `en`, 92 tokens, 0 env hits
14. [https://kindredventures.com/portfolio?_sft_mission=productivity-efficiency](https://kindredventures.com/portfolio?_sft_mission=productivity-efficiency) — `en`, 1,259 tokens, 6 env hits — keywords: `environment`×3, `climate`×2, `carbon`×1
15. [https://kindredventures.com/research?_sft_mission=collaboration-commerce](https://kindredventures.com/research?_sft_mission=collaboration-commerce) — `en`, 77 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 13
- `climate` × 12
- `air` × 2
- `sustainable` × 1
- `recycled` × 1
- `recycling` × 1
- `environmental` × 1
- `watershed` × 1
- `carbon` × 1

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
