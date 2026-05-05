# Word Count Report: https://www.amplifypartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 44,406
- **env_word_count:** 38
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://amplifypartners.com/](https://amplifypartners.com/)

## Sources cited (pages crawled)

1. [https://amplifypartners.com/](https://amplifypartners.com/) — `en`, 885 tokens, 0 env hits
2. [https://amplifypartners.com/how?mission](https://amplifypartners.com/how?mission) — `en`, 2,143 tokens, 0 env hits
3. [https://amplifypartners.com/about-amplify?how](https://amplifypartners.com/about-amplify?how) — `en`, 2,143 tokens, 0 env hits
4. [https://amplifypartners.com/about-amplify](https://amplifypartners.com/about-amplify) — `en`, 2,143 tokens, 0 env hits
5. [https://amplifypartners.com/mission](https://amplifypartners.com/mission) — `en`, 2,143 tokens, 0 env hits
6. [https://amplifypartners.com/blog-posts/how-to-hire-a-marketer-when-you-know-nothing-about-marketing](https://amplifypartners.com/blog-posts/how-to-hire-a-marketer-when-you-know-nothing-about-marketing) — `en`, 1,335 tokens, 1 env hits — keywords: `environment`×1
7. [https://amplifypartners.com/blog-posts/how-to-actually-build-ai-into-your-product](https://amplifypartners.com/blog-posts/how-to-actually-build-ai-into-your-product) — `en`, 2,840 tokens, 1 env hits — keywords: `environment`×1
8. [https://amplifypartners.com/amplify-bio](https://amplifypartners.com/amplify-bio) — `en`, 509 tokens, 1 env hits — keywords: `toxicity`×1
9. [https://amplifypartners.com/blog-posts/one-ish-year-later-the-agent-first-developer-toolchain](https://amplifypartners.com/blog-posts/one-ish-year-later-the-agent-first-developer-toolchain) — `en`, 1,636 tokens, 4 env hits — keywords: `environments`×4
10. [https://amplifypartners.com/blog-posts/introducing-amplify-bios-new-advisors](https://amplifypartners.com/blog-posts/introducing-amplify-bios-new-advisors) — `en`, 1,317 tokens, 0 env hits
11. [https://amplifypartners.com/blog-posts/the-fastest-database-youve-never-heard-of](https://amplifypartners.com/blog-posts/the-fastest-database-youve-never-heard-of) — `en`, 3,517 tokens, 3 env hits — keywords: `environment`×2, `environments`×1
12. [https://amplifypartners.com/team](https://amplifypartners.com/team) — `en`, 171 tokens, 0 env hits
13. [https://amplifypartners.com/blog-posts/git-with-it-founding-pm-panel](https://amplifypartners.com/blog-posts/git-with-it-founding-pm-panel) — `en`, 704 tokens, 0 env hits
14. [https://amplifypartners.com/blog-posts/the-technical-founders-guide-to-pilots-and-pocs](https://amplifypartners.com/blog-posts/the-technical-founders-guide-to-pilots-and-pocs) — `en`, 19,949 tokens, 26 env hits — keywords: `environment`×8, `waste`×6, `natural`×4, `energy`×4, `preserving`×2, `wasted`×2
15. [https://amplifypartners.com/blog-posts/how-hightouch-built-their-long-running-agent-harness](https://amplifypartners.com/blog-posts/how-hightouch-built-their-long-running-agent-harness) — `en`, 2,971 tokens, 2 env hits — keywords: `environment`×2

## Env-word breakdown (matched, in original language)

- `environment` × 14
- `waste` × 6
- `environments` × 5
- `natural` × 4
- `energy` × 4
- `preserving` × 2
- `wasted` × 2
- `toxicity` × 1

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
