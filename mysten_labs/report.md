# Word Count Report: https://www.mystenlabs.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,110
- **env_word_count:** 8
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://mystenlabs.com/](https://mystenlabs.com/)

## Sources cited (pages crawled)

1. [https://mystenlabs.com/](https://mystenlabs.com/) — `en`, 1,377 tokens, 0 env hits
2. [https://mystenlabs.com/about](https://mystenlabs.com/about) — `en`, 1,536 tokens, 5 env hits — keywords: `environment`×5
3. [https://mystenlabs.com/platforms-and-protocols](https://mystenlabs.com/platforms-and-protocols) — `en`, 1,524 tokens, 0 env hits
4. [https://mystenlabs.com/products](https://mystenlabs.com/products) — `en`, 1,278 tokens, 0 env hits
5. [https://mystenlabs.com/blog](https://mystenlabs.com/blog) — `en`, 1,067 tokens, 0 env hits
6. [https://mystenlabs.com/bug-bounty](https://mystenlabs.com/bug-bounty) — `en`, 2,417 tokens, 0 env hits
7. [https://mystenlabs.com/news](https://mystenlabs.com/news) — `en`, 1,224 tokens, 0 env hits
8. [https://mystenlabs.com/research-and-presentations](https://mystenlabs.com/research-and-presentations) — `en`, 1,079 tokens, 0 env hits
9. [https://mystenlabs.com/blog/mysten-labs-appoints-ex-goldman-sachs-digital-assets-leader](https://mystenlabs.com/blog/mysten-labs-appoints-ex-goldman-sachs-digital-assets-leader) — `en`, 1,150 tokens, 0 env hits
10. [https://mystenlabs.com/blog/interoperability-autonomy-agentic-web](https://mystenlabs.com/blog/interoperability-autonomy-agentic-web) — `en`, 1,814 tokens, 1 env hits — keywords: `preserving`×1
11. [https://mystenlabs.com/cdn-cgi/l/email-protection](https://mystenlabs.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
12. [https://mystenlabs.com/blog/seal-mainnet-launch-privacy-access-control](https://mystenlabs.com/blog/seal-mainnet-launch-privacy-access-control) — `en`, 1,592 tokens, 1 env hits — keywords: `preserve`×1
13. [https://mystenlabs.com/blog/sui-wallet-and-stashed-are-now-slush](https://mystenlabs.com/blog/sui-wallet-and-stashed-are-now-slush) — `en`, 1,084 tokens, 0 env hits
14. [https://mystenlabs.com/blog/mysten-labs-launches-seal-decentralized-secrets-management-on-testnet](https://mystenlabs.com/blog/mysten-labs-launches-seal-decentralized-secrets-management-on-testnet) — `en`, 1,123 tokens, 1 env hits — keywords: `environment`×1
15. [https://mystenlabs.com/blog/mysten-labs-acquires-web3-gaming-infrastructure-startup-parasol](https://mystenlabs.com/blog/mysten-labs-acquires-web3-gaming-infrastructure-startup-parasol) — `en`, 845 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `preserving` × 1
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
