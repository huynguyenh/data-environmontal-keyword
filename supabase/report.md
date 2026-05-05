# Word Count Report: https://www.supabase.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,750
- **env_word_count:** 11
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://supabase.com/](https://supabase.com/)

## Sources cited (pages crawled)

1. [https://supabase.com/](https://supabase.com/) — `en`, 2,422 tokens, 0 env hits
2. [https://supabase.com/changelog/36814-deno-2-1-preview-hosted-environment](https://supabase.com/changelog/36814-deno-2-1-preview-hosted-environment) — `en`, 339 tokens, 1 env hits — keywords: `environment`×1
3. [https://supabase.com/solutions/ai-builders](https://supabase.com/solutions/ai-builders) — `en`, 707 tokens, 0 env hits
4. [https://supabase.com/solutions/developers](https://supabase.com/solutions/developers) — `en`, 1,060 tokens, 1 env hits — keywords: `environment`×1
5. [https://supabase.com/features](https://supabase.com/features) — `en`, 852 tokens, 0 env hits
6. [https://supabase.com/solutions/hackathon](https://supabase.com/solutions/hackathon) — `en`, 921 tokens, 1 env hits — keywords: `environment`×1
7. [https://supabase.com/solutions/innovation-teams](https://supabase.com/solutions/innovation-teams) — `en`, 1,221 tokens, 1 env hits — keywords: `environment`×1
8. [https://supabase.com/solutions/postgres-developers](https://supabase.com/solutions/postgres-developers) — `en`, 1,147 tokens, 1 env hits — keywords: `environment`×1
9. [https://supabase.com/company](https://supabase.com/company) — `en`, 349 tokens, 1 env hits — keywords: `waterfield`×1
10. [https://supabase.com/solutions/vibe-coders](https://supabase.com/solutions/vibe-coders) — `en`, 960 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
11. [https://supabase.com/solutions/agencies](https://supabase.com/solutions/agencies) — `en`, 1,382 tokens, 1 env hits — keywords: `environment`×1
12. [https://supabase.com/solutions/enterprise](https://supabase.com/solutions/enterprise) — `en`, 648 tokens, 0 env hits
13. [https://supabase.com/solutions/no-code](https://supabase.com/solutions/no-code) — `en`, 933 tokens, 0 env hits
14. [https://supabase.com/solutions/startups](https://supabase.com/solutions/startups) — `en`, 1,020 tokens, 1 env hits — keywords: `environment`×1
15. [https://supabase.com/solutions/beginners](https://supabase.com/solutions/beginners) — `en`, 2,789 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 9
- `waterfield` × 1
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
