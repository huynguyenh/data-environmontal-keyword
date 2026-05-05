# Word Count Report: https://www.presto.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,855
- **env_word_count:** 5
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://presto.com/](https://presto.com/)

## Sources cited (pages crawled)

1. [https://presto.com/](https://presto.com/) — `en`, 528 tokens, 0 env hits
2. [https://presto.com/the-improvement-and-impact-of-voice-ai-in-the-drive-thru](https://presto.com/the-improvement-and-impact-of-voice-ai-in-the-drive-thru) — `en`, 665 tokens, 0 env hits
3. [https://presto.com/how-confident-are-restaurants-guests-about-dining-out-again](https://presto.com/how-confident-are-restaurants-guests-about-dining-out-again) — `en`, 607 tokens, 0 env hits
4. [https://presto.com/an-important-update-about-the-coronavirus-from-presto](https://presto.com/an-important-update-about-the-coronavirus-from-presto) — `en`, 645 tokens, 0 env hits
5. [https://presto.com/qsr-productivity-surge-a-new-era-of-efficiency](https://presto.com/qsr-productivity-surge-a-new-era-of-efficiency) — `en`, 809 tokens, 0 env hits
6. [https://presto.com/data-privacy](https://presto.com/data-privacy) — `en`, 244 tokens, 0 env hits
7. [https://presto.com/blogs](https://presto.com/blogs) — `en`, 478 tokens, 0 env hits
8. [https://presto.com/voice-ai](https://presto.com/voice-ai) — `en`, 788 tokens, 1 env hits — keywords: `natural`×1
9. [https://presto.com/team](https://presto.com/team) — `en`, 947 tokens, 1 env hits — keywords: `energy`×1
10. [https://presto.com/presto-story](https://presto.com/presto-story) — `en`, 205 tokens, 1 env hits — keywords: `natural`×1
11. [https://presto.com/the-drive-thru-is-an-american-invention-and-infrastructure](https://presto.com/the-drive-thru-is-an-american-invention-and-infrastructure) — `en`, 713 tokens, 1 env hits — keywords: `natural`×1
12. [https://presto.com/the-return-of-co-founder-krishna-gupta-as-ceo-marking-a-successful-q1](https://presto.com/the-return-of-co-founder-krishna-gupta-as-ceo-marking-a-successful-q1) — `en`, 553 tokens, 1 env hits — keywords: `environments`×1
13. [https://presto.com/presto-announces-nationwide-expansion](https://presto.com/presto-announces-nationwide-expansion) — `en`, 688 tokens, 0 env hits
14. [https://presto.com/blog](https://presto.com/blog) — `en`, 478 tokens, 0 env hits
15. [https://presto.com/dairy-queen-partners-with-presto-on-voice-ai](https://presto.com/dairy-queen-partners-with-presto-on-voice-ai) — `en`, 507 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 3
- `energy` × 1
- `environments` × 1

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
