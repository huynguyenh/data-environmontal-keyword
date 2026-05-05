# Word Count Report: https://www.dealism.ai

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, pt, es (primary: `en`)
- **translated:** 0
- **total_word_count:** 22,157
- **env_word_count:** 36
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://dealism.ai/](https://dealism.ai/)
- `pt` → [https://dealism.ai/pt/](https://dealism.ai/pt/)
- `es` → [https://dealism.ai/es/](https://dealism.ai/es/)

## Sources cited (pages crawled)

1. [https://dealism.ai/](https://dealism.ai/) — `en`, 1,066 tokens, 0 env hits
2. [https://dealism.ai/aboutus](https://dealism.ai/aboutus) — `en`, 883 tokens, 0 env hits
3. [https://dealism.ai/user-stories/how-admissions-chats-turn-interest-into-enrollment](https://dealism.ai/user-stories/how-admissions-chats-turn-interest-into-enrollment) — `en`, 3,260 tokens, 14 env hits — keywords: `preserve`×4, `environments`×4, `natural`×2, `erodes`×2, `preserved`×2
4. [https://dealism.ai/pt/aboutus](https://dealism.ai/pt/aboutus) — `pt`, 800 tokens, 0 env hits
5. [https://dealism.ai/pt/user-stories/how-admissions-chats-turn-interest-into-enrollment](https://dealism.ai/pt/user-stories/how-admissions-chats-turn-interest-into-enrollment) — `pt`, 4,489 tokens, 10 env hits — keywords: `preservar`×4, `natural`×2, `erode`×2, `preservado`×2
6. [https://dealism.ai/es/aboutus](https://dealism.ai/es/aboutus) — `es`, 506 tokens, 0 env hits
7. [https://dealism.ai/es/user-stories/how-admissions-chats-turn-interest-into-enrollment](https://dealism.ai/es/user-stories/how-admissions-chats-turn-interest-into-enrollment) — `es`, 4,614 tokens, 4 env hits — keywords: `natural`×2, `preserva`×2
8. [https://dealism.ai/ai-sales-agent](https://dealism.ai/ai-sales-agent) — `en`, 1,495 tokens, 3 env hits — keywords: `environment`×2, `natural`×1
9. [https://dealism.ai/auto-reply](https://dealism.ai/auto-reply) — `en`, 1,672 tokens, 3 env hits — keywords: `natural`×2, `environments`×1
10. [https://dealism.ai/blog](https://dealism.ai/blog) — `en`, 580 tokens, 0 env hits
11. [https://dealism.ai/price](https://dealism.ai/price) — `en`, 299 tokens, 0 env hits
12. [https://dealism.ai/automate-instagram-messager](https://dealism.ai/automate-instagram-messager) — `en`, 1,253 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
13. [https://dealism.ai/learn](https://dealism.ai/learn) — `en`, 537 tokens, 0 env hits
14. [https://dealism.ai/affiliate](https://dealism.ai/affiliate) — `en`, 703 tokens, 0 env hits
15. [https://dealism.ai/404](https://dealism.ai/404) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 10
- `environments` × 5
- `preserve` × 4
- `preservar` × 4
- `environment` × 3
- `erodes` × 2
- `preserved` × 2
- `erode` × 2
- `preservado` × 2
- `preserva` × 2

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
