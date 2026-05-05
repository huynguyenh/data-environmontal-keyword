# Word Count Report: https://www.provable.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,558
- **env_word_count:** 8
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://provable.com/](https://provable.com/)

## Sources cited (pages crawled)

1. [https://provable.com/](https://provable.com/) — `en`, 462 tokens, 0 env hits
2. [https://provable.com/blog](https://provable.com/blog) — `en`, 278 tokens, 0 env hits
3. [https://provable.com/blog/from-leo-to-shield-a-stronger-privacy-wallet-on-aleo](https://provable.com/blog/from-leo-to-shield-a-stronger-privacy-wallet-on-aleo) — `en`, 1,143 tokens, 1 env hits — keywords: `preserves`×1
4. [https://provable.com/blog/announcing-also-stack-v4-6-0](https://provable.com/blog/announcing-also-stack-v4-6-0) — `en`, 2,576 tokens, 5 env hits — keywords: `emitted`×1, `energy`×1, `natural`×1, `preserves`×1, `environments`×1
5. [https://provable.com/blog/interfaces-and-dynamic-dispatch-in-leo](https://provable.com/blog/interfaces-and-dynamic-dispatch-in-leo) — `en`, 1,323 tokens, 0 env hits
6. [https://provable.com/blog/introducing-shield](https://provable.com/blog/introducing-shield) — `en`, 709 tokens, 0 env hits
7. [https://provable.com/blog/announcing-aleo-stack-v4-5-0](https://provable.com/blog/announcing-aleo-stack-v4-5-0) — `en`, 1,743 tokens, 1 env hits — keywords: `emission`×1
8. [https://provable.com/blog/fuzzing-the-Aleo-VM](https://provable.com/blog/fuzzing-the-Aleo-VM) — `en`, 1,413 tokens, 0 env hits
9. [https://provable.com/blog/announcing-aleo-stack-v4-4-0](https://provable.com/blog/announcing-aleo-stack-v4-4-0) — `en`, 875 tokens, 0 env hits
10. [https://provable.com/blog/provable-acquires-leo-wallet](https://provable.com/blog/provable-acquires-leo-wallet) — `en`, 758 tokens, 0 env hits
11. [https://provable.com/cdn-cgi/l/email-protection](https://provable.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
12. [https://provable.com/blog/introducing-new-provable-explorer](https://provable.com/blog/introducing-new-provable-explorer) — `en`, 399 tokens, 0 env hits
13. [https://provable.com/blog/announcing-aleo-stack-v4-3-0](https://provable.com/blog/announcing-aleo-stack-v4-3-0) — `en`, 2,538 tokens, 0 env hits
14. [https://provable.com/blog/announcing-aleo-stack-v4.2.0](https://provable.com/blog/announcing-aleo-stack-v4.2.0) — `en`, 2,015 tokens, 0 env hits
15. [https://provable.com/blog/announcing-snarkOS-v4.1.0](https://provable.com/blog/announcing-snarkOS-v4.1.0) — `en`, 1,326 tokens, 1 env hits — keywords: `preserve`×1

## Env-word breakdown (matched, in original language)

- `preserves` × 2
- `emitted` × 1
- `energy` × 1
- `natural` × 1
- `environments` × 1
- `emission` × 1
- `preserve` × 1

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
