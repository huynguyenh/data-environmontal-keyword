# Word Count Report: https://www.block.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,587
- **env_word_count:** 6
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://block.xyz/](https://block.xyz/)

## Sources cited (pages crawled)

1. [https://block.xyz/](https://block.xyz/) — `en`, 54 tokens, 0 env hits
2. [https://block.xyz/impact](https://block.xyz/impact) — `en`, 363 tokens, 0 env hits
3. [https://block.xyz/block-impact-investments](https://block.xyz/block-impact-investments) — `en`, 742 tokens, 0 env hits
4. [https://block.xyz/block-impact-investments/cdfis-and-mdis](https://block.xyz/block-impact-investments/cdfis-and-mdis) — `en`, 420 tokens, 0 env hits
5. [https://block.xyz/block-impact-investments/cdfis-and-mdis/citizens-bank-nashville](https://block.xyz/block-impact-investments/cdfis-and-mdis/citizens-bank-nashville) — `en`, 346 tokens, 0 env hits
6. [https://block.xyz/block-impact-investments/cdfis-and-mdis/first-independence-bank](https://block.xyz/block-impact-investments/cdfis-and-mdis/first-independence-bank) — `en`, 300 tokens, 0 env hits
7. [https://block.xyz/block-impact-investments/cdfis-and-mdis/industrial-bank](https://block.xyz/block-impact-investments/cdfis-and-mdis/industrial-bank) — `en`, 350 tokens, 0 env hits
8. [https://block.xyz/block-impact-investments/cdfis-and-mdis/liberty-bank](https://block.xyz/block-impact-investments/cdfis-and-mdis/liberty-bank) — `en`, 318 tokens, 0 env hits
9. [https://block.xyz/block-impact-investments/cdfis-and-mdis/mdi-keeper-s-fund](https://block.xyz/block-impact-investments/cdfis-and-mdis/mdi-keeper-s-fund) — `en`, 314 tokens, 0 env hits
10. [https://block.xyz/block-impact-investments/cdfis-and-mdis/optus-bank](https://block.xyz/block-impact-investments/cdfis-and-mdis/optus-bank) — `en`, 534 tokens, 4 env hits — keywords: `sustainable`×2, `environmental`×2
11. [https://block.xyz/block-impact-investments/cdfis-and-mdis/ponce-bank](https://block.xyz/block-impact-investments/cdfis-and-mdis/ponce-bank) — `en`, 324 tokens, 0 env hits
12. [https://block.xyz/block-impact-investments/cdfis-and-mdis/self-help-credit-union](https://block.xyz/block-impact-investments/cdfis-and-mdis/self-help-credit-union) — `en`, 514 tokens, 2 env hits — keywords: `preserved`×2
13. [https://block.xyz/block-impact-investments/cdfis-and-mdis/southern-bancorp](https://block.xyz/block-impact-investments/cdfis-and-mdis/southern-bancorp) — `en`, 414 tokens, 0 env hits
14. [https://block.xyz/block-impact-investments/cdfis-and-mdis/unity-national-bank](https://block.xyz/block-impact-investments/cdfis-and-mdis/unity-national-bank) — `en`, 322 tokens, 0 env hits
15. [https://block.xyz/block-impact-investments/discovery-grant](https://block.xyz/block-impact-investments/discovery-grant) — `en`, 272 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `environmental` × 2
- `preserved` × 2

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
