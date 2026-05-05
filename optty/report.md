# Word Count Report: https://www.optty.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,251
- **env_word_count:** 65
- **env_orientation_raw:** 0.70%

## Multi-language alternates declared by site

- `en` → [https://optty.com/](https://optty.com/)

## Sources cited (pages crawled)

1. [https://optty.com/](https://optty.com/) — `en`, 1,168 tokens, 8 env hits — keywords: `sustainable`×4, `carbon`×2, `sustainability`×2
2. [https://optty.com/about-optty](https://optty.com/about-optty) — `en`, 240 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
3. [https://optty.com/sustainability](https://optty.com/sustainability) — `en`, 260 tokens, 17 env hits — keywords: `sustainable`×5, `sustainability`×5, `climate`×4, `environmental`×2, `environment`×1
4. [https://optty.com/pressroom/ekko-and-optty-partner-to-make-sustainable-payments-a-global-standard](https://optty.com/pressroom/ekko-and-optty-partner-to-make-sustainable-payments-a-global-standard) — `en`, 1,163 tokens, 29 env hits — keywords: `sustainability`×9, `sustainable`×6, `carbon`×4, `environmental`×4, `climate`×3, `environment`×1, `natural`×1, `conservation`×1
5. [https://optty.com/solutions](https://optty.com/solutions) — `en`, 604 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://optty.com/technical-support](https://optty.com/technical-support) — `en`, 41 tokens, 0 env hits
7. [https://optty.com/merchant-account](https://optty.com/merchant-account) — `en`, 45 tokens, 0 env hits
8. [https://optty.com/brand-guidelines](https://optty.com/brand-guidelines) — `en`, 62 tokens, 0 env hits
9. [https://optty.com/partner](https://optty.com/partner) — `en`, 589 tokens, 1 env hits — keywords: `carbon`×1
10. [https://optty.com/board-backers](https://optty.com/board-backers) — `en`, 238 tokens, 0 env hits
11. [https://optty.com/insights-pressroom](https://optty.com/insights-pressroom) — `en`, 2,419 tokens, 6 env hits — keywords: `sustainable`×4, `sustainability`×2
12. [https://optty.com/banking](https://optty.com/banking) — `en`, 603 tokens, 0 env hits
13. [https://optty.com/merchant](https://optty.com/merchant) — `en`, 718 tokens, 1 env hits — keywords: `carbon`×1
14. [https://optty.com/pressroom/optty-partners-with-gocardless-to-bring-global-bank-payments-to-australian-businesses](https://optty.com/pressroom/optty-partners-with-gocardless-to-bring-global-bank-payments-to-australian-businesses) — `en`, 1,002 tokens, 0 env hits
15. [https://optty.com/leadership-team](https://optty.com/leadership-team) — `en`, 99 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 21
- `sustainability` × 19
- `carbon` × 8
- `climate` × 7
- `environmental` × 6
- `environment` × 2
- `natural` × 1
- `conservation` × 1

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
