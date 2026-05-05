# Word Count Report: https://www.paracrinetherapeutics.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,937
- **env_word_count:** 4
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://paracrinetherapeutics.com/](https://paracrinetherapeutics.com/)

## Sources cited (pages crawled)

1. [https://paracrinetherapeutics.com/](https://paracrinetherapeutics.com/) — `en`, 770 tokens, 0 env hits
2. [https://paracrinetherapeutics.com/our-mission](https://paracrinetherapeutics.com/our-mission) — `en`, 135 tokens, 0 env hits
3. [https://paracrinetherapeutics.com/our-technology](https://paracrinetherapeutics.com/our-technology) — `en`, 497 tokens, 1 env hits — keywords: `environment`×1
4. [https://paracrinetherapeutics.com/product/paracrine-therapeutics-exosomes](https://paracrinetherapeutics.com/product/paracrine-therapeutics-exosomes) — `en`, 233 tokens, 1 env hits — keywords: `purification`×1
5. [https://paracrinetherapeutics.com/board-advisors](https://paracrinetherapeutics.com/board-advisors) — `en`, 649 tokens, 0 env hits
6. [https://paracrinetherapeutics.com/liver-injury](https://paracrinetherapeutics.com/liver-injury) — `en`, 57 tokens, 0 env hits
7. [https://paracrinetherapeutics.com/science](https://paracrinetherapeutics.com/science) — `en`, 1,854 tokens, 2 env hits — keywords: `toxicity`×2
8. [https://paracrinetherapeutics.com/rheumatoid-arthritis-ra](https://paracrinetherapeutics.com/rheumatoid-arthritis-ra) — `en`, 56 tokens, 0 env hits
9. [https://paracrinetherapeutics.com/psoriasis](https://paracrinetherapeutics.com/psoriasis) — `en`, 80 tokens, 0 env hits
10. [https://paracrinetherapeutics.com/nonalcoholic-steatohepatitis-nash](https://paracrinetherapeutics.com/nonalcoholic-steatohepatitis-nash) — `en`, 59 tokens, 0 env hits
11. [https://paracrinetherapeutics.com/graft-versus-host-disease-gvhd](https://paracrinetherapeutics.com/graft-versus-host-disease-gvhd) — `en`, 93 tokens, 0 env hits
12. [https://paracrinetherapeutics.com/shop](https://paracrinetherapeutics.com/shop) — `en`, 66 tokens, 0 env hits
13. [https://paracrinetherapeutics.com/leadership](https://paracrinetherapeutics.com/leadership) — `?`, 0 tokens, 0 env hits
14. [https://paracrinetherapeutics.com/osteoarthritis-oa](https://paracrinetherapeutics.com/osteoarthritis-oa) — `en`, 317 tokens, 0 env hits
15. [https://paracrinetherapeutics.com/publication](https://paracrinetherapeutics.com/publication) — `en`, 71 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `toxicity` × 2
- `environment` × 1
- `purification` × 1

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
