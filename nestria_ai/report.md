# Word Count Report: https://www.nestria.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,632
- **env_word_count:** 10
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://nestria.ai/](https://nestria.ai/)

## Sources cited (pages crawled)

1. [https://nestria.ai/](https://nestria.ai/) — `en`, 496 tokens, 2 env hits — keywords: `erode`×1, `environment`×1
2. [https://nestria.ai/accessibility](https://nestria.ai/accessibility) — `en`, 369 tokens, 0 env hits
3. [https://nestria.ai/blog](https://nestria.ai/blog) — `en`, 339 tokens, 0 env hits
4. [https://nestria.ai/post/davos-2026](https://nestria.ai/post/davos-2026) — `en`, 428 tokens, 0 env hits
5. [https://nestria.ai/post/security-and-safety-in-the-age-of-ai-lessons-from-the-mixpanel-incident](https://nestria.ai/post/security-and-safety-in-the-age-of-ai-lessons-from-the-mixpanel-incident) — `en`, 1,526 tokens, 1 env hits — keywords: `environment`×1
6. [https://nestria.ai/post/nestria-ai-selected-for-eusair-ai-regulatory-sandbox-pilot](https://nestria.ai/post/nestria-ai-selected-for-eusair-ai-regulatory-sandbox-pilot) — `en`, 369 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
7. [https://nestria.ai/post/securing-ai-generated-code-through-runtime-verification](https://nestria.ai/post/securing-ai-generated-code-through-runtime-verification) — `en`, 346 tokens, 0 env hits
8. [https://nestria.ai/post/llm-chatbot-prompt-injection-risk](https://nestria.ai/post/llm-chatbot-prompt-injection-risk) — `en`, 855 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
9. [https://nestria.ai/post/cybersg-nestria](https://nestria.ai/post/cybersg-nestria) — `en`, 178 tokens, 0 env hits
10. [https://nestria.ai/post/agentic-ai-in-finance](https://nestria.ai/post/agentic-ai-in-finance) — `en`, 504 tokens, 1 env hits — keywords: `environments`×1
11. [https://nestria.ai/post/nestria-ai-joins-nvidia-inception](https://nestria.ai/post/nestria-ai-joins-nvidia-inception) — `en`, 222 tokens, 2 env hits — keywords: `environments`×2

## Env-word breakdown (matched, in original language)

- `environments` × 5
- `environment` × 4
- `erode` × 1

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
